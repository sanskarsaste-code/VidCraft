// VidCraft Static UI - GitHub Actions Integration
const REPO_OWNER = 'sanskarsaste-code';
const REPO_NAME = 'VidCraft';
const WORKFLOW_FILE = 'generate.yml'; // workflow filename in .github/workflows/

// DOM Elements
const generateBtn = document.getElementById('generate-btn');
const statusCard = document.getElementById('status-card');
const progressFill = document.getElementById('progress-fill');
const progressText = document.getElementById('progress-text');
const statusLog = document.getElementById('status-log');
const videoPreview = document.getElementById('video-preview');
const previewVideo = document.getElementById('preview-video');
const downloads = document.getElementById('downloads');
const downloadLinks = document.getElementById('download-links');
const versionBadge = document.getElementById('version-badge');

let currentRunId = null;
let pollInterval = null;
let ghToken = null; // Will be loaded from config or prompt

// Fetch and display version (latest commit SHA)
async function loadVersion() {
    try {
        const resp = await fetch(`https://api.github.com/repos/${REPO_OWNER}/${REPO_NAME}/commits/main`, {
            headers: { 'Accept': 'application/vnd.github.v3+json' }
        });
        if (resp.ok) {
            const data = await resp.json();
            const sha = data.sha.substring(0, 7);
            const date = new Date(data.commit.committer.date).toLocaleDateString();
            versionBadge.textContent = `v${sha} · ${date}`;
            versionBadge.style.color = 'var(--muted-foreground)';
        }
    } catch (e) {
        versionBadge.textContent = 'v?';
    }
}

// Load token from localStorage
function loadToken() {
    const stored = localStorage.getItem('vidcraft_gh_token');
    if (stored) {
        ghToken = stored;
        return true;
    }
    return false;
}

// Save token to localStorage
function saveToken(token) {
    localStorage.setItem('vidcraft_gh_token', token);
    ghToken = token;
}

// Get form data
function getFormData() {
    const formats = Array.from(document.querySelectorAll('input[name="format"]:checked')).map(cb => cb.value);
    return {
        topic: document.getElementById('topic').value.trim(),
        template: document.getElementById('template').value,
        style: document.getElementById('style').value,
        formats: formats,
        tts_engine: document.getElementById('tts_engine').value,
        channel_id: document.getElementById('channel_id').value.trim(),
        custom_title: document.getElementById('custom_title').value.trim(),
        custom_desc: document.getElementById('custom_desc').value.trim(),
        custom_tags: document.getElementById('custom_tags').value.trim(),
    };
}

// Validate form
function validateForm(data) {
    if (!data.topic) { alert('Please enter a topic'); return false; }
    if (data.formats.length === 0) { alert('Select at least one format'); return false; }
    if (!data.channel_id) { alert('Enter a channel ID'); return false; }
    return true;
}

// Log to status panel
function log(message, type = 'info') {
    const entry = document.createElement('div');
    entry.className = `log-entry ${type}`;
    entry.textContent = `[${new Date().toLocaleTimeString()}] ${message}`;
    statusLog.appendChild(entry);
    statusLog.scrollTop = statusLog.scrollHeight;
}

// Update progress
function updateProgress(percent, message) {
    progressFill.style.width = `${percent}%`;
    progressText.textContent = message;
}

// Trigger GitHub Actions workflow
async function triggerWorkflow(data) {
  if (!ghToken) {
      const token = prompt('Enter your GitHub Personal Access Token (repo + workflow scope):\n(Stored locally in browser)');
      if (!token) throw new Error('Token required');
      saveToken(token);
  }

  // Convert formats array to comma-separated string for workflow
  const formatsStr = data.formats.join(',');

  const response = await fetch(
      `https://api.github.com/repos/${REPO_OWNER}/${REPO_NAME}/actions/workflows/${WORKFLOW_FILE}/dispatches`,
      {
          method: 'POST',
          headers: {
              'Authorization': `Bearer ${ghToken}`,
              'Accept': 'application/vnd.github+json',
              'Content-Type': 'application/json',
          },
          body: JSON.stringify({
              ref: 'main',
              inputs: {
                  topic: data.topic,
                  template: data.template,
                  style: data.style,
                  formats: formatsStr,
                  tts_engine: data.tts_engine,
                  channel_id: data.channel_id,
                  custom_title: data.custom_title,
                  custom_desc: data.custom_desc,
                  custom_tags: data.custom_tags,
              }
          })
      }
  );

  if (response.status === 401) {
      localStorage.removeItem('vidcraft_gh_token');
      ghToken = null;
      throw new Error('Invalid token. Please try again.');
  }
  if (!response.ok) {
      const err = await response.json();
      throw new Error(`Failed to trigger: ${err.message || response.statusText}`);
  }

  log('Workflow triggered successfully', 'success');
  return true;
}

// Poll for workflow run
async function pollWorkflow() {
    if (!ghToken) return;

    try {
        const response = await fetch(
            `https://api.github.com/repos/${REPO_OWNER}/${REPO_NAME}/actions/runs?workflow=${WORKFLOW_FILE}&per_page=5`,
            {
                headers: {
                    'Authorization': `Bearer ${ghToken}`,
                    'Accept': 'application/vnd.github+json',
                }
            }
        );

        if (!response.ok) return;

        const data = await response.json();
        const runs = data.workflow_runs || [];

        // Find our run (most recent for this workflow)
        for (const run of runs) {
            if (run.head_branch === 'main' && (run.event === 'workflow_dispatch' || run.event === 'workflow_dispatch')) {
                currentRunId = run.id;
                await checkRunStatus(run);
                break;
            }
        }
    } catch (e) {
        console.error('Poll error:', e);
    }
}

