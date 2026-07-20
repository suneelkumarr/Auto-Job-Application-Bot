import reflex as rx
from app.components.layout import shell
from app.states.profile_state import (
    ProfileState,
    ExperienceEntry,
    EducationEntry,
    TargetRole,
)


def _label(text: str) -> rx.Component:
    return rx.el.label(
        text,
        class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
    )


def _field(
    label: str,
    value: rx.Var,
    on_change,
    placeholder: str = "",
    type_: str = "text",
) -> rx.Component:
    return rx.el.div(
        _label(label),
        rx.el.input(
            default_value=value,
            on_change=on_change.debounce(400),
            placeholder=placeholder,
            type=type_,
            class_name="w-full h-9 px-3 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white mt-1",
        ),
        class_name="flex flex-col",
    )


def _textarea(
    label: str, value: rx.Var, on_change, rows: int = 4
) -> rx.Component:
    return rx.el.div(
        _label(label),
        rx.el.textarea(
            default_value=value,
            on_change=on_change.debounce(500),
            rows=rows,
            class_name="w-full px-3 py-2 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white mt-1 leading-relaxed resize-none",
        ),
        class_name="flex flex-col",
    )


def _toggle(checked: rx.Var, on_click) -> rx.Component:
    return rx.el.button(
        rx.el.span(
            class_name=rx.cond(
                checked,
                "h-3.5 w-3.5 rounded-full bg-white shadow-xs translate-x-4 transition-transform",
                "h-3.5 w-3.5 rounded-full bg-white shadow-xs translate-x-0.5 transition-transform",
            ),
        ),
        on_click=on_click,
        class_name=rx.cond(
            checked,
            "h-5 w-9 rounded-full bg-blue-600 flex items-center transition-colors shrink-0",
            "h-5 w-9 rounded-full bg-gray-200 flex items-center transition-colors shrink-0",
        ),
        type="button",
    )


def _toggle_row(
    icon: str, title: str, detail: str, checked: rx.Var, on_click
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="h-4 w-4 text-gray-500 mt-0.5"),
            rx.el.div(
                rx.el.p(title, class_name="text-sm font-medium text-gray-900"),
                rx.el.p(
                    detail,
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-start gap-2.5 flex-1",
        ),
        _toggle(checked, on_click),
        class_name="flex items-start justify-between gap-3 py-3",
    )


