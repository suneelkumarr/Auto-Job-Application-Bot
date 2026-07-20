import reflex as rx
from typing import TypedDict


class BlockedAction(TypedDict):
    id: str
    icon: str
    title: str
    detail: str
    rationale: str


class SafetyEvent(TypedDict):
    id: str
    time: str
    icon: str
    title: str
    detail: str
    rule: str


class SafetyState(rx.State):
    # Approval rules
    require_approval_all: bool = True
    require_approval_resume: bool = True
    require_approval_cover: bool = True
    require_approval_outreach: bool = True
    require_double_confirm: bool = False

    # Pacing controls
    daily_submit_cap: int = 8
    weekly_submit_cap: int = 30
    per_company_cap: int = 2
    hourly_burst_cap: int = 3

    # Recruiter etiquette
    respect_active_conversations: bool = True
    recruiter_daily_cap: int = 5
    recruiter_cooldown_days: int = 7
    skip_recent_applicants: bool = True
    include_opt_out: bool = True

    # Quiet hours & cooldown
    quiet_hours_enabled: bool = True
    quiet_hours_start: str = "22:00"
    quiet_hours_end: str = "07:00"
    weekend_pause: bool = False
    draft_cooldown_minutes: int = 15
    same_company_cooldown_hours: int = 12

    # Assistant scope
    auto_apply_enabled: bool = False  # locked off
    auto_send_outreach: bool = False  # locked off
    auto_login_platforms: bool = False  # locked off
    read_only_sources: bool = True

    # Global master switch
    master_pause: bool = False

    blocked_actions: list[BlockedAction] = [
        {
            "id": "b1",
            "icon": "shield-x",
            "title": "Auto-submitting applications",
            "detail": "The assistant will never click submit on your behalf — under any circumstance.",
            "rationale": "Automatic submission removes your judgment from the loop and can flood employers with low-signal applications. This is a hard rule that cannot be turned on.",
        },
        {
            "id": "b2",
            "icon": "shield-x",
            "title": "Bypassing recruiter conversations",
            "detail": "If a recruiter has messaged you in the last 30 days, no cold outreach is drafted for that company.",
            "rationale": "Cold messaging someone already talking to you is spam and disrespectful. Reply in their thread instead.",
        },
        {
            "id": "b3",
            "icon": "shield-x",
            "title": "Circumventing ATS anti-bot systems",
            "detail": "The assistant does not automate form fills, captcha solving, or ATS logins.",
            "rationale": "Anti-bot systems exist for a reason. We respect them — the assistant only reads public postings.",
        },
        {
            "id": "b4",
            "icon": "shield-x",
            "title": "Non-stop mass applying",
            "detail": "Hard daily and hourly caps prevent burst behavior even if you try to disable them.",
            "rationale": "Quality-over-quantity is a foundational rule. Volume applying hurts you and the employers you'd want to hear from.",
        },
        {
            "id": "b5",
            "icon": "shield-x",
            "title": "Sending outreach without your review",
            "detail": "Every recruiter message must be reviewed and sent by you from your own account.",
            "rationale": "Messages carry your name and reputation. You approve them; you send them.",
        },
        {
            "id": "b6",
            "icon": "shield-x",
            "title": "Storing employer credentials",
            "detail": "Applyr never asks for and never stores LinkedIn, Greenhouse, or ATS logins.",
            "rationale": "We only read public job listings. There is nothing to log into.",
        },
    ]

    recent_events: list[SafetyEvent] = [
        {
            "id": "sr1",
            "time": "44 min ago",
            "icon": "shield-check",
            "title": "Blocked outreach to Dana Kim (Anthropic)",
            "detail": "Active recruiter conversation from 4 days ago — assistant refused to draft cold message.",
            "rule": "Respect active recruiter conversations",
        },
        {
            "id": "sr2",
            "time": "Yesterday, 4:22 PM",
            "icon": "gauge",
            "title": "Daily submission cap reached (8/8)",
            "detail": "Discovery continued, but no more applications were queued for approval.",
            "rule": "Daily submission cap",
        },
        {
            "id": "sr3",
            "time": "Yesterday, 10:12 PM",
            "icon": "moon",
            "title": "Paused sync during quiet hours",
            "detail": "Discovery skipped LinkedIn and Greenhouse polling from 10pm–7am local.",
            "rule": "Quiet hours",
        },
        {
            "id": "sr4",
            "time": "2 days ago",
            "icon": "clock",
            "title": "Cooldown enforced: Stripe",
            "detail": "Second draft to same recipient blocked — 7-day recruiter cooldown active.",
            "rule": "Recruiter cooldown",
        },
        {
            "id": "sr5",
            "time": "3 days ago",
            "icon": "shield-alert",
            "title": "Per-company cap enforced (2/2 Notion)",
            "detail": "A third role at Notion was surfaced but no draft was queued.",
            "rule": "Per-company cap",
        },
    ]

    # ---------- Events ----------

    @rx.event
    def toggle_master_pause(self):
        self.master_pause = not self.master_pause

    @rx.event
    def toggle_approval_all(self):
        # Locked on — cannot turn off. Show toast if attempted.
        return rx.toast(
            "Approval-before-apply is a locked safety rule and cannot be disabled.",
            duration=3500,
        )

    @rx.event
    def toggle_approval_resume(self):
        self.require_approval_resume = not self.require_approval_resume

    @rx.event
    def toggle_approval_cover(self):
        self.require_approval_cover = not self.require_approval_cover

    @rx.event
    def toggle_approval_outreach(self):
        self.require_approval_outreach = not self.require_approval_outreach

    @rx.event
    def toggle_double_confirm(self):
        self.require_double_confirm = not self.require_double_confirm

    @rx.event
    def toggle_respect_conversations(self):
        self.respect_active_conversations = (
            not self.respect_active_conversations
        )

    @rx.event
    def toggle_skip_recent(self):
        self.skip_recent_applicants = not self.skip_recent_applicants

    @rx.event
    def toggle_opt_out(self):
        self.include_opt_out = not self.include_opt_out

    @rx.event
    def toggle_quiet_hours(self):
        self.quiet_hours_enabled = not self.quiet_hours_enabled

    @rx.event
    def toggle_weekend_pause(self):
        self.weekend_pause = not self.weekend_pause

    @rx.event
    def toggle_read_only(self):
        return rx.toast(
            "Read-only source access is a locked safety rule and cannot be disabled.",
            duration=3500,
        )

    @rx.event
    def try_enable_auto_apply(self):
        return rx.toast(
            "Auto-apply is disabled by design and cannot be turned on. Applyr is an assistant, not an auto-applier.",
            duration=4500,
        )

    @rx.event
    def try_enable_auto_outreach(self):
        return rx.toast(
            "Auto-sending outreach is disabled by design. You review and send every message yourself.",
            duration=4500,
        )

    @rx.event
    def try_enable_auto_login(self):
        return rx.toast(
            "Applyr never logs into your accounts. Sources are public read-only.",
            duration=4500,
        )

    @rx.event
    def set_daily_cap(self, v: str):
        try:
            self.daily_submit_cap = max(1, min(20, int(float(v))))
        except ValueError:
            self.daily_submit_cap = 8

    @rx.event
    def set_weekly_cap(self, v: str):
        try:
            self.weekly_submit_cap = max(1, min(100, int(float(v))))
        except ValueError:
            self.weekly_submit_cap = 30

    @rx.event
    def set_per_company_cap(self, v: str):
        try:
            self.per_company_cap = max(1, min(10, int(float(v))))
        except ValueError:
            self.per_company_cap = 2

    @rx.event
    def set_hourly_burst(self, v: str):
        try:
            self.hourly_burst_cap = max(1, min(10, int(float(v))))
        except ValueError:
            self.hourly_burst_cap = 3

    @rx.event
    def set_recruiter_cap(self, v: str):
        try:
            self.recruiter_daily_cap = max(1, min(20, int(float(v))))
        except ValueError:
            self.recruiter_daily_cap = 5

    @rx.event
    def set_recruiter_cooldown(self, v: str):
        try:
            self.recruiter_cooldown_days = max(1, min(90, int(float(v))))
        except ValueError:
            self.recruiter_cooldown_days = 7

    @rx.event
    def set_quiet_start(self, v: str):
        self.quiet_hours_start = v

    @rx.event
    def set_quiet_end(self, v: str):
        self.quiet_hours_end = v

    @rx.event
    def set_draft_cooldown(self, v: str):
        try:
            self.draft_cooldown_minutes = max(0, min(180, int(float(v))))
        except ValueError:
            self.draft_cooldown_minutes = 15

    @rx.event
    def set_same_company_cooldown(self, v: str):
        try:
            self.same_company_cooldown_hours = max(0, min(168, int(float(v))))
        except ValueError:
            self.same_company_cooldown_hours = 12

    @rx.event
    def reset_defaults(self):
        self.daily_submit_cap = 8
        self.weekly_submit_cap = 30
        self.per_company_cap = 2
        self.hourly_burst_cap = 3
        self.recruiter_daily_cap = 5
        self.recruiter_cooldown_days = 7
        self.quiet_hours_enabled = True
        self.quiet_hours_start = "22:00"
        self.quiet_hours_end = "07:00"
        self.weekend_pause = False
        self.draft_cooldown_minutes = 15
        self.same_company_cooldown_hours = 12
        self.require_approval_resume = True
        self.require_approval_cover = True
        self.require_approval_outreach = True
        self.require_double_confirm = False
        self.respect_active_conversations = True
        self.skip_recent_applicants = True
        self.include_opt_out = True
        return rx.toast("Safety defaults restored.", duration=2500)

    @rx.event
    def save_rules(self):
        return rx.toast(
            "Safety rules saved locally. They take effect immediately.",
            duration=2500,
        )