// Check specific run status
async function checkRunStatus(run) {
    const status = run.status; // queued, in_progress, completed
    const conclusion = run.conclusion; // success, failure, cancelled

    if (status === 'queued') {
        updateProgress(10, 'Queued... waiting for runner');
        log('Workflow queued, waiting for runner...');
    } else if (status === 'in_progress') {
        updateProgress(30, 'Running on GitHub Actions...');
        log('Generation in progress...');
    } else if (status === 'completed') {
        if (conclusion === 'success') {
            updateProgress(100, 'Complete! Fetching artifacts...');
            log('Generation successful!', 'success');
            await fetchArtifacts(run.id);
        } else {
            updateProgress(0, 'Failed');
            log(`Generation failed: ${conclusion}`, 'error');
            stopPolling();
        }
    }
}

// Fetch artifacts from completed run (with retry for artifact availability delay)
async function fetchArtifacts(runId, attempt = 1) {
    const maxAttempts = 6; // Try up to 6 times (30 seconds total)
    const delayMs = 5000;  // 5 seconds between attempts
    
    try {
        const response = await fetch(
            `https://api.github.com/repos/${REPO_OWNER}/${REPO_NAME}/actions/runs/${runId}/artifacts`,
            {
                headers: {
                    'Authorization': `Bearer ${ghToken}`,
                    'Accept': 'application/vnd.github+json',
                }
            }
        );

        if (!response.ok) throw new Error('Failed to fetch artifacts');

        const data = await response.json();
        const artifacts = data.artifacts || [];

        if (artifacts.length === 0) {
            if (attempt < maxAttempts) {
                log(`Artifacts not ready yet, retrying in ${delayMs/1000}s... (attempt ${attempt}/${maxAttempts})`);
                await new Promise(r => setTimeout(r, delayMs));
                return fetchArtifacts(runId, attempt + 1);
            }
            log('No artifacts found after retries', 'error');
            return;
        }

        // Download first artifact (should contain all videos)
        const artifact = artifacts[0];
        log(`Downloading artifact: ${artifact.name} (${formatBytes(artifact.size_in_bytes)})`);

        const downloadUrl = artifact.archive_download_url;
        const downloadResponse = await fetch(downloadUrl, {
            headers: { 'Authorization': `Bearer ${ghToken}` }
        });

        if (!downloadResponse.ok) throw new Error('Failed to download artifact');

        const blob = await downloadResponse.blob();
        const zip = await JSZip.loadAsync(blob);

        // Extract video files
        const videos = [];
        for (const [name, file] of Object.entries(zip.files)) {
            if (name.endsWith('.mp4')) {
                const content = await file.async('blob');
                const url = URL.createObjectURL(content);
                videos.push({ name, url, size: file.uncompressedSize });
            }
        }

        if (videos.length === 0) {
            log('No video files in artifact', 'error');
            return;
        }

        // Show preview and downloads
        showResults(videos);
        stopPolling();

    } catch (e) {
        log(`Error fetching artifacts: ${e.message}`, 'error');
        console.error(e);
    }
}

// Show results
function showResults(videos) {
    videoPreview.style.display = 'block';
    previewVideo.src = videos[0].url;

    downloads.style.display = 'block';
    downloadLinks.innerHTML = '';

    videos.forEach(v => {
        // Build with DOM APIs (textContent) — filename/size come from our own artifact zip, but avoid innerHTML anyway
        const link = document.createElement('a');
        link.className = 'download-link';
        link.href = v.url;
        link.download = v.name;
        const fileInfo = document.createElement('div');
        fileInfo.className = 'file-info';
        const nameSpan = document.createElement('span');
        nameSpan.className = 'file-name';
        nameSpan.textContent = v.name;
        const sizeSpan = document.createElement('span');
        sizeSpan.className = 'file-size';
        sizeSpan.textContent = formatBytes(v.size);
        fileInfo.appendChild(nameSpan);
        fileInfo.appendChild(sizeSpan);
        const btn = document.createElement('button');
        btn.className = 'btn-download';
        btn.textContent = 'Download';
        link.appendChild(fileInfo);
        link.appendChild(btn);
        downloadLinks.appendChild(link);
    });

    log(`${videos.length} video(s) ready for download`, 'success');
}

// Utility
function formatBytes(bytes) {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i];
}

function stopPolling() {
    if (pollInterval) {
        clearInterval(pollInterval);
        pollInterval = null;
    }
    generateBtn.disabled = false;
    generateBtn.textContent = '🚀 Generate Video';
}

// Main generate handler
async function handleGenerate() {
    const data = getFormData();
    if (!validateForm(data)) return;

    generateBtn.disabled = true;
    generateBtn.textContent = 'Starting...';
    statusCard.style.display = 'block';
    statusLog.innerHTML = '';
    downloads.style.display = 'none';
    videoPreview.style.display = 'none';
    updateProgress(0, 'Initializing...');

    try {
        log('Validating configuration...');
        log(`Topic: ${data.topic}`);
        log(`Template: ${data.template}`);
        log(`Style: ${data.style}`);
        log(`Formats: ${data.formats.join(', ')}`);
        log(`Voice: ${data.tts_engine}`);

        await triggerWorkflow(data);
        
        // Start polling
        pollInterval = setInterval(pollWorkflow, 10000); // every 10 seconds
        log('Polling for status...');

    } catch (e) {
        log(`Error: ${e.message}`, 'error');
        stopPolling();
    }
}

// Event listeners
generateBtn.addEventListener('click', handleGenerate);

// Load JSZip for artifact extraction
const script = document.createElement('script');
script.src = 'https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js';
script.onload = () => { window.JSZip = JSZip; };
document.head.appendChild(script);

// Check for saved token on load
loadToken();
loadVersion();