def _profile_header() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.img(
                src=f"https://api.dicebear.com/9.x/notionists/svg?seed={ProfileState.avatar_seed}",
                class_name="h-14 w-14 rounded-full bg-gray-100 border border-gray-200 shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    ProfileState.full_name,
                    class_name="text-lg font-semibold text-gray-900 leading-tight",
                ),
                rx.el.p(
                    ProfileState.headline,
                    class_name="text-sm text-gray-600 mt-0.5",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon("map-pin", class_name="h-3 w-3 text-gray-400"),
                        rx.el.span(
                            ProfileState.location,
                            class_name="text-xs text-gray-600",
                        ),
                        class_name="flex items-center gap-1",
                    ),
                    rx.el.div(
                        rx.icon("mail", class_name="h-3 w-3 text-gray-400"),
                        rx.el.span(
                            ProfileState.email,
                            class_name="text-xs text-gray-600",
                        ),
                        class_name="flex items-center gap-1",
                    ),
                    rx.el.div(
                        rx.icon("banknote", class_name="h-3 w-3 text-gray-400"),
                        rx.el.span(
                            ProfileState.salary_display,
                            class_name="text-xs text-gray-600",
                        ),
                        class_name="flex items-center gap-1",
                    ),
                    class_name="flex items-center gap-3 flex-wrap mt-2",
                ),
                class_name="flex-1 min-w-0",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "Profile completeness",
                        class_name="text-[11px] font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.p(
                        f"{ProfileState.completeness}%",
                        class_name="text-2xl font-semibold text-gray-900 tabular-nums leading-none mt-1",
                    ),
                    rx.el.div(
                        rx.el.div(
                            class_name="h-full bg-blue-600 rounded-full transition-all",
                            style={
                                "width": rx.cond(
                                    ProfileState.completeness >= 100,
                                    "100%",
                                    ProfileState.completeness.to_string() + "%",
                                )
                            },
                        ),
                        class_name="mt-2 h-1.5 w-40 rounded-full bg-gray-100 overflow-hidden",
                    ),
                    class_name="text-right",
                ),
                class_name="shrink-0",
            ),
            class_name="flex items-start gap-4 px-4 py-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "shield-check",
                    class_name="h-3.5 w-3.5 text-blue-600 shrink-0 mt-0.5",
                ),
                rx.el.p(
                    "Your profile powers tailored drafts. It stays local — Applyr never publishes it, submits applications, or shares it with employers on your behalf.",
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-2.5 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 pb-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _identity_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Identity", class_name="text-sm font-semibold text-gray-900"
            ),
            rx.el.p(
                "The basics recruiters and tailored letters address you by.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                _field(
                    "Full name",
                    ProfileState.full_name,
                    ProfileState.set_full_name,
                ),
                _field(
                    "Headline",
                    ProfileState.headline,
                    ProfileState.set_headline,
                    "Senior Product Engineer",
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-3",
            ),
            rx.el.div(
                _field(
                    "Email",
                    ProfileState.email,
                    ProfileState.set_email,
                    type_="email",
                ),
                _field("Phone", ProfileState.phone, ProfileState.set_phone),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-3 mt-3",
            ),
            rx.el.div(
                _field(
                    "Website", ProfileState.website, ProfileState.set_website
                ),
                _field(
                    "LinkedIn", ProfileState.linkedin, ProfileState.set_linkedin
                ),
                _field("GitHub", ProfileState.github, ProfileState.set_github),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-3 mt-3",
            ),
            class_name="p-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _location_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Location & remote preferences",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "Discovery will prioritize matches inside these preferences.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _field(
                "Home city / base",
                ProfileState.location,
                ProfileState.set_location,
            ),
            _textarea(
                "Preferred locations (comma separated)",
                ProfileState.preferred_locations_text,
                ProfileState.set_preferred_locations,
                rows=2,
            ),
            _field(
                "Time zones you'll overlap with",
                ProfileState.time_zones_text,
                ProfileState.set_time_zones,
                "PT, MT, CT, ET, GMT",
            ),
            _field(
                "Work authorization",
                ProfileState.work_authorization,
                ProfileState.set_work_auth,
            ),
            class_name="p-4 flex flex-col gap-3",
        ),
        rx.el.div(
            _toggle_row(
                "globe",
                "Open to remote",
                "Include fully-remote roles in discovery and drafts.",
                ProfileState.open_to_remote,
                ProfileState.toggle_remote,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "building-2",
                "Open to hybrid",
                "Include hybrid roles based in your preferred cities.",
                ProfileState.open_to_hybrid,
                ProfileState.toggle_hybrid,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "map-pin",
                "Open to fully on-site",
                "Include on-site roles inside your preferred cities.",
                ProfileState.open_to_onsite,
                ProfileState.toggle_onsite,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "plane",
                "Open to relocation",
                "Discovery may include great fits outside your current city.",
                ProfileState.open_to_relocation,
                ProfileState.toggle_relocation,
            ),
            class_name="px-4 pb-2 divide-y divide-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _compensation_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Compensation & availability",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "Used to filter discovery — never shared with employers.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                _field(
                    "Min base salary (USD, thousands)",
                    ProfileState.min_base_salary.to_string(),
                    ProfileState.set_min_salary,
                    type_="number",
                ),
                _field(
                    "Max base salary (USD, thousands)",
                    ProfileState.max_base_salary.to_string(),
                    ProfileState.set_max_salary,
                    type_="number",
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-3",
            ),
            rx.el.div(
                rx.el.div(
                    _label("Availability"),
                    rx.el.div(
                        rx.el.select(
                            rx.el.option(
                                "Actively interviewing",
                                value="Actively interviewing",
                            ),
                            rx.el.option(
                                "Casually looking", value="Casually looking"
                            ),
                            rx.el.option("Not looking", value="Not looking"),
                            value=ProfileState.availability,
                            on_change=ProfileState.set_availability,
                            class_name="w-full h-9 pl-3 pr-8 rounded-md border border-gray-200 bg-white text-sm text-gray-900 appearance-none cursor-pointer focus:border-blue-500 outline-hidden",
                        ),
                        rx.icon(
                            "chevron-down",
                            class_name="h-3.5 w-3.5 text-gray-400 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none",
                        ),
                        class_name="relative mt-1",
                    ),
                    class_name="flex flex-col",
                ),
                _field(
                    "Notice period",
                    ProfileState.notice_period,
                    ProfileState.set_notice,
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-3 mt-3",
            ),
            class_name="p-4",
        ),
        rx.el.div(
            _toggle_row(
                "trending-up",
                "Include equity in comp expectations",
                "Tailored letters will mention equity comfort when relevant.",
                ProfileState.include_equity,
                ProfileState.toggle_equity,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "briefcase",
                "Open to contract / consulting",
                "Include contract roles alongside full-time discovery.",
                ProfileState.open_to_contract,
                ProfileState.toggle_contract,
            ),
            class_name="px-4 pb-2 divide-y divide-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _resume_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Resume core", class_name="text-sm font-semibold text-gray-900"
            ),
            rx.el.p(
                "Source of truth for every tailored draft.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _textarea(
                "Summary",
                ProfileState.summary,
                ProfileState.set_summary,
                rows=4,
            ),
            _textarea(
                "Skills (comma separated)",
                ProfileState.skills_text,
                ProfileState.set_skills,
                rows=3,
            ),
            rx.el.div(
                rx.el.p(
                    "Detected skills",
                    class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                ),
                rx.el.div(
                    rx.foreach(
                        ProfileState.skills_list,
                        lambda s: rx.el.span(
                            s,
                            class_name="text-[11px] font-medium text-gray-700 bg-gray-100 border border-gray-200 rounded px-1.5 py-0.5",
                        ),
                    ),
                    class_name="flex flex-wrap gap-1.5 mt-2",
                ),
                class_name="mt-1",
            ),
            class_name="p-4 flex flex-col gap-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("file-text", class_name="h-4 w-4 text-gray-500"),
                    rx.el.div(
                        rx.el.p(
                            ProfileState.resume_filename,
                            class_name="text-sm font-medium text-gray-900 leading-tight",
                        ),
                        rx.el.p(
                            ProfileState.resume_updated,
                            class_name="text-[11px] text-gray-500 mt-0.5",
                        ),
                    ),
                    class_name="flex items-center gap-2.5",
                ),
                rx.el.button(
                    rx.icon("upload", class_name="h-3.5 w-3.5"),
                    "Replace",
                    on_click=ProfileState.replace_resume,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                    type="button",
                ),
                class_name="flex items-center justify-between",
            ),
            rx.el.div(
                _toggle_row(
                    "sparkles",
                    "Auto-tailor per role",
                    "Assistant drafts a tailored resume for every high-match role — you still review and approve before anything is sent.",
                    ProfileState.resume_auto_tailor,
                    ProfileState.toggle_auto_tailor,
                ),
                class_name="mt-1",
            ),
            class_name="px-4 pb-4 pt-2 border-t border-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _experience_row(exp: ExperienceEntry) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    exp["role"],
                    class_name="text-sm font-semibold text-gray-900 leading-tight",
                ),
                rx.el.p(
                    f"{exp['company']} · {exp['location']}",
                    class_name="text-xs text-gray-600 mt-0.5",
                ),
            ),
            rx.el.span(
                exp["dates"], class_name="text-[11px] text-gray-500 shrink-0"
            ),
            class_name="flex items-start justify-between gap-3",
        ),
        rx.el.p(
            exp["summary"],
            class_name="text-xs text-gray-600 mt-1.5 leading-relaxed",
        ),
        rx.el.ul(
            rx.foreach(
                exp["highlights"],
                lambda h: rx.el.li(
                    h,
                    class_name="text-xs text-gray-700 leading-relaxed pl-3 relative before:content-['•'] before:absolute before:left-0 before:text-gray-400",
                ),
            ),
            class_name="flex flex-col gap-1 mt-2",
        ),
        class_name="py-3 border-b border-gray-100 last:border-b-0",
    )


