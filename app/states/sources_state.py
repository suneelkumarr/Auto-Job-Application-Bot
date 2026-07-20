import reflex as rx
from typing import TypedDict


class JobSource(TypedDict):
    id: str
    name: str
    icon: str
    kind: str  # aggregator | ats | company | custom
    description: str
    connected: bool
    paused: bool
    sync_cadence: str  # 5m | 15m | 30m | 1h | 3h | 6h | daily
    last_sync: str
    jobs_today: int
    total_jobs: int
    include_remote: bool
    include_onsite: bool
    include_hybrid: bool
    min_match: int
    notes: str


class WatchlistTerm(TypedDict):
    id: str
    term: str
    kind: str  # keyword | exclude | company | location


class SourcesState(rx.State):
    search_query: str = ""
    kind_filter: str = "all"  # all | aggregator | ats | company | custom
    selected_id: str = "s1"

    # Global source safety controls (discovery-only, never submits)
    global_pause: bool = False
    quiet_hours_enabled: bool = True
    quiet_hours_range: str = "10pm – 7am local"
    max_daily_discoveries: int = 60

    sources: list[JobSource] = [
        {
            "id": "s1",
            "name": "LinkedIn Jobs",
            "icon": "linkedin",
            "kind": "aggregator",
            "description": "Public job listings from LinkedIn — search-based discovery only.",
            "connected": True,
            "paused": False,
            "sync_cadence": "15m",
            "last_sync": "5 min ago",
            "jobs_today": 6,
            "total_jobs": 142,
            "include_remote": True,
            "include_onsite": True,
            "include_hybrid": True,
            "min_match": 75,
            "notes": "Uses your saved LinkedIn searches. Discovery only — the assistant never applies, messages, or interacts on LinkedIn on your behalf.",
        },
        {
            "id": "s2",
            "name": "Greenhouse Boards",
            "icon": "leaf",
            "kind": "ats",
            "description": "Public Greenhouse job boards for tracked companies.",
            "connected": True,
            "paused": False,
            "sync_cadence": "30m",
            "last_sync": "12 min ago",
            "jobs_today": 3,
            "total_jobs": 58,
            "include_remote": True,
            "include_onsite": False,
            "include_hybrid": True,
            "min_match": 78,
            "notes": "Reads public job pages. No account connection required. Never submits applications automatically.",
        },
        {
            "id": "s3",
            "name": "Lever Boards",
            "icon": "git-branch",
            "kind": "ats",
            "description": "Public Lever-hosted careers pages for tracked companies.",
            "connected": True,
            "paused": False,
            "sync_cadence": "30m",
            "last_sync": "18 min ago",
            "jobs_today": 2,
            "total_jobs": 34,
            "include_remote": True,
            "include_onsite": False,
            "include_hybrid": True,
            "min_match": 78,
            "notes": "Read-only ingestion of public listings.",
        },
        {
            "id": "s4",
            "name": "Ashby Boards",
            "icon": "flame",
            "kind": "ats",
            "description": "Ashby-hosted careers pages.",
            "connected": True,
            "paused": False,
            "sync_cadence": "1h",
            "last_sync": "42 min ago",
            "jobs_today": 1,
            "total_jobs": 19,
            "include_remote": True,
            "include_onsite": False,
            "include_hybrid": True,
            "min_match": 80,
            "notes": "Newer ATS — smaller volume, high signal.",
        },
        {
            "id": "s5",
            "name": "Company careers pages",
            "icon": "globe",
            "kind": "company",
            "description": "Direct polling of specific company /careers pages.",
            "connected": True,
            "paused": False,
            "sync_cadence": "3h",
            "last_sync": "26 min ago",
            "jobs_today": 1,
            "total_jobs": 21,
            "include_remote": True,
            "include_onsite": True,
            "include_hybrid": True,
            "min_match": 82,
            "notes": "Highest signal, lowest volume. Uses respectful polite polling with backoff.",
        },
        {
            "id": "s6",
            "name": "Hacker News: Who's Hiring",
            "icon": "flame",
            "kind": "aggregator",
            "description": "Monthly HN 'Who is hiring' threads.",
            "connected": True,
            "paused": False,
            "sync_cadence": "6h",
            "last_sync": "3 hr ago",
            "jobs_today": 0,
            "total_jobs": 12,
            "include_remote": True,
            "include_onsite": False,
            "include_hybrid": True,
            "min_match": 75,
            "notes": "Community listings. Discovery only — never posts replies for you.",
        },
        {
            "id": "s7",
            "name": "Wellfound (AngelList Talent)",
            "icon": "rocket",
            "kind": "aggregator",
            "description": "Startup listings from Wellfound.",
            "connected": False,
            "paused": False,
            "sync_cadence": "1h",
            "last_sync": "—",
            "jobs_today": 0,
            "total_jobs": 0,
            "include_remote": True,
            "include_onsite": False,
            "include_hybrid": True,
            "min_match": 75,
            "notes": "Not connected. Would ingest public startup listings only.",
        },
        {
            "id": "s8",
            "name": "Y Combinator Work at a Startup",
            "icon": "briefcase-business",
            "kind": "aggregator",
            "description": "YC-backed company listings.",
            "connected": False,
            "paused": False,
            "sync_cadence": "3h",
            "last_sync": "—",
            "jobs_today": 0,
            "total_jobs": 0,
            "include_remote": True,
            "include_onsite": False,
            "include_hybrid": True,
            "min_match": 78,
            "notes": "Not connected.",
        },
        {
            "id": "s9",
            "name": "Custom RSS / job feed",
            "icon": "rss",
            "kind": "custom",
            "description": "Add any public RSS or JSON job feed URL.",
            "connected": False,
            "paused": False,
            "sync_cadence": "1h",
            "last_sync": "—",
            "jobs_today": 0,
            "total_jobs": 0,
            "include_remote": True,
            "include_onsite": True,
            "include_hybrid": True,
            "min_match": 70,
            "notes": "Read-only feed ingestion. Never used to submit anything.",
        },
    ]

    watchlist: list[WatchlistTerm] = [
        {"id": "w1", "term": "TypeScript", "kind": "keyword"},
        {"id": "w2", "term": "Next.js", "kind": "keyword"},
        {"id": "w3", "term": "Product engineer", "kind": "keyword"},
        {"id": "w4", "term": "Growth", "kind": "keyword"},
        {"id": "w5", "term": "Distributed systems", "kind": "keyword"},
        {"id": "w6", "term": "Crypto", "kind": "exclude"},
        {"id": "w7", "term": "Ads platform", "kind": "exclude"},
        {"id": "w8", "term": "Defense", "kind": "exclude"},
        {"id": "w9", "term": "Linear", "kind": "company"},
        {"id": "w10", "term": "Notion", "kind": "company"},
        {"id": "w11", "term": "Vercel", "kind": "company"},
        {"id": "w12", "term": "Stripe", "kind": "company"},
        {"id": "w13", "term": "PostHog", "kind": "company"},
        {"id": "w14", "term": "San Francisco", "kind": "location"},
        {"id": "w15", "term": "New York", "kind": "location"},
        {"id": "w16", "term": "Remote (US)", "kind": "location"},
    ]

    new_term_kind: str = "keyword"

    # ---------- Computed ----------

    @rx.var
    def connected_count(self) -> int:
        return sum(1 for s in self.sources if s["connected"])

    @rx.var
    def total_source_count(self) -> int:
        return len(self.sources)

    @rx.var
    def paused_count(self) -> int:
        return sum(1 for s in self.sources if s["paused"] and s["connected"])

    @rx.var
    def jobs_today_total(self) -> int:
        return sum(s["jobs_today"] for s in self.sources)

    @rx.var
    def filtered_sources(self) -> list[JobSource]:
        q = self.search_query.lower().strip()
        out: list[JobSource] = []
        for s in self.sources:
            if self.kind_filter != "all" and s["kind"] != self.kind_filter:
                continue
            if q:
                blob = (s["name"] + " " + s["description"]).lower()
                if q not in blob:
                    continue
            out.append(s)
        return out

    @rx.var
    def selected_source(self) -> JobSource:
        for s in self.sources:
            if s["id"] == self.selected_id:
                return s
        return self.sources[0]

    @rx.var
    def keyword_terms(self) -> list[WatchlistTerm]:
        return [w for w in self.watchlist if w["kind"] == "keyword"]

    @rx.var
    def exclude_terms(self) -> list[WatchlistTerm]:
        return [w for w in self.watchlist if w["kind"] == "exclude"]

    @rx.var
    def company_terms(self) -> list[WatchlistTerm]:
        return [w for w in self.watchlist if w["kind"] == "company"]

    @rx.var
    def location_terms(self) -> list[WatchlistTerm]:
        return [w for w in self.watchlist if w["kind"] == "location"]

    # ---------- Events ----------

    @rx.event
    def set_search(self, v: str):
        self.search_query = v

    @rx.event
    def set_kind(self, v: str):
        self.kind_filter = v

    @rx.event
    def select_source(self, sid: str):
        self.selected_id = sid

    @rx.event
    def toggle_connected(self, sid: str):
        for s in self.sources:
            if s["id"] == sid:
                s["connected"] = not s["connected"]
                if not s["connected"]:
                    s["paused"] = False
                    s["last_sync"] = "—"
                else:
                    s["last_sync"] = "Just now"
                break

    @rx.event
    def toggle_paused(self, sid: str):
        for s in self.sources:
            if s["id"] == sid:
                s["paused"] = not s["paused"]
                break

    @rx.event
    def set_cadence(self, sid: str, cadence: str):
        for s in self.sources:
            if s["id"] == sid:
                s["sync_cadence"] = cadence
                break

    @rx.event
    def set_selected_cadence(self, cadence: str):
        for s in self.sources:
            if s["id"] == self.selected_id:
                s["sync_cadence"] = cadence
                break

    @rx.event
    def toggle_selected_remote(self):
        for s in self.sources:
            if s["id"] == self.selected_id:
                s["include_remote"] = not s["include_remote"]
                break

    @rx.event
    def toggle_selected_onsite(self):
        for s in self.sources:
            if s["id"] == self.selected_id:
                s["include_onsite"] = not s["include_onsite"]
                break

    @rx.event
    def toggle_selected_hybrid(self):
        for s in self.sources:
            if s["id"] == self.selected_id:
                s["include_hybrid"] = not s["include_hybrid"]
                break

    @rx.event
    def set_selected_min_match(self, v: str):
        try:
            match_val = max(0, min(100, int(float(v))))
        except ValueError:
            match_val = 0
        for s in self.sources:
            if s["id"] == self.selected_id:
                s["min_match"] = match_val
                break

    @rx.event
    def sync_now(self, sid: str):
        for s in self.sources:
            if s["id"] == sid:
                if not s["connected"]:
                    return rx.toast(
                        "Connect this source before syncing.", duration=2500
                    )
                s["last_sync"] = "Just now"
                break
        return rx.toast(
            "Sync requested — new jobs will appear in Discover.", duration=2500
        )

    @rx.event
    def toggle_global_pause(self):
        self.global_pause = not self.global_pause

    @rx.event
    def toggle_quiet_hours(self):
        self.quiet_hours_enabled = not self.quiet_hours_enabled

    @rx.event
    def set_quiet_range(self, v: str):
        self.quiet_hours_range = v

    @rx.event
    def set_max_discoveries(self, v: str):
        try:
            self.max_daily_discoveries = max(1, min(500, int(float(v))))
        except ValueError:
            self.max_daily_discoveries = 60

    @rx.event
    def set_new_term_kind(self, v: str):
        self.new_term_kind = v

    @rx.event
    def add_term(self, form_data: dict):
        term = str(form_data.get("term", "")).strip()
        kind = (
            str(form_data.get("kind", self.new_term_kind)).strip() or "keyword"
        )
        if not term:
            return
        new_id = f"w{len(self.watchlist) + 1}-{len(term)}"
        self.watchlist.append({"id": new_id, "term": term, "kind": kind})

    @rx.event
    def remove_term(self, term_id: str):
        self.watchlist = [w for w in self.watchlist if w["id"] != term_id]
