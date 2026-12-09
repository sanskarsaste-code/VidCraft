"""
Earnings Reveal Template
"AdSense + sponsors + merch = ?" - Transparency niche
"""

from typing import List, Dict, Optional
from .base import BaseTemplate, ScriptSegment


class EarningsRevealTemplate(BaseTemplate):
    TEMPLATE_ID = "earnings_reveal"
    NAME = "How Much I Earn at X Subs"
    DESCRIPTION = "Transparency niche. High search volume, high CPM, shareable. 3-5 min long-form, 60-90s shorts."
    DEFAULT_DURATION_SEC = 300  # 5 min
    SHORTS_DURATION_SEC = 90    # 1.5 min
    RECOMMENDED_STYLES = ["stickman_minimal", "synctoon_default", "manim_edu"]
    DEFAULT_CHARACTERS = ["alex", "sam"]
    
    BEAT_STRUCTURE = [
        {"id": "hook", "name": "The Number Upfront", "duration_pct": 0.06, "required": True},
        {"id": "disclaimer", "name": "Disclaimers", "duration_pct": 0.04, "required": True},
        {"id": "adsense", "name": "AdSense Breakdown", "duration_pct": 0.18, "required": True},
        {"id": "sponsors", "name": "Sponsorships", "duration_pct": 0.18, "required": True},
        {"id": "merch", "name": "Merch + Memberships", "duration_pct": 0.15, "required": True},
        {"id": "other", "name": "Other Income", "duration_pct": 0.10, "required": True},
        {"id": "expenses", "name": "Expenses (The Real Number)", "duration_pct": 0.15, "required": True},
        {"id": "advice", "name": "How to Replicate", "duration_pct": 0.08, "required": True},
        {"id": "cta", "name": "CTA", "duration_pct": 0.06, "required": True},
    ]
    
    def generate_hook(self) -> str:
        return (
            f"100k subs. $14,700 last month. Here's EXACTLY where it came from — "
            f"AdSense, sponsors, merch, memberships — and the expenses nobody talks about. "
            f"Real numbers. Real spreadsheet. No course to sell."
        )
    
    def generate_title(self) -> str:
        return f"How Much I Make at 100k Subs (Full {self.topic} Channel Breakdown)"
    
    def generate_segments(self) -> List[ScriptSegment]:
        durations = self._allocate_durations()
        segments = []
        
        beat_data = [
            {
                "id": "hook",
                "title": "The Number Upfront",
                "content": self.generate_hook(),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "transparent",
                "visual_notes": "Big number: $14,700. Spreadsheet open. 'Real numbers' stamp.",
                "audio_cues": ["cash_register", "stamp", "spreadsheet_open"],
            },
            {
                "id": "disclaimer",
                "title": "Disclaimers",
                "content": (
                    "This is MY channel. MY niche ({self.topic}). MY geography (US/CA/UK/AU = high CPM). "
                    "Your numbers WILL differ. Gaming CPM: $2-8. Finance: $15-30. "
                    "This is transparency, not a guarantee. Also: I have a team now. Expenses are real."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "responsible",
                "visual_notes": "Disclaimer cards: niche, geography, team, not financial advice",
                "audio_cues": ["disclaimer_stamp", "niche_tag", "geo_tag", "team_tag"],
            },
            {
                "id": "adsense",
                "title": "AdSense Breakdown",
                "content": (
                    "Last 30 days: 2.4M views. $4,200 AdSense. $1.75 RPM. "
                    "Long-form: $2.10 RPM (8 min+ videos, mid-rolls). "
                    "Shorts: $0.04 RPM (but 1.8M views = $72 + subscriber funnel). "
                    "CPM by geo: US $8.50, UK $6.20, CA $5.80, IN $0.80. "
                    "45% US viewers = high RPM. Niche: {self.topic} = mid gaming CPM."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "analytical",
                "visual_notes": "Analytics dashboard, RPM breakdown, geo map, long vs shorts comparison",
                "audio_cues": ["graph_animate", "geo_pin", "comparison_whoosh"],
            },
            {
                "id": "sponsors",
                "title": "Sponsorships",
                "content": (
                    "3 sponsors last month. $7,500 total. "
                    "Sponsor 1: {self.topic} peripheral brand — $3,000 (dedicated 90s + description). "
                    "Sponsor 2: Gaming chair — $2,500 (integrated 60s + Shorts). "
                    "Sponsor 3: Energy drink — $2,000 (Shorts only, 3 posts). "
                    "Rate: ~$75/1000 views projected. Negotiate: deliverables, exclusivity, usage rights."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "business",
                "visual_notes": "Sponsor cards with rates, contract highlights, negotiation tips",
                "audio_cues": ["contract_sign", "rate_calc", "negotiation_tip"],
            },
            {
                "id": "merch",
                "title": "Merch + Memberships",
                "content": (
                    "Merch: 120 units @ $28 avg = $3,360. Cost: $1,200. Net: $2,160. "
                    "Memberships: 340 members @ $4.99 = $1,697. YouTube takes 30% = $1,188 net. "
                    "Digital products: {self.topic} guide PDF — 47 sales @ $15 = $705. "
                    "Total direct-to-fan: $4,053. Highest margin. Own the relationship."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "entrepreneurial",
                "visual_notes": "Merch designs, membership tiers, digital product, margin comparison",
                "audio_cues": ["merch_sale", "membership_pop", "digital_download", "margin_high"],
            },
            {
                "id": "other",
                "title": "Other Income",
                "content": (
                    "Affiliate: {self.topic} gear links — $420. "
                    "Course: 'How to {self.topic} Better' — $1,200 (launched last month). "
                    "Consulting: 2 devs building {self.topic} tools — $800. "
                    "Total other: $2,420. Diversification = stability. AdSense can vanish overnight."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "strategic",
                "visual_notes": "Affiliate dashboard, course sales, consulting invoices, diversification pie chart",
                "audio_cues": ["affiliate_click", "course_sale", "consulting_handshake", "pie_chart"],
            },
            {
                "id": "expenses",
                "title": "Expenses (The Real Number)",
                "content": (
                    "Editor: $2,400 (4 videos @ $600). Thumbnail artist: $800 (4 @ $200). "
                    "Software: $120 (DaVinci Studio, TubeBuddy, Epidemic Sound). "
                    "Equipment amortized: $300. Studio rent: $1,200. "
                    "Accountant: $200. Taxes (estimated 30%): $4,410. "
                    "Total expenses: $9,430. NET: $14,700 - $9,430 = $5,270. "
                    "Revenue ≠ Profit. Never forget."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "sobering",
                "visual_notes": "Expense breakdown, tax bomb highlight, net calculation, 'Revenue ≠ Profit' bold",
                "audio_cues": ["expense_subtract", "tax_bomb", "net_calc", "sobering_chime"],
            },
            {
                "id": "advice",
                "title": "How to Replicate",
                "content": (
                    "1. Pick HIGH CPM niche or accept LOW CPM volume. {self.topic} = volume play. "
                    "2. Build direct revenue (merch, memberships, course) ASAP. Algorithm-proof. "
                    "3. Hire editor FIRST. Your time = content. Editing = commodity. "
                    "4. Sponsor rate card from Day 1. Don't undersell. "
                    "5. Track every dollar. Spreadsheet. Monthly review. "
                    "6. Reinforce: 50% reinvest, 30% save, 20% live."
                ),
                "characters": ["alex", "sam"],
                "location": "desk_setup",
                "emotion": "mentoring",
                "visual_notes": "Advice cards with checkboxes, rate card template, spreadsheet example",
                "audio_cues": ["advice_card", "checkbox", "rate_card", "spreadsheet"],
            },
            {
                "id": "cta",
                "title": "CTA",
                "content": (
                    "Comment your sub count. I'll estimate your RPM range. "
                    "Download my revenue tracker template (free). "
                    "Next: 'How I Negotiate $5k Sponsorships.' Sub for the business side."
                ),
                "characters": ["alex"],
                "location": "desk_setup",
                "emotion": "helpful",
                "visual_notes": "Comment prompt, template download, next video, subscribe",
                "audio_cues": ["comment_pop", "download", "next_video", "outro_music"],
            },
        ]
        
        for i, beat in enumerate(beat_data):
            if i < len(durations):
                seg = ScriptSegment(
                    id=beat["id"],
                    title=beat["title"],
                    content=beat["content"],
                    duration_sec=durations[i],
                    characters=beat["characters"],
                    location=beat["location"],
                    emotion=beat["emotion"],
                    visual_notes=beat["visual_notes"],
                    audio_cues=beat["audio_cues"],
                )
                segments.append(seg)
        
        return segments


__all__ = ["EarningsRevealTemplate"]