def _experience_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Experience snapshots",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Concise, factual entries. Tailored drafts reference these — never invent new roles.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.button(
                rx.icon("pencil", class_name="h-3 w-3"),
                "Edit in resume file",
                class_name="inline-flex items-center gap-1 h-7 px-2.5 rounded-md border border-gray-200 bg-white text-[11px] font-medium text-gray-700 hover:bg-gray-50",
                type="button",
            ),
            class_name="flex items-center justify-between gap-3 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(ProfileState.experience, _experience_row),
            class_name="px-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _education_row(ed: EducationEntry) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                ed["degree"],
                class_name="text-sm font-semibold text-gray-900 leading-tight",
            ),
            rx.el.p(ed["school"], class_name="text-xs text-gray-600 mt-0.5"),
        ),
        rx.el.span(ed["dates"], class_name="text-[11px] text-gray-500"),
        class_name="flex items-start justify-between gap-3 py-3 border-b border-gray-100 last:border-b-0",
    )


def _education_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Education", class_name="text-sm font-semibold text-gray-900"
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(ProfileState.education, _education_row),
            class_name="px-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _target_row(t: TargetRole) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                t["title"],
                class_name="text-sm font-medium text-gray-900 leading-tight",
            ),
            rx.el.p(t["level"], class_name="text-[11px] text-gray-500 mt-0.5"),
            class_name="flex-1 min-w-0",
        ),
        _toggle(t["active"], lambda: ProfileState.toggle_target(t["id"])),
        rx.el.button(
            rx.icon("x", class_name="h-3.5 w-3.5"),
            on_click=lambda: ProfileState.remove_target(t["id"]),
            class_name="h-7 w-7 rounded-md flex items-center justify-center text-gray-400 hover:bg-gray-100 hover:text-gray-700",
            type="button",
        ),
        class_name="flex items-center gap-3 py-2.5 border-b border-gray-100 last:border-b-0",
    )


