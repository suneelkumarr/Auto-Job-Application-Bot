import reflex as rx
from typing import TypedDict


class TargetJob(TypedDict):
    id: str
    title: str
    company: str
    location: str
    remote: bool
    salary: str
    source: str
    description: str
    keywords: list[str]


class ExperienceItem(TypedDict):
    id: str
    role: str
    company: str
    dates: str
    bullets: list[str]


class DraftSection(TypedDict):
    id: str
    label: str
    icon: str
    kind: str


class TailorState(rx.State):
    selected_job_id: str = "j1"
    active_section: str = "summary"

    # Draft statuses per section: draft | needs_review | approved
    status_summary: str = "needs_review"
    status_bullets: str = "draft"
    status_cover: str = "needs_review"
    status_recruiter: str = "draft"

    # Profile fields
    full_name: str = "Alex Morgan"
    headline: str = "Senior Product Engineer • Full-stack, DX, growth"
    email: str = "alex@applyr.dev"
    phone: str = "+1 (415) 555-0142"
    location: str = "San Francisco, CA · Open to remote"
    summary: str = (
        "Product-minded engineer with 8+ years shipping polished web products at "
        "high-growth startups. I care about DX, tight feedback loops, and turning "
        "vague problems into shipped features. Comfortable across Python, TypeScript, "
        "and infra glue."
    )
    skills_text: str = (
        "Python, TypeScript, React, Next.js, Node.js, Postgres, Go, Kubernetes, "
        "Tailwind, tRPC, Playwright, Datadog, LaunchDarkly, Growth experimentation"
    )

    experience: list[ExperienceItem] = [
        {
            "id": "e1",
            "role": "Senior Software Engineer",
            "company": "Ravel (Series B, dev tools)",
            "dates": "2022 — Present",
            "bullets": [
                "Led migration from a Rails monolith to a Next.js + tRPC stack — cut p75 nav latency 61% and enabled 3 product teams to ship independently.",
                "Built an experimentation framework used across 4 surfaces; drove +9.4% activation in first quarter after launch.",
                "Mentored 3 engineers; ran the weekly product-engineering review that unblocked ~20 shipped changes/mo.",
            ],
        },
        {
            "id": "e2",
            "role": "Full-Stack Engineer",
            "company": "Kite Labs",
            "dates": "2019 — 2022",
            "bullets": [
                "Owned billing and self-serve onboarding; shipped a Stripe-based upgrade flow that lifted paid conversion 22%.",
                "Rebuilt the internal admin tool in React + Postgres, replacing a fragile Retool setup used by 40 CX teammates.",
            ],
        },
        {
            "id": "e3",
            "role": "Software Engineer",
            "company": "Northwind Studio",
            "dates": "2016 — 2019",
            "bullets": [
                "Shipped the first mobile web experience — grew mobile DAU 3.4x over 18 months.",
                "Introduced Playwright end-to-end tests and a preview-deploy workflow; halved regression bugs in prod.",
            ],
        },
    ]

    # Drafts
    draft_summary: str = (
        "Senior product engineer with 8+ years building polished, high-leverage "
        "product surfaces at high-growth startups. I care about DX, tight feedback "
        "loops, and turning vague problems into shipped features. Recent focus: "
        "TypeScript + React + tRPC stacks, experimentation frameworks, and "
        "collaborative product review culture — a strong fit for Linear's product "
        "engineering charter."
    )

    draft_bullets: str = (
        "• Led migration to a Next.js + tRPC stack, cutting p75 nav latency 61% and unlocking parallel product delivery for 3 teams — the kind of platform work Linear values.\n"
        "• Built an experimentation framework across 4 product surfaces, driving +9.4% activation in the quarter after launch.\n"
        "• Mentored 3 engineers and ran a weekly product-engineering review that unblocked ~20 shipped changes/mo.\n"
        "• Owned self-serve billing at Kite Labs (Stripe upgrade flow) — lifted paid conversion 22%.\n"
        "• Consistent pattern: taking on ambiguous, cross-cutting product problems and shipping a shipped, measurable, opinionated answer."
    )

    draft_cover: str = (
        "Hi Linear team,\n\n"
        "I've been a Linear user since 2021 and the product's opinionated calm is exactly the "
        "kind of software I want to build. I'm applying for the Senior Product Engineer role "
        "because the surface area — real product ownership, tight iteration, high craft bar — "
        "matches how I've operated for the last eight years.\n\n"
        "At Ravel I led our migration to a Next.js + tRPC stack, cutting p75 navigation latency 61% "
        "and giving three product teams the ability to ship independently. I also built an "
        "experimentation framework that lifted activation +9.4% in one quarter. Before that at Kite Labs "
        "I owned a self-serve billing rebuild that lifted paid conversion 22%.\n\n"
        "What excites me about Linear specifically: the emphasis on writing, on shipping something "
        "you'd actually want to use, and on small teams owning outcomes end-to-end. I'd love to "
        "bring that same posture to your product engineering group.\n\n"
        "Happy to share more work samples or walk through past shipped projects.\n\n"
        "Best,\nAlex Morgan"
    )

    draft_recruiter: str = (
        "Hi {recruiter},\n\n"
        "I saw Linear opened a Senior Product Engineer role — I wanted to reach out directly "
        "because it's genuinely one of the few teams I'd move for. Quick relevance check:\n\n"
        "• 8 yrs full-stack; last 3 focused on Next.js + tRPC product surfaces.\n"
        "• Led a migration that cut p75 latency 61% and unlocked parallel team delivery.\n"
        "• Built an experimentation framework that lifted activation +9.4%.\n\n"
        "I've submitted an application through your careers page — happy to send work samples "
        "or a short async loom if that's useful. No rush on your end; just wanted to introduce myself.\n\n"
        "Thanks,\nAlex"
    )

    target_jobs: list[TargetJob] = [
        {
            "id": "j1",
            "title": "Senior Product Engineer",
            "company": "Linear",
            "location": "San Francisco, CA",
            "remote": True,
            "salary": "$180k – $230k",
            "source": "LinkedIn",
            "description": (
                "Linear is looking for a Senior Product Engineer to join our small, "
                "high-agency product team. You'll own product surfaces end-to-end — "
                "from problem framing to ship. We work in TypeScript, React, and "
                "Node.js, care deeply about craft, performance, and design taste, and "
                "expect strong written communication. You'll partner closely with "
                "design and drive experimentation across growth and core product "
                "surfaces. Bonus: experience with tRPC, DX tooling, or building "
                "internal frameworks."
            ),
            "keywords": [
                "TypeScript",
                "React",
                "Node.js",
                "Product engineering",
                "tRPC",
                "Experimentation",
                "Design partnership",
                "Written communication",
                "Performance",
                "DX",
            ],
        },
        {
            "id": "j2",
            "title": "Full-Stack Engineer, Growth",
            "company": "Notion",
            "location": "New York, NY",
            "remote": True,
            "salary": "$165k – $210k",
            "source": "Greenhouse",
            "description": (
                "Notion's Growth team is hiring a Full-Stack Engineer to own "
                "activation and monetization surfaces. Stack: Next.js, TypeScript, "
                "Postgres. You'll run experiments end-to-end — hypothesis, design "
                "partnership, ship, analyze — and partner with PM and data. Strong "
                "product judgment and a bias toward shipping required."
            ),
            "keywords": [
                "Next.js",
                "TypeScript",
                "Postgres",
                "Growth",
                "Experimentation",
                "Activation",
                "Monetization",
                "Product judgment",
            ],
        },
        {
            "id": "j4",
            "title": "Senior Backend Engineer",
            "company": "Stripe",
            "location": "Seattle, WA",
            "remote": False,
            "salary": "$195k – $245k",
            "source": "LinkedIn",
            "description": (
                "Join Stripe's Payments Platform team. You'll design and operate "
                "high-throughput APIs in Go, working on the core money-movement "
                "path. Strong systems fundamentals, distributed systems experience, "
                "and a track record of operating critical services required."
            ),
            "keywords": [
                "Go",
                "APIs",
                "Distributed systems",
                "Payments",
                "High-throughput",
                "Reliability",
                "Systems design",
            ],
        },
    ]

    sections: list[DraftSection] = [
        {
            "id": "summary",
            "label": "Resume summary",
            "icon": "user-round",
            "kind": "resume",
        },
        {
            "id": "bullets",
            "label": "Experience bullets",
            "icon": "list",
            "kind": "resume",
        },
        {
            "id": "cover",
            "label": "Cover letter",
            "icon": "mail",
            "kind": "letter",
        },
        {
            "id": "recruiter",
            "label": "Recruiter message",
            "icon": "message-square",
            "kind": "outreach",
        },
    ]

    @rx.var
    def selected_job(self) -> TargetJob:
        for j in self.target_jobs:
            if j["id"] == self.selected_job_id:
                return j
        return self.target_jobs[0]

    @rx.var
    def profile_terms(self) -> list[str]:
        blob = " ".join(
            [
                self.summary,
                self.skills_text,
                " ".join(b for e in self.experience for b in e["bullets"]),
                " ".join(e["role"] for e in self.experience),
            ]
        ).lower()
        return [t for t in blob.replace(",", " ").split() if t]

    @rx.var
    def matched_keywords(self) -> list[str]:
        terms = self.profile_terms
        blob = " ".join(terms)
        return [k for k in self.selected_job["keywords"] if k.lower() in blob]

    @rx.var
    def missing_keywords(self) -> list[str]:
        terms = self.profile_terms
        blob = " ".join(terms)
        return [
            k for k in self.selected_job["keywords"] if k.lower() not in blob
        ]

    @rx.var
    def match_score(self) -> int:
        total = len(self.selected_job["keywords"])
        if total == 0:
            return 0
        return int(round(100 * len(self.matched_keywords) / total))

    @rx.var
    def active_draft_text(self) -> str:
        mapping = {
            "summary": self.draft_summary,
            "bullets": self.draft_bullets,
            "cover": self.draft_cover,
            "recruiter": self.draft_recruiter,
        }
        return mapping.get(self.active_section, "")

    @rx.var
    def active_draft_status(self) -> str:
        mapping = {
            "summary": self.status_summary,
            "bullets": self.status_bullets,
            "cover": self.status_cover,
            "recruiter": self.status_recruiter,
        }
        return mapping.get(self.active_section, "draft")

    @rx.var
    def active_section_label(self) -> str:
        for s in self.sections:
            if s["id"] == self.active_section:
                return s["label"]
        return ""

    @rx.var
    def approved_count(self) -> int:
        return sum(
            1
            for s in [
                self.status_summary,
                self.status_bullets,
                self.status_cover,
                self.status_recruiter,
            ]
            if s == "approved"
        )

    @rx.var
    def total_sections(self) -> int:
        return 4

    @rx.event
    def select_job(self, job_id: str):
        self.selected_job_id = job_id

    @rx.event
    def select_section(self, section_id: str):
        self.active_section = section_id

    @rx.event
    def update_draft(self, value: str):
        if self.active_section == "summary":
            self.draft_summary = value
            self.status_summary = "needs_review"
        elif self.active_section == "bullets":
            self.draft_bullets = value
            self.status_bullets = "needs_review"
        elif self.active_section == "cover":
            self.draft_cover = value
            self.status_cover = "needs_review"
        elif self.active_section == "recruiter":
            self.draft_recruiter = value
            self.status_recruiter = "needs_review"

    def _apply_status(self, status: str):
        if self.active_section == "summary":
            self.status_summary = status
        elif self.active_section == "bullets":
            self.status_bullets = status
        elif self.active_section == "cover":
            self.status_cover = status
        elif self.active_section == "recruiter":
            self.status_recruiter = status

    @rx.event
    def set_status(self, status: str):
        self._apply_status(status)

    @rx.event
    def approve_active(self):
        self._apply_status("approved")

    @rx.event
    def request_review(self):
        self._apply_status("needs_review")

    @rx.event
    def reset_to_draft(self):
        self._apply_status("draft")

    @rx.event
    def regenerate_active(self):
        # Local regeneration: keep content, mark as needs_review, notify user.
        self._apply_status("needs_review")
        return rx.toast(
            "Draft refreshed — please review before sending.",
            duration=3000,
        )

    @rx.event
    def set_full_name(self, v: str):
        self.full_name = v

    @rx.event
    def set_headline(self, v: str):
        self.headline = v

    @rx.event
    def set_email(self, v: str):
        self.email = v

    @rx.event
    def set_phone(self, v: str):
        self.phone = v

    @rx.event
    def set_location(self, v: str):
        self.location = v

    @rx.event
    def set_summary(self, v: str):
        self.summary = v

    @rx.event
    def set_skills(self, v: str):
        self.skills_text = v
