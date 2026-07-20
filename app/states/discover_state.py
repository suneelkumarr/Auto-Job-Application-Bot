import reflex as rx
from typing import TypedDict


class DiscoverJob(TypedDict):
    id: str
    title: str
    company: str
    location: str
    remote: bool
    salary: str
    source: str
    posted: str
    match: int
    seniority: str
    team: str
    description: str
    highlights: list[str]
    keywords: list[str]
    tags: list[str]
    company_size: str
    reasons: list[str]


class DiscoverState(rx.State):
    search_query: str = ""
    source_filter: str = "all"
    seniority_filter: str = "all"
    min_match: int = 0
    only_remote: bool = False
    only_high_match: bool = False
    hide_dismissed: bool = True
    sort_by: str = "match"  # match | posted

    saved_ids: list[str] = []
    dismissed_ids: list[str] = []
    selected_id: str = "d1"

    jobs: list[DiscoverJob] = [
        {
            "id": "d1",
            "title": "Senior Product Engineer",
            "company": "Linear",
            "location": "San Francisco, CA",
            "remote": True,
            "salary": "$180k – $230k",
            "source": "LinkedIn",
            "posted": "12 min ago",
            "match": 94,
            "seniority": "Senior",
            "team": "Product",
            "description": (
                "Linear is looking for a Senior Product Engineer to join our small, "
                "high-agency product team. You'll own product surfaces end-to-end — "
                "from problem framing to ship. We work in TypeScript, React, and "
                "Node.js, care deeply about craft, performance, and design taste, and "
                "expect strong written communication."
            ),
            "highlights": [
                "Own product surfaces end-to-end",
                "Small, high-agency team culture",
                "TypeScript, React, Node.js, tRPC",
                "Strong written communication expected",
            ],
            "keywords": [
                "TypeScript",
                "React",
                "Node.js",
                "tRPC",
                "Product engineering",
                "Experimentation",
            ],
            "tags": ["Product", "TypeScript", "React"],
            "company_size": "51–200",
            "reasons": [
                "Matches your TypeScript + React focus from Ravel.",
                "Product engineering charter aligns with your last 3 years.",
                "Small-team ownership pattern you've operated in before.",
            ],
        },
        {
            "id": "d2",
            "title": "Full-Stack Engineer, Growth",
            "company": "Notion",
            "location": "New York, NY",
            "remote": True,
            "salary": "$165k – $210k",
            "source": "Greenhouse",
            "posted": "38 min ago",
            "match": 91,
            "seniority": "Senior",
            "team": "Growth",
            "description": (
                "Notion's Growth team is hiring a Full-Stack Engineer to own "
                "activation and monetization surfaces. Stack: Next.js, TypeScript, "
                "Postgres. Run experiments end-to-end and partner with PM and data."
            ),
            "highlights": [
                "Activation & monetization ownership",
                "End-to-end experimentation",
                "Next.js + TypeScript + Postgres",
            ],
            "keywords": [
                "Next.js",
                "TypeScript",
                "Postgres",
                "Growth",
                "Experimentation",
                "Activation",
            ],
            "tags": ["Growth", "Next.js", "TypeScript"],
            "company_size": "500–1000",
            "reasons": [
                "Your +9.4% activation result is directly relevant.",
                "Stripe upgrade-flow experience maps to monetization surfaces.",
            ],
        },
        {
            "id": "d3",
            "title": "Staff Software Engineer",
            "company": "Vercel",
            "location": "Remote",
            "remote": True,
            "salary": "$220k – $280k",
            "source": "Company site",
            "posted": "1 hr ago",
            "match": 88,
            "seniority": "Staff",
            "team": "Platform",
            "description": (
                "Vercel is hiring a Staff Software Engineer to work on core platform "
                "and DX. You'll operate high-throughput Node.js services and shape "
                "developer-facing APIs used by hundreds of thousands of teams."
            ),
            "highlights": [
                "Core platform + DX ownership",
                "Node.js at scale",
                "Public developer-facing APIs",
            ],
            "keywords": [
                "Node.js",
                "Platform",
                "DX",
                "APIs",
                "TypeScript",
            ],
            "tags": ["Platform", "Node.js", "DX"],
            "company_size": "201–500",
            "reasons": [
                "tRPC migration work reads as platform+DX experience.",
                "Public-API shaping you did at Kite Labs matches this role.",
            ],
        },
        {
            "id": "d4",
            "title": "Senior Backend Engineer",
            "company": "Stripe",
            "location": "Seattle, WA",
            "remote": False,
            "salary": "$195k – $245k",
            "source": "LinkedIn",
            "posted": "2 hr ago",
            "match": 86,
            "seniority": "Senior",
            "team": "Payments",
            "description": (
                "Join Stripe's Payments Platform team. Design and operate "
                "high-throughput APIs in Go, working on the core money-movement "
                "path. Strong systems fundamentals required."
            ),
            "highlights": [
                "High-throughput Go APIs",
                "Money-movement critical path",
                "Distributed systems",
            ],
            "keywords": ["Go", "APIs", "Payments", "Distributed systems"],
            "tags": ["Go", "Payments", "APIs"],
            "company_size": "5000+",
            "reasons": [
                "Billing rebuild at Kite Labs is directly relevant.",
                "Payments-adjacent domain you've shipped in before.",
            ],
        },
        {
            "id": "d5",
            "title": "Platform Engineer",
            "company": "Figma",
            "location": "San Francisco, CA",
            "remote": True,
            "salary": "$175k – $220k",
            "source": "Lever",
            "posted": "3 hr ago",
            "match": 82,
            "seniority": "Senior",
            "team": "Platform",
            "description": (
                "Figma's Platform team builds the infrastructure that powers real-time "
                "collaboration for millions of users. Rust and Kubernetes experience "
                "a plus."
            ),
            "highlights": [
                "Real-time collaboration infra",
                "Kubernetes + service infra",
                "Design-tool product surface",
            ],
            "keywords": ["Kubernetes", "Rust", "Platform", "Infra"],
            "tags": ["Platform", "Kubernetes", "Rust"],
            "company_size": "1000–5000",
            "reasons": [
                "Kubernetes and infra work aligns with your last year at Ravel.",
            ],
        },
        {
            "id": "d6",
            "title": "Software Engineer, ML Tools",
            "company": "Anthropic",
            "location": "San Francisco, CA",
            "remote": False,
            "salary": "$210k – $260k",
            "source": "Company site",
            "posted": "4 hr ago",
            "match": 79,
            "seniority": "Mid",
            "team": "ML",
            "description": (
                "Build the tools that Anthropic's researchers use every day. Python-heavy "
                "stack, close collaboration with research staff, high autonomy."
            ),
            "highlights": [
                "Internal ML tooling",
                "Python-heavy stack",
                "Research collaboration",
            ],
            "keywords": ["Python", "ML", "Tools", "Internal platforms"],
            "tags": ["Python", "ML", "Tools"],
            "company_size": "201–500",
            "reasons": [
                "Internal-tooling work at Kite Labs is close analog.",
            ],
        },
        {
            "id": "d7",
            "title": "Senior Full-Stack Engineer",
            "company": "PostHog",
            "location": "Remote",
            "remote": True,
            "salary": "$170k – $210k",
            "source": "Company site",
            "posted": "6 hr ago",
            "match": 90,
            "seniority": "Senior",
            "team": "Product",
            "description": (
                "PostHog is hiring a Senior Full-Stack Engineer to work on our "
                "product analytics suite. Django + React, remote-first, "
                "async-heavy culture, high autonomy."
            ),
            "highlights": [
                "Product analytics surface",
                "Django + React",
                "Fully remote, async-first",
            ],
            "keywords": [
                "Django",
                "React",
                "Product",
                "Analytics",
                "Experimentation",
            ],
            "tags": ["Django", "React", "Analytics"],
            "company_size": "51–200",
            "reasons": [
                "Experimentation framework work is directly relevant.",
                "Async-first culture matches your working style notes.",
            ],
        },
        {
            "id": "d8",
            "title": "Senior Software Engineer",
            "company": "Ramp",
            "location": "New York, NY",
            "remote": True,
            "salary": "$200k – $250k",
            "source": "Greenhouse",
            "posted": "8 hr ago",
            "match": 89,
            "seniority": "Senior",
            "team": "Product",
            "description": (
                "Ramp is hiring senior engineers for the finance automation platform. "
                "TypeScript + Node + Postgres, ambitious product roadmap, high ownership."
            ),
            "highlights": [
                "Finance automation platform",
                "TypeScript + Node.js + Postgres",
                "High-ownership culture",
            ],
            "keywords": [
                "TypeScript",
                "Node.js",
                "Postgres",
                "Fintech",
                "APIs",
            ],
            "tags": ["TypeScript", "Fintech", "APIs"],
            "company_size": "501–1000",
            "reasons": [
                "Billing/finance experience reads well here.",
                "Full-stack TypeScript is your bread and butter.",
            ],
        },
        {
            "id": "d9",
            "title": "Product Engineer",
            "company": "Airtable",
            "location": "San Francisco, CA",
            "remote": True,
            "salary": "$170k – $215k",
            "source": "LinkedIn",
            "posted": "10 hr ago",
            "match": 84,
            "seniority": "Senior",
            "team": "Product",
            "description": (
                "Airtable's Product team is hiring engineers who love shipping polished, "
                "user-facing surfaces. React-heavy, close design partnership."
            ),
            "highlights": [
                "User-facing product surfaces",
                "React-heavy stack",
                "Close design partnership",
            ],
            "keywords": ["React", "Product", "TypeScript", "Design"],
            "tags": ["React", "Product"],
            "company_size": "1000–5000",
            "reasons": [
                "Product engineering charter is your recent focus.",
            ],
        },
        {
            "id": "d10",
            "title": "Staff Engineer, Platform",
            "company": "Retool",
            "location": "San Francisco, CA",
            "remote": False,
            "salary": "$230k – $290k",
            "source": "Company site",
            "posted": "12 hr ago",
            "match": 77,
            "seniority": "Staff",
            "team": "Platform",
            "description": (
                "Retool's Platform team builds the runtime that powers thousands "
                "of internal tools. TypeScript-heavy, systems-flavored."
            ),
            "highlights": [
                "Internal-tools runtime",
                "TypeScript at scale",
                "Systems + product blend",
            ],
            "keywords": ["Platform", "TypeScript", "Runtime", "Systems"],
            "tags": ["Platform", "TypeScript"],
            "company_size": "201–500",
            "reasons": [
                "Retool-replacement work at Kite Labs is a fun parallel.",
            ],
        },
        {
            "id": "d11",
            "title": "Senior Software Engineer, Infra",
            "company": "Supabase",
            "location": "Remote",
            "remote": True,
            "salary": "$170k – $220k",
            "source": "Lever",
            "posted": "14 hr ago",
            "match": 81,
            "seniority": "Senior",
            "team": "Infra",
            "description": (
                "Supabase is hiring infra engineers to work on our Postgres-backed "
                "platform. Go + TypeScript, fully remote, open-source culture."
            ),
            "highlights": [
                "Postgres platform infra",
                "Go + TypeScript",
                "Open-source, remote-first",
            ],
            "keywords": ["Go", "Postgres", "Infra", "TypeScript"],
            "tags": ["Infra", "Go", "Postgres"],
            "company_size": "51–200",
            "reasons": [
                "Postgres-heavy backend maps to your Ravel stack.",
            ],
        },
        {
            "id": "d12",
            "title": "Frontend Engineer, Design Systems",
            "company": "Stripe",
            "location": "Remote",
            "remote": True,
            "salary": "$175k – $220k",
            "source": "LinkedIn",
            "posted": "16 hr ago",
            "match": 80,
            "seniority": "Senior",
            "team": "Design Systems",
            "description": (
                "Own the component library and design-system tooling used across "
                "Stripe's products. TypeScript, React, close partnership with design."
            ),
            "highlights": [
                "Design-system library ownership",
                "TypeScript + React",
                "Cross-product surface",
            ],
            "keywords": ["React", "TypeScript", "Design systems", "Tailwind"],
            "tags": ["React", "Design", "TypeScript"],
            "company_size": "5000+",
            "reasons": [
                "Your admin-tool rebuild at Kite Labs is analogous.",
            ],
        },
    ]

    # ---------- Computed ----------

    @rx.var
    def sources(self) -> list[str]:
        seen: list[str] = []
        for j in self.jobs:
            if j["source"] not in seen:
                seen.append(j["source"])
        return seen

    @rx.var
    def seniorities(self) -> list[str]:
        seen: list[str] = []
        for j in self.jobs:
            if j["seniority"] not in seen:
                seen.append(j["seniority"])
        return seen

    @rx.var
    def filtered_jobs(self) -> list[DiscoverJob]:
        q = self.search_query.lower().strip()
        out: list[DiscoverJob] = []
        for j in self.jobs:
            if self.hide_dismissed and j["id"] in self.dismissed_ids:
                continue
            if (
                self.source_filter != "all"
                and j["source"] != self.source_filter
            ):
                continue
            if (
                self.seniority_filter != "all"
                and j["seniority"] != self.seniority_filter
            ):
                continue
            if self.only_remote and not j["remote"]:
                continue
            if self.only_high_match and j["match"] < 85:
                continue
            if j["match"] < self.min_match:
                continue
            if q:
                blob = (
                    j["title"]
                    + " "
                    + j["company"]
                    + " "
                    + j["location"]
                    + " "
                    + j["team"]
                    + " "
                    + " ".join(j["tags"])
                    + " "
                    + " ".join(j["keywords"])
                ).lower()
                if q not in blob:
                    continue
            out.append(j)
        if self.sort_by == "match":
            out.sort(key=lambda x: x["match"], reverse=True)
        return out

    @rx.var
    def selected_job(self) -> DiscoverJob:
        for j in self.jobs:
            if j["id"] == self.selected_id:
                return j
        if self.filtered_jobs:
            return self.filtered_jobs[0]
        return self.jobs[0]

    @rx.var
    def total_count(self) -> int:
        return len(self.jobs)

    @rx.var
    def high_match_count(self) -> int:
        return sum(1 for j in self.jobs if j["match"] >= 85)

    @rx.var
    def remote_count(self) -> int:
        return sum(1 for j in self.jobs if j["remote"])

    @rx.var
    def saved_count(self) -> int:
        return len(self.saved_ids)

    @rx.var
    def dismissed_count(self) -> int:
        return len(self.dismissed_ids)

    @rx.var
    def selected_is_saved(self) -> bool:
        return self.selected_id in self.saved_ids

    @rx.var
    def selected_is_dismissed(self) -> bool:
        return self.selected_id in self.dismissed_ids

    # ---------- Events ----------

    @rx.event
    def set_search(self, value: str):
        self.search_query = value

    @rx.event
    def set_source(self, value: str):
        self.source_filter = value

    @rx.event
    def set_seniority(self, value: str):
        self.seniority_filter = value

    @rx.event
    def set_min_match(self, value: str):
        try:
            self.min_match = max(0, min(100, int(float(value))))
        except ValueError:
            self.min_match = 0

    @rx.event
    def toggle_remote(self):
        self.only_remote = not self.only_remote

    @rx.event
    def toggle_high_match(self):
        self.only_high_match = not self.only_high_match

    @rx.event
    def toggle_hide_dismissed(self):
        self.hide_dismissed = not self.hide_dismissed

    @rx.event
    def set_sort(self, value: str):
        self.sort_by = value

    @rx.event
    def clear_filters(self):
        self.search_query = ""
        self.source_filter = "all"
        self.seniority_filter = "all"
        self.min_match = 0
        self.only_remote = False
        self.only_high_match = False
        self.sort_by = "match"

    @rx.event
    def select_job(self, job_id: str):
        self.selected_id = job_id

    @rx.event
    def toggle_save(self, job_id: str):
        if job_id in self.saved_ids:
            self.saved_ids.remove(job_id)
        else:
            self.saved_ids.append(job_id)
            if job_id in self.dismissed_ids:
                self.dismissed_ids.remove(job_id)

    @rx.event
    def dismiss(self, job_id: str):
        if job_id not in self.dismissed_ids:
            self.dismissed_ids.append(job_id)
        if job_id in self.saved_ids:
            self.saved_ids.remove(job_id)
        return rx.toast(
            "Dismissed. Assistant will stop surfacing similar roles.",
            duration=2500,
        )

    @rx.event
    def undismiss(self, job_id: str):
        if job_id in self.dismissed_ids:
            self.dismissed_ids.remove(job_id)

    @rx.event
    def send_to_tailor(self, job_id: str):
        self.selected_id = job_id
        return rx.toast(
            "Sent to tailor drafts — nothing is submitted until you approve.",
            duration=3000,
        )