def _target_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Target roles",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    f"{ProfileState.active_target_count} active — discovery filters to these role types.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(ProfileState.target_roles, _target_row),
            class_name="px-4",
        ),
        rx.el.form(
            rx.el.div(
                rx.el.input(
                    name="title",
                    placeholder="Add a target role — e.g. Founding Engineer",
                    default_value=ProfileState.new_target_input,
                    class_name="flex-1 h-9 px-3 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white",
                ),
                rx.el.button(
                    rx.icon("plus", class_name="h-3.5 w-3.5"),
                    "Add",
                    class_name="inline-flex items-center gap-1.5 h-9 px-3 rounded-md bg-gray-900 text-white text-sm font-medium hover:bg-gray-800",
                    type="submit",
                ),
                class_name="flex items-center gap-2",
            ),
            on_submit=ProfileState.add_target,
            reset_on_submit=True,
            class_name="px-4 py-3 border-t border-gray-100 bg-gray-50/50",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _company_prefs_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Company preferences",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "Shapes which companies the assistant surfaces — soft signals, not hard filters.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _field(
                "Preferred stages",
                ProfileState.preferred_stages_text,
                ProfileState.set_stages,
                "Seed, Series A, Series B",
            ),
            _field(
                "Preferred company size",
                ProfileState.company_size_pref,
                ProfileState.set_company_size,
                "50 – 500",
            ),
            _field(
                "Avoid industries (comma separated)",
                ProfileState.avoid_industries_text,
                ProfileState.set_avoid_industries,
                "Ads, gambling, defense",
            ),
            _textarea(
                "What matters to you in a team",
                ProfileState.values_text,
                ProfileState.set_values,
                rows=3,
            ),
            class_name="p-4 flex flex-col gap-3",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _footer_actions() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "shield-check", class_name="h-3.5 w-3.5 text-blue-600 shrink-0"
            ),
            rx.el.p(
                "Profile edits stay on your device. Applyr never publishes your resume or contacts employers on your behalf.",
                class_name="text-[11px] text-gray-600 leading-relaxed",
            ),
            class_name="flex items-center gap-2 flex-1 min-w-0",
        ),
        rx.el.button(
            rx.icon("check", class_name="h-3.5 w-3.5"),
            "Save changes",
            on_click=ProfileState.save_profile,
            class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700 shrink-0",
            type="button",
        ),
        class_name="flex items-center gap-3 bg-white border border-gray-200 rounded-lg p-3",
    )


def profile_page() -> rx.Component:
    return shell(
        "Profile & resume",
        "Your base profile — the source of truth for every tailored draft.",
        "profile",
        _profile_header(),
        rx.el.div(
            rx.el.div(
                _identity_card(),
                _resume_card(),
                _experience_card(),
                _education_card(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            rx.el.div(
                _target_card(),
                _location_card(),
                _compensation_card(),
                _company_prefs_card(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-[minmax(0,1fr)_380px] gap-4",
        ),
        _footer_actions(),
    )
