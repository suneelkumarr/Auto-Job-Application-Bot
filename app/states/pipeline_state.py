import reflex as rx
from typing import TypedDict


class Application(TypedDict):
    id: str
    company: str
    title: str
    location: str
    remote: bool
    salary: str
    source: str
    match: int
    status: str  # draft | needs_review | approved | submitted | interview | offer | rejected
    added: str
    updated: str
    resume_approved: bool
    cover_approved: bool
    notes: str
    tags: list[str]


class OutreachMessage(TypedDict):
    id: str
    application_id: str
    company: str
    role: str
    recipient: str
    recipient_title: str
    channel: str  # email | linkedin
    subject: str
    body: str
    status: str  # draft | needs_review | reviewed | sent
    updated: str
    warnings: list[str]


class ActivityEvent(TypedDict):
    id: str
    time: str
    day: str
    icon: str
    kind: str  # discovery | draft | approved | safety | submitted | recruiter | sync | status
    title: str
    detail: str
    application_id: str


class SourceCount(TypedDict):
    source: str
    count: int


STATUSES: list[str] = [
    "draft",
    "needs_review",
    "approved",
    "submitted",
    "interview",
    "offer",
    "rejected",
]


class PipelineState(rx.State):
    # Filters
    search_query: str = ""
    status_filter: str = "all"
    source_filter: str = "all"
    only_high_match: bool = False

    selected_id: str = "a1"
    selected_message_id: str = "m1"

    # Safety controls (mirrors dashboard automation intent, enforced here)
    daily_submit_cap: int = 8
    submits_today: int = 3
    recruiter_daily_cap: int = 5
    recruiter_sent_today: int = 2
    cooldown_minutes: int = 15
    require_approval: bool = True
    pause_all: bool = False

    applications: list[Application] = [
        {
            "id": "a1",
            "company": "Linear",
            "title": "Senior Product Engineer",
            "location": "San Francisco, CA",
            "remote": True,
            "salary": "$180k – $230k",
            "source": "LinkedIn",
            "match": 94,
            "status": "needs_review",
            "added": "Today, 9:12 AM",
            "updated": "12 min ago",
            "resume_approved": False,
            "cover_approved": False,
            "notes": "Great product taste fit. Reference the tRPC migration bullet.",
            "tags": ["TypeScript", "React", "Product"],
        },
        {
            "id": "a2",
            "company": "Notion",
            "title": "Full-Stack Engineer, Growth",
            "location": "New York, NY",
            "remote": True,
            "salary": "$165k – $210k",
            "source": "Greenhouse",
            "match": 91,
            "status": "needs_review",
            "added": "Today, 8:44 AM",
            "updated": "38 min ago",
            "resume_approved": True,
            "cover_approved": False,
            "notes": "Growth focus — highlight activation +9.4% result.",
            "tags": ["TypeScript", "Next.js", "Growth"],
        },
        {
            "id": "a3",
            "company": "Vercel",
            "title": "Staff Software Engineer",
            "location": "Remote",
            "remote": True,
            "salary": "$220k – $280k",
            "source": "Company site",
            "match": 88,
            "status": "draft",
            "added": "Today, 7:31 AM",
            "updated": "1 hr ago",
            "resume_approved": False,
            "cover_approved": False,
            "notes": "Waiting on infra bullet rewrite.",
            "tags": ["Infra", "Node.js", "DX"],
        },
        {
            "id": "a4",
            "company": "Stripe",
            "title": "Senior Backend Engineer",
            "location": "Seattle, WA",
            "remote": False,
            "salary": "$195k – $245k",
            "source": "LinkedIn",
            "match": 86,
            "status": "approved",
            "added": "Yesterday",
            "updated": "2 hr ago",
            "resume_approved": True,
            "cover_approved": True,
            "notes": "Approved — ready for you to submit via careers page.",
            "tags": ["Go", "Payments", "APIs"],
        },
        {
            "id": "a5",
            "company": "Figma",
            "title": "Platform Engineer",
            "location": "San Francisco, CA",
            "remote": True,
            "salary": "$175k – $220k",
            "source": "Lever",
            "match": 82,
            "status": "submitted",
            "added": "2 days ago",
            "updated": "Yesterday",
            "resume_approved": True,
            "cover_approved": True,
            "notes": "Submitted via Lever. Awaiting recruiter screen.",
            "tags": ["Kubernetes", "Rust", "Platform"],
        },
        {
            "id": "a6",
            "company": "Ramp",
            "title": "Senior Software Engineer",
            "location": "New York, NY",
            "remote": True,
            "salary": "$200k – $250k",
            "source": "Greenhouse",
            "match": 89,
            "status": "interview",
            "added": "5 days ago",
            "updated": "2 days ago",
            "resume_approved": True,
            "cover_approved": True,
            "notes": "Phone screen scheduled Thursday 2pm PT.",
            "tags": ["TypeScript", "Fintech", "APIs"],
        },
        {
            "id": "a7",
            "company": "Airtable",
            "title": "Product Engineer",
            "location": "San Francisco, CA",
            "remote": True,
            "salary": "$170k – $215k",
            "source": "LinkedIn",
            "match": 84,
            "status": "submitted",
            "added": "3 days ago",
            "updated": "3 days ago",
            "resume_approved": True,
            "cover_approved": True,
            "notes": "Applied. Recruiter viewed profile.",
            "tags": ["React", "Product"],
        },
        {
            "id": "a8",
            "company": "Retool",
            "title": "Staff Engineer, Platform",
            "location": "San Francisco, CA",
            "remote": False,
            "salary": "$230k – $290k",
            "source": "Company site",
            "match": 77,
            "status": "rejected",
            "added": "1 week ago",
            "updated": "3 days ago",
            "resume_approved": True,
            "cover_approved": True,
            "notes": "Team decided to move forward with other candidates.",
            "tags": ["Platform", "TypeScript"],
        },
        {
            "id": "a9",
            "company": "PostHog",
            "title": "Senior Full-Stack Engineer",
            "location": "Remote",
            "remote": True,
            "salary": "$170k – $210k",
            "source": "Company site",
            "match": 90,
            "status": "offer",
            "added": "2 weeks ago",
            "updated": "Yesterday",
            "resume_approved": True,
            "cover_approved": True,
            "notes": "Offer received. Reviewing terms with priority.",
            "tags": ["Django", "React", "Analytics"],
        },
        {
            "id": "a10",
            "company": "Anthropic",
            "title": "Software Engineer, ML Tools",
            "location": "San Francisco, CA",
            "remote": False,
            "salary": "$210k – $260k",
            "source": "Company site",
            "match": 79,
            "status": "draft",
            "added": "Today, 6:04 AM",
            "updated": "4 hr ago",
            "resume_approved": False,
            "cover_approved": False,
            "notes": "⚠ Recruiter already engaged — assistant paused this one for you.",
            "tags": ["Python", "ML", "Tools"],
        },
    ]

    messages: list[OutreachMessage] = [
        {
            "id": "m1",
            "application_id": "a1",
            "company": "Linear",
            "role": "Senior Product Engineer",
            "recipient": "Priya Shah",
            "recipient_title": "Engineering Recruiter",
            "channel": "linkedin",
            "subject": "Following up on Senior Product Engineer",
            "body": (
                "Hi Priya,\n\n"
                "I just submitted for the Senior Product Engineer role — I wanted to introduce "
                "myself directly because Linear is genuinely one of the few teams I'd move for.\n\n"
                "Quick relevance check:\n"
                "• 8 yrs full-stack; last 3 focused on Next.js + tRPC product surfaces.\n"
                "• Led a migration that cut p75 latency 61% and unlocked parallel delivery.\n"
                "• Built an experimentation framework that lifted activation +9.4%.\n\n"
                "Happy to share work samples or a short async loom if useful. No rush.\n\n"
                "Thanks,\nAlex"
            ),
            "status": "needs_review",
            "updated": "8 min ago",
            "warnings": [],
        },
        {
            "id": "m2",
            "application_id": "a2",
            "company": "Notion",
            "role": "Full-Stack Engineer, Growth",
            "recipient": "Marcus Chen",
            "recipient_title": "Talent Partner, Growth",
            "channel": "email",
            "subject": "Applied for Growth FS role — quick intro",
            "body": (
                "Hi Marcus,\n\n"
                "I just applied for the Full-Stack Engineer, Growth role and wanted to share a "
                "short intro. My last 3 years have been focused on activation and monetization "
                "surfaces — I built an experimentation framework that lifted activation +9.4% "
                "in a quarter, and shipped a Stripe-based upgrade flow that lifted paid "
                "conversion 22%.\n\n"
                "Happy to keep this async — no need to reply unless helpful.\n\n"
                "Best,\nAlex Morgan"
            ),
            "status": "reviewed",
            "updated": "1 hr ago",
            "warnings": [],
        },
        {
            "id": "m3",
            "application_id": "a4",
            "company": "Stripe",
            "role": "Senior Backend Engineer",
            "recipient": "Jordan Lee",
            "recipient_title": "Sr. Technical Recruiter",
            "channel": "linkedin",
            "subject": "Interested in Payments Platform team",
            "body": (
                "Hi Jordan,\n\n"
                "Just submitted for the Senior Backend Engineer role on the Payments Platform "
                "team. My background is full-stack, but the last two years I've been operating "
                "high-throughput Go services for our billing infra.\n\n"
                "Would love to chat when timing works. Fine to skip if the fit isn't there.\n\n"
                "Thanks,\nAlex"
            ),
            "status": "draft",
            "updated": "3 hr ago",
            "warnings": ["Recipient contacted 6 days ago — respect cooldown"],
        },
        {
            "id": "m4",
            "application_id": "a6",
            "company": "Ramp",
            "role": "Senior Software Engineer",
            "recipient": "Sasha Ivanov",
            "recipient_title": "Engineering Recruiter",
            "channel": "email",
            "subject": "Thanks for the phone screen invite",
            "body": (
                "Hi Sasha,\n\n"
                "Thanks for scheduling the phone screen for Thursday at 2pm PT. Looking forward "
                "to it — happy to send over any prep materials in advance if helpful.\n\n"
                "Best,\nAlex"
            ),
            "status": "sent",
            "updated": "2 days ago",
            "warnings": [],
        },
        {
            "id": "m5",
            "application_id": "a10",
            "company": "Anthropic",
            "role": "Software Engineer, ML Tools",
            "recipient": "Dana Kim",
            "recipient_title": "Recruiter",
            "channel": "linkedin",
            "subject": "(Held) Follow-up on ML Tools role",
            "body": (
                "Draft held by safety rule.\n\n"
                "Dana reached out to you 4 days ago about a different role and the "
                "conversation is still active. Assistant will not send outreach here — "
                "reply to her existing thread directly if you want to move this forward."
            ),
            "status": "draft",
            "updated": "held",
            "warnings": [
                "Active recruiter conversation exists — outreach blocked",
                "Would look like spam given recent inbound",
            ],
        },
    ]

    activity: list[ActivityEvent] = [
        {
            "id": "e1",
            "time": "2 min ago",
            "day": "Today",
            "icon": "sparkles",
            "kind": "draft",
            "title": "Tailored resume drafted for Linear",
            "detail": "Senior Product Engineer • awaiting your review",
            "application_id": "a1",
        },
        {
            "id": "e2",
            "time": "18 min ago",
            "day": "Today",
            "icon": "search",
            "kind": "discovery",
            "title": "12 new jobs discovered across 4 sources",
            "detail": "3 above 85% match threshold",
            "application_id": "",
        },
        {
            "id": "e3",
            "time": "44 min ago",
            "day": "Today",
            "icon": "shield-check",
            "kind": "safety",
            "title": "Held outreach to Dana Kim (Anthropic)",
            "detail": "Active recruiter conversation — assistant refused to message",
            "application_id": "a10",
        },
        {
            "id": "e4",
            "time": "1 hr ago",
            "day": "Today",
            "icon": "file-pen-line",
            "kind": "draft",
            "title": "Cover letter drafted for Notion",
            "detail": "Full-Stack Engineer, Growth • awaiting your approval",
            "application_id": "a2",
        },
        {
            "id": "e5",
            "time": "2 hr ago",
            "day": "Today",
            "icon": "circle-check",
            "kind": "approved",
            "title": "You approved Stripe application",
            "detail": "Senior Backend Engineer • ready for you to submit",
            "application_id": "a4",
        },
        {
            "id": "e6",
            "time": "3 hr ago",
            "day": "Today",
            "icon": "send",
            "kind": "submitted",
            "title": "You submitted Figma application",
            "detail": "Platform Engineer • via Lever careers page",
            "application_id": "a5",
        },
        {
            "id": "e7",
            "time": "5 hr ago",
            "day": "Today",
            "icon": "refresh-cw",
            "kind": "sync",
            "title": "Synced with LinkedIn and Greenhouse",
            "detail": "No rate limits hit • within safe pacing",
            "application_id": "",
        },
        {
            "id": "e8",
            "time": "Yesterday, 4:22 PM",
            "day": "Yesterday",
            "icon": "gauge",
            "kind": "safety",
            "title": "Daily submission cap reached (8/8)",
            "detail": "Discovery continued, but no more applications queued",
            "application_id": "",
        },
        {
            "id": "e9",
            "time": "Yesterday, 2:10 PM",
            "day": "Yesterday",
            "icon": "message-square",
            "kind": "recruiter",
            "title": "Recruiter message reviewed and sent",
            "detail": "Sasha Ivanov (Ramp) • Thursday phone screen confirmed",
            "application_id": "a6",
        },
        {
            "id": "e10",
            "time": "Yesterday, 9:04 AM",
            "day": "Yesterday",
            "icon": "trending-up",
            "kind": "status",
            "title": "Ramp moved to Interview",
            "detail": "Phone screen scheduled — status auto-updated from calendar",
            "application_id": "a6",
        },
        {
            "id": "e11",
            "time": "2 days ago",
            "day": "This week",
            "icon": "party-popper",
            "kind": "status",
            "title": "PostHog moved to Offer",
            "detail": "Reviewing terms — flagged as priority",
            "application_id": "a9",
        },
        {
            "id": "e12",
            "time": "3 days ago",
            "day": "This week",
            "icon": "circle-x",
            "kind": "status",
            "title": "Retool sent a rejection",
            "detail": "Staff Engineer, Platform • archived from active pipeline",
            "application_id": "a8",
        },
    ]

    # Trend series for analytics — last 14 days
    submissions_trend: list[dict[str, str | int]] = [
        {"day": "Mon", "submitted": 2, "responses": 0},
        {"day": "Tue", "submitted": 3, "responses": 1},
        {"day": "Wed", "submitted": 1, "responses": 0},
        {"day": "Thu", "submitted": 4, "responses": 2},
        {"day": "Fri", "submitted": 2, "responses": 1},
        {"day": "Sat", "submitted": 0, "responses": 0},
        {"day": "Sun", "submitted": 0, "responses": 0},
        {"day": "Mon", "submitted": 5, "responses": 2},
        {"day": "Tue", "submitted": 3, "responses": 1},
        {"day": "Wed", "submitted": 4, "responses": 3},
        {"day": "Thu", "submitted": 6, "responses": 2},
        {"day": "Fri", "submitted": 3, "responses": 2},
        {"day": "Sat", "submitted": 0, "responses": 0},
        {"day": "Sun", "submitted": 3, "responses": 1},
    ]

    # ---------- Computed ----------

    @rx.var
    def filtered_applications(self) -> list[Application]:
        q = self.search_query.lower().strip()
        out: list[Application] = []
        for a in self.applications:
            if (
                self.status_filter != "all"
                and a["status"] != self.status_filter
            ):
                continue
            if (
                self.source_filter != "all"
                and a["source"] != self.source_filter
            ):
                continue
            if self.only_high_match and a["match"] < 85:
                continue
            if q:
                blob = (
                    a["company"]
                    + " "
                    + a["title"]
                    + " "
                    + a["location"]
                    + " "
                    + " ".join(a["tags"])
                ).lower()
                if q not in blob:
                    continue
            out.append(a)
        return out

    @rx.var
    def selected_application(self) -> Application:
        for a in self.applications:
            if a["id"] == self.selected_id:
                return a
        return self.applications[0]

    @rx.var
    def selected_message(self) -> OutreachMessage:
        for m in self.messages:
            if m["id"] == self.selected_message_id:
                return m
        return self.messages[0]

    @rx.var
    def sources(self) -> list[str]:
        seen: list[str] = []
        for a in self.applications:
            if a["source"] not in seen:
                seen.append(a["source"])
        return seen

    @rx.var
    def statuses(self) -> list[str]:
        return STATUSES

    @rx.var
    def source_counts(self) -> list[SourceCount]:
        counts: dict[str, int] = {}
        for application in self.applications:
            source = application["source"]
            counts[source] = counts.get(source, 0) + 1
        return [
            {"source": source, "count": count}
            for source, count in counts.items()
        ]

    @rx.var
    def activity_today(self) -> list[ActivityEvent]:
        return [event for event in self.activity if event["day"] == "Today"]

    @rx.var
    def activity_yesterday(self) -> list[ActivityEvent]:
        return [event for event in self.activity if event["day"] == "Yesterday"]

    @rx.var
    def activity_this_week(self) -> list[ActivityEvent]:
        return [event for event in self.activity if event["day"] == "This week"]

    @rx.var
    def safety_event_count(self) -> int:
        return sum(1 for event in self.activity if event["kind"] == "safety")

    @rx.var
    def count_awaiting(self) -> int:
        return sum(
            1 for a in self.applications if a["status"] == "needs_review"
        )

    @rx.var
    def count_approved(self) -> int:
        return sum(1 for a in self.applications if a["status"] == "approved")

    @rx.var
    def count_submitted(self) -> int:
        return sum(1 for a in self.applications if a["status"] == "submitted")

    @rx.var
    def count_interview(self) -> int:
        return sum(1 for a in self.applications if a["status"] == "interview")

    @rx.var
    def count_offer(self) -> int:
        return sum(1 for a in self.applications if a["status"] == "offer")

    @rx.var
    def count_rejected(self) -> int:
        return sum(1 for a in self.applications if a["status"] == "rejected")

    @rx.var
    def count_draft(self) -> int:
        return sum(1 for a in self.applications if a["status"] == "draft")

    @rx.var
    def total_active(self) -> int:
        return sum(
            1 for a in self.applications if a["status"] not in ("rejected",)
        )

    @rx.var
    def response_rate(self) -> float:
        submitted_ish = sum(
            1
            for a in self.applications
            if a["status"] in ("submitted", "interview", "offer", "rejected")
        )
        if submitted_ish == 0:
            return 0.0
        responses = sum(
            1
            for a in self.applications
            if a["status"] in ("interview", "offer", "rejected")
        )
        return round(100 * responses / submitted_ish, 1)

    @rx.var
    def interview_rate(self) -> float:
        submitted_ish = sum(
            1
            for a in self.applications
            if a["status"] in ("submitted", "interview", "offer", "rejected")
        )
        if submitted_ish == 0:
            return 0.0
        return round(
            100
            * sum(
                1
                for a in self.applications
                if a["status"] in ("interview", "offer")
            )
            / submitted_ish,
            1,
        )

    @rx.var
    def avg_match(self) -> float:
        if not self.applications:
            return 0.0
        return round(
            sum(a["match"] for a in self.applications) / len(self.applications),
            1,
        )

    @rx.var
    def cap_percent(self) -> int:
        if self.daily_submit_cap == 0:
            return 0
        pct = int(round(100 * self.submits_today / self.daily_submit_cap))
        return max(0, min(100, pct))

    @rx.var
    def recruiter_cap_percent(self) -> int:
        if self.recruiter_daily_cap == 0:
            return 0
        pct = int(
            round(100 * self.recruiter_sent_today / self.recruiter_daily_cap)
        )
        return max(0, min(100, pct))

    @rx.var
    def cap_remaining(self) -> int:
        return max(0, self.daily_submit_cap - self.submits_today)

    @rx.var
    def blocked_by_safety(self) -> bool:
        return self.pause_all or self.submits_today >= self.daily_submit_cap

    @rx.var
    def messages_needing_review(self) -> int:
        return sum(
            1 for m in self.messages if m["status"] in ("draft", "needs_review")
        )

    # ---------- Events ----------

    @rx.event
    def set_search(self, value: str):
        self.search_query = value

    @rx.event
    def set_status_filter(self, value: str):
        self.status_filter = value

    @rx.event
    def set_source_filter(self, value: str):
        self.source_filter = value

    @rx.event
    def toggle_high_match(self):
        self.only_high_match = not self.only_high_match

    @rx.event
    def clear_filters(self):
        self.search_query = ""
        self.status_filter = "all"
        self.source_filter = "all"
        self.only_high_match = False

    @rx.event
    def select_application(self, app_id: str):
        self.selected_id = app_id

    @rx.event
    def set_status(self, app_id: str, status: str):
        for a in self.applications:
            if a["id"] == app_id:
                a["status"] = status
                a["updated"] = "Just now"
                break

    @rx.event
    def approve_resume(self, app_id: str):
        for a in self.applications:
            if a["id"] == app_id:
                a["resume_approved"] = True
                a["updated"] = "Just now"
                break

    @rx.event
    def approve_cover(self, app_id: str):
        for a in self.applications:
            if a["id"] == app_id:
                a["cover_approved"] = True
                a["updated"] = "Just now"
                break

    @rx.event
    def approve_application(self, app_id: str):
        for a in self.applications:
            if a["id"] == app_id:
                a["resume_approved"] = True
                a["cover_approved"] = True
                a["status"] = "approved"
                a["updated"] = "Just now"
                break
        return rx.toast(
            "Approved. Submit it yourself from the company's careers page.",
            duration=3500,
        )

    @rx.event
    def mark_submitted(self, app_id: str):
        if self.pause_all:
            return rx.toast(
                "All automation is paused — resume it before recording submissions.",
                duration=3500,
            )
        if self.submits_today >= self.daily_submit_cap:
            return rx.toast(
                f"Daily submission cap reached ({self.daily_submit_cap}/day). Come back tomorrow.",
                duration=4000,
            )
        for a in self.applications:
            if a["id"] == app_id:
                if not (a["resume_approved"] and a["cover_approved"]):
                    return rx.toast(
                        "Approve resume and cover letter before marking submitted.",
                        duration=3500,
                    )
                a["status"] = "submitted"
                a["updated"] = "Just now"
                break
        self.submits_today += 1

    @rx.event
    def select_message(self, msg_id: str):
        self.selected_message_id = msg_id

    @rx.event
    def update_message_body(self, value: str):
        for m in self.messages:
            if m["id"] == self.selected_message_id:
                m["body"] = value
                m["status"] = "needs_review"
                m["updated"] = "Just now"
                break

    @rx.event
    def mark_message_reviewed(self, msg_id: str):
        for m in self.messages:
            if m["id"] == msg_id:
                if m["warnings"]:
                    return rx.toast(
                        "Safety warnings on this message — resolve before marking reviewed.",
                        duration=3500,
                    )
                m["status"] = "reviewed"
                m["updated"] = "Just now"
                break

    @rx.event
    def mark_message_sent(self, msg_id: str):
        if self.recruiter_sent_today >= self.recruiter_daily_cap:
            return rx.toast(
                f"Recruiter outreach cap reached ({self.recruiter_daily_cap}/day). Protects against spam.",
                duration=4000,
            )
        for m in self.messages:
            if m["id"] == msg_id:
                if m["warnings"]:
                    return rx.toast(
                        "Blocked by safety rule — cannot send this outreach.",
                        duration=3500,
                    )
                if m["status"] != "reviewed":
                    return rx.toast(
                        "Review the message before marking it sent.",
                        duration=3000,
                    )
                m["status"] = "sent"
                m["updated"] = "Just now"
                break
        self.recruiter_sent_today += 1

    @rx.event
    def toggle_pause(self):
        self.pause_all = not self.pause_all

    @rx.event
    def set_cap(self, value: str):
        try:
            self.daily_submit_cap = max(1, min(30, int(value)))
        except ValueError:
            self.daily_submit_cap = 8

    @rx.event
    def set_recruiter_cap(self, value: str):
        try:
            self.recruiter_daily_cap = max(1, min(20, int(value)))
        except ValueError:
            self.recruiter_daily_cap = 5

    @rx.event
    def reset_today(self):
        self.submits_today = 0
        self.recruiter_sent_today = 0
        return rx.toast("Daily counters reset (dev).", duration=2000)
