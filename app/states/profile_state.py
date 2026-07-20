import reflex as rx
from typing import TypedDict


class ExperienceEntry(TypedDict):
    id: str
    role: str
    company: str
    dates: str
    location: str
    summary: str
    highlights: list[str]


class EducationEntry(TypedDict):
    id: str
    school: str
    degree: str
    dates: str


class TargetRole(TypedDict):
    id: str
    title: str
    level: str
    active: bool


class ProfileState(rx.State):
    # Identity
    full_name: str = "Alex Morgan"
    headline: str = "Senior Product Engineer • Full-stack, DX, growth"
    email: str = "alex@applyr.dev"
    phone: str = "+1 (415) 555-0142"
    website: str = "https://alexmorgan.dev"
    linkedin: str = "linkedin.com/in/alexmorgan"
    github: str = "github.com/alexmorgan"
    avatar_seed: str = "alex-morgan"

    # Location & work preferences
    location: str = "San Francisco, CA"
    open_to_remote: bool = True
    open_to_hybrid: bool = True
    open_to_onsite: bool = False
    open_to_relocation: bool = False
    preferred_locations_text: str = "San Francisco, New York, Remote (US)"
    time_zones_text: str = "PT, MT, CT, ET"
    work_authorization: str = "US Citizen — no sponsorship needed"

    # Compensation & role
    min_base_salary: int = 180
    max_base_salary: int = 260
    include_equity: bool = True
    open_to_contract: bool = False
    notice_period: str = "2 weeks"
    availability: str = "Actively interviewing"

    # Company preferences
    preferred_stages_text: str = "Seed, Series A, Series B, Series C"
    company_size_pref: str = "50 – 500"
    avoid_industries_text: str = "Ads, gambling, defense"
    values_text: str = (
        "Small teams, high ownership, strong writing culture, remote-friendly, "
        "product-minded engineers"
    )

    # Resume core
    summary: str = (
        "Product-minded engineer with 8+ years shipping polished web products at "
        "high-growth startups. I care about DX, tight feedback loops, and turning "
        "vague problems into shipped features. Comfortable across Python, "
        "TypeScript, and infra glue."
    )
    skills_text: str = (
        "Python, TypeScript, React, Next.js, Node.js, Postgres, Go, Kubernetes, "
        "Tailwind, tRPC, Playwright, Datadog, LaunchDarkly, Growth experimentation"
    )

    experience: list[ExperienceEntry] = [
        {
            "id": "e1",
            "role": "Senior Software Engineer",
            "company": "Ravel (Series B, dev tools)",
            "dates": "2022 — Present",
            "location": "San Francisco, CA",
            "summary": "Product engineering on developer-facing surfaces.",
            "highlights": [
                "Led migration from Rails monolith to Next.js + tRPC — cut p75 nav latency 61%.",
                "Built an experimentation framework across 4 surfaces; drove +9.4% activation in Q1.",
                "Mentored 3 engineers; ran the weekly product-engineering review.",
            ],
        },
        {
            "id": "e2",
            "role": "Full-Stack Engineer",
            "company": "Kite Labs",
            "dates": "2019 — 2022",
            "location": "Remote",
            "summary": "Billing, onboarding, and internal tools.",
            "highlights": [
                "Shipped Stripe-based upgrade flow — lifted paid conversion 22%.",
                "Rebuilt internal admin tool in React + Postgres, replacing a fragile Retool setup.",
            ],
        },
        {
            "id": "e3",
            "role": "Software Engineer",
            "company": "Northwind Studio",
            "dates": "2016 — 2019",
            "location": "New York, NY",
            "summary": "Mobile web platform and test infrastructure.",
            "highlights": [
                "Shipped the first mobile web experience — grew mobile DAU 3.4x over 18 months.",
                "Introduced Playwright e2e tests and preview-deploy workflow; halved regression bugs.",
            ],
        },
    ]

    education: list[EducationEntry] = [
        {
            "id": "ed1",
            "school": "University of Michigan",
            "degree": "B.S. Computer Science",
            "dates": "2012 — 2016",
        },
    ]

    target_roles: list[TargetRole] = [
        {
            "id": "t1",
            "title": "Senior Product Engineer",
            "level": "Senior",
            "active": True,
        },
        {
            "id": "t2",
            "title": "Full-Stack Engineer",
            "level": "Senior",
            "active": True,
        },
        {
            "id": "t3",
            "title": "Staff Software Engineer",
            "level": "Staff",
            "active": True,
        },
        {
            "id": "t4",
            "title": "Growth Engineer",
            "level": "Senior",
            "active": False,
        },
        {
            "id": "t5",
            "title": "Platform Engineer",
            "level": "Senior",
            "active": False,
        },
    ]

    new_target_input: str = ""

    # Resume assets
    resume_filename: str = "alex-morgan-resume-2024.pdf"
    resume_updated: str = "Updated 3 days ago"
    resume_auto_tailor: bool = True

    # ---------- Computed ----------

    @rx.var
    def skills_list(self) -> list[str]:
        return [s.strip() for s in self.skills_text.split(",") if s.strip()]

    @rx.var
    def preferred_locations(self) -> list[str]:
        return [
            s.strip()
            for s in self.preferred_locations_text.split(",")
            if s.strip()
        ]

    @rx.var
    def preferred_stages(self) -> list[str]:
        return [
            s.strip()
            for s in self.preferred_stages_text.split(",")
            if s.strip()
        ]

    @rx.var
    def avoid_industries(self) -> list[str]:
        return [
            s.strip()
            for s in self.avoid_industries_text.split(",")
            if s.strip()
        ]

    @rx.var
    def active_target_count(self) -> int:
        return sum(1 for t in self.target_roles if t["active"])

    @rx.var
    def completeness(self) -> int:
        checks = [
            bool(self.full_name.strip()),
            bool(self.headline.strip()),
            bool(self.email.strip()),
            bool(self.location.strip()),
            bool(self.summary.strip()),
            len(self.skills_list) >= 5,
            len(self.experience) >= 1,
            self.active_target_count >= 1,
            len(self.preferred_locations) >= 1,
            self.min_base_salary > 0,
        ]
        return int(round(100 * sum(1 for c in checks if c) / len(checks)))

    @rx.var
    def salary_display(self) -> str:
        return f"${self.min_base_salary}k – ${self.max_base_salary}k base"

    # ---------- Events ----------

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
    def set_website(self, v: str):
        self.website = v

    @rx.event
    def set_linkedin(self, v: str):
        self.linkedin = v

    @rx.event
    def set_github(self, v: str):
        self.github = v

    @rx.event
    def set_location(self, v: str):
        self.location = v

    @rx.event
    def toggle_remote(self):
        self.open_to_remote = not self.open_to_remote

    @rx.event
    def toggle_hybrid(self):
        self.open_to_hybrid = not self.open_to_hybrid

    @rx.event
    def toggle_onsite(self):
        self.open_to_onsite = not self.open_to_onsite

    @rx.event
    def toggle_relocation(self):
        self.open_to_relocation = not self.open_to_relocation

    @rx.event
    def set_preferred_locations(self, v: str):
        self.preferred_locations_text = v

    @rx.event
    def set_time_zones(self, v: str):
        self.time_zones_text = v

    @rx.event
    def set_work_auth(self, v: str):
        self.work_authorization = v

    @rx.event
    def set_min_salary(self, v: str):
        try:
            self.min_base_salary = max(0, min(1000, int(float(v))))
        except ValueError:
            self.min_base_salary = 0

    @rx.event
    def set_max_salary(self, v: str):
        try:
            self.max_base_salary = max(0, min(1000, int(float(v))))
        except ValueError:
            self.max_base_salary = 0

    @rx.event
    def toggle_equity(self):
        self.include_equity = not self.include_equity

    @rx.event
    def toggle_contract(self):
        self.open_to_contract = not self.open_to_contract

    @rx.event
    def set_notice(self, v: str):
        self.notice_period = v

    @rx.event
    def set_availability(self, v: str):
        self.availability = v

    @rx.event
    def set_stages(self, v: str):
        self.preferred_stages_text = v

    @rx.event
    def set_company_size(self, v: str):
        self.company_size_pref = v

    @rx.event
    def set_avoid_industries(self, v: str):
        self.avoid_industries_text = v

    @rx.event
    def set_values(self, v: str):
        self.values_text = v

    @rx.event
    def set_summary(self, v: str):
        self.summary = v

    @rx.event
    def set_skills(self, v: str):
        self.skills_text = v

    @rx.event
    def toggle_target(self, role_id: str):
        for t in self.target_roles:
            if t["id"] == role_id:
                t["active"] = not t["active"]
                break

    @rx.event
    def set_new_target(self, v: str):
        self.new_target_input = v

    @rx.event
    def add_target(self, form_data: dict):
        title = str(form_data.get("title", "")).strip()
        if not title:
            return
        new_id = f"t{len(self.target_roles) + 1}"
        self.target_roles.append(
            {"id": new_id, "title": title, "level": "Senior", "active": True}
        )
        self.new_target_input = ""

    @rx.event
    def remove_target(self, role_id: str):
        self.target_roles = [t for t in self.target_roles if t["id"] != role_id]

    @rx.event
    def toggle_auto_tailor(self):
        self.resume_auto_tailor = not self.resume_auto_tailor

    @rx.event
    def replace_resume(self):
        return rx.toast(
            "Resume replacement is a local action — nothing is uploaded.",
            duration=2500,
        )

    @rx.event
    def save_profile(self):
        return rx.toast(
            "Profile saved locally. Future drafts will use these preferences.",
            duration=3000,
        )
