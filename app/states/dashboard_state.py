import reflex as rx
from typing import TypedDict


class JobItem(TypedDict):
    id: str
    title: str
    company: str
    location: str
    salary: str
    posted: str
    source: str
    match: int
    status: str
    tags: list[str]
    remote: bool


class ActivityItem(TypedDict):
    id: str
    time: str
    icon: str
    kind: str
    title: str
    detail: str


class SourceItem(TypedDict):
    name: str
    icon: str
    jobs_today: int
    total: int
    status: str
    last_sync: str


class DashboardState(rx.State):
    require_approval: bool = True
    pause_discovery: bool = False
    daily_cap_enabled: bool = True
    daily_cap: int = 10
    respect_recruiters: bool = True
    tailor_drafts: bool = True

    jobs: list[JobItem] = [
        {
            "id": "j1",
            "title": "Senior Product Engineer",
            "company": "Linear",
            "location": "San Francisco, CA",
            "salary": "$180k – $230k",
            "posted": "12 min ago",
            "source": "LinkedIn",
            "match": 94,
            "status": "Draft ready for review",
            "tags": ["Python", "React", "Product"],
            "remote": True,
        },
        {
            "id": "j2",
            "title": "Full-Stack Engineer, Growth",
            "company": "Notion",
            "location": "New York, NY",
            "salary": "$165k – $210k",
            "posted": "38 min ago",
            "source": "Greenhouse",
            "match": 91,
            "status": "Awaiting your review",
            "tags": ["TypeScript", "Next.js", "Growth"],
            "remote": True,
        },
        {
            "id": "j3",
            "title": "Staff Software Engineer",
            "company": "Vercel",
            "location": "Remote",
            "salary": "$220k – $280k",
            "posted": "1 hr ago",
            "source": "Company site",
            "match": 88,
            "status": "Tailoring resume",
            "tags": ["Infra", "Node.js", "DX"],
            "remote": True,
        },
        {
            "id": "j4",
            "title": "Senior Backend Engineer",
            "company": "Stripe",
            "location": "Seattle, WA",
            "salary": "$195k – $245k",
            "posted": "2 hr ago",
            "source": "LinkedIn",
            "match": 86,
            "status": "Draft ready for review",
            "tags": ["Go", "Payments", "APIs"],
            "remote": False,
        },
        {
            "id": "j5",
            "title": "Platform Engineer",
            "company": "Figma",
            "location": "San Francisco, CA",
            "salary": "$175k – $220k",
            "posted": "3 hr ago",
            "source": "Lever",
            "match": 82,
            "status": "Analyzing description",
            "tags": ["Kubernetes", "Rust", "Platform"],
            "remote": True,
        },
        {
            "id": "j6",
            "title": "Software Engineer, ML Tools",
            "company": "Anthropic",
            "location": "San Francisco, CA",
            "salary": "$210k – $260k",
            "posted": "4 hr ago",
            "source": "Company site",
            "match": 79,
            "status": "Skipped — recruiter contacted",
            "tags": ["Python", "ML", "Tools"],
            "remote": False,
        },
    ]

    activity: list[ActivityItem] = [
        {
            "id": "a1",
            "time": "2 min ago",
            "icon": "sparkles",
            "kind": "draft",
            "title": "Tailored resume drafted for Linear",
            "detail": "Senior Product Engineer • ready for your review",
        },
        {
            "id": "a2",
            "time": "18 min ago",
            "icon": "search",
            "kind": "discovery",
            "title": "12 new jobs discovered across 4 sources",
            "detail": "3 above 85% match threshold",
        },
        {
            "id": "a3",
            "time": "44 min ago",
            "icon": "shield-check",
            "kind": "safety",
            "title": "Skipped Anthropic role — recruiter already engaged",
            "detail": "Safety rule: respect active recruiter conversations",
        },
        {
            "id": "a4",
            "time": "1 hr ago",
            "icon": "file-pen-line",
            "kind": "draft",
            "title": "Cover letter drafted for Notion",
            "detail": "Awaiting your approval before send",
        },
        {
            "id": "a5",
            "time": "2 hr ago",
            "icon": "circle-check",
            "kind": "approved",
            "title": "You approved 2 applications",
            "detail": "Stripe, Vercel — queued for submission",
        },
        {
            "id": "a6",
            "time": "5 hr ago",
            "icon": "refresh-cw",
            "kind": "sync",
            "title": "Synced with LinkedIn and Greenhouse",
            "detail": "No rate limits hit • within safe pacing",
        },
    ]

    sources: list[SourceItem] = [
        {
            "name": "LinkedIn",
            "icon": "linkedin",
            "jobs_today": 6,
            "total": 142,
            "status": "Connected",
            "last_sync": "5 min ago",
        },
        {
            "name": "Greenhouse",
            "icon": "leaf",
            "jobs_today": 3,
            "total": 58,
            "status": "Connected",
            "last_sync": "12 min ago",
        },
        {
            "name": "Lever",
            "icon": "git-branch",
            "jobs_today": 2,
            "total": 34,
            "status": "Connected",
            "last_sync": "18 min ago",
        },
        {
            "name": "Company sites",
            "icon": "globe",
            "jobs_today": 1,
            "total": 21,
            "status": "Connected",
            "last_sync": "26 min ago",
        },
    ]

    @rx.var
    def jobs_today(self) -> int:
        return sum(s["jobs_today"] for s in self.sources)

    @rx.var
    def awaiting_review(self) -> int:
        return len([j for j in self.jobs if "review" in j["status"].lower()])

    @rx.var
    def high_match_count(self) -> int:
        return len([j for j in self.jobs if j["match"] >= 85])

    @rx.var
    def drafts_ready(self) -> int:
        return len(
            [j for j in self.jobs if "draft ready" in j["status"].lower()]
        )

    @rx.event
    def toggle_approval(self):
        self.require_approval = not self.require_approval

    @rx.event
    def toggle_pause(self):
        self.pause_discovery = not self.pause_discovery

    @rx.event
    def toggle_cap(self):
        self.daily_cap_enabled = not self.daily_cap_enabled

    @rx.event
    def toggle_recruiters(self):
        self.respect_recruiters = not self.respect_recruiters

    @rx.event
    def toggle_tailor(self):
        self.tailor_drafts = not self.tailor_drafts

    @rx.event
    def set_cap(self, value: str):
        try:
            self.daily_cap = max(1, min(50, int(value)))
        except ValueError:
            self.daily_cap = 10
