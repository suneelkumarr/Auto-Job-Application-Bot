import reflex as rx
from app.states.tailor_state import TailorState, DraftSection


def _status_pill(status: rx.Var) -> rx.Component:
    return rx.match(
        status,
        (
            "approved",
            rx.el.span(
                rx.icon("check", class_name="h-3 w-3"),
                "Approved",
                class_name="inline-flex items-center gap-1 text-[11px] font-medium px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-100",
            ),
        ),
        (
            "needs_review",
            rx.el.span(
                rx.icon("eye", class_name="h-3 w-3"),
                "Needs your review",
                class_name="inline-flex items-center gap-1 text-[11px] font-medium px-2 py-0.5 rounded-full bg-amber-50 text-amber-700 border border-amber-100",
            ),
        ),
        rx.el.span(
            rx.icon("pencil", class_name="h-3 w-3"),
            "Draft",
            class_name="inline-flex items-center gap-1 text-[11px] font-medium px-2 py-0.5 rounded-full bg-gray-100 text-gray-600 border border-gray-200",
        ),
    )


def _section_tab(section: DraftSection) -> rx.Component:
    is_active = TailorState.active_section == section["id"]
    status = rx.match(
        section["id"],
        ("summary", TailorState.status_summary),
        ("bullets", TailorState.status_bullets),
        ("cover", TailorState.status_cover),
        ("recruiter", TailorState.status_recruiter),
        "draft",
    )
    return rx.el.button(
        rx.icon(section["icon"], class_name="h-3.5 w-3.5"),
        rx.el.span(section["label"]),
        rx.el.span(
            class_name=rx.match(
                status,
                ("approved", "h-1.5 w-1.5 rounded-full bg-emerald-500"),
                ("needs_review", "h-1.5 w-1.5 rounded-full bg-amber-500"),
                "h-1.5 w-1.5 rounded-full bg-gray-300",
            ),
        ),
        on_click=lambda: TailorState.select_section(section["id"]),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-1.5 h-8 px-3 rounded-md bg-white border border-gray-200 text-sm font-medium text-gray-900",
            "flex items-center gap-1.5 h-8 px-3 rounded-md text-sm font-medium text-gray-600 hover:bg-white/60",
        ),
        type="button",
    )


def _tone_hint() -> rx.Component:
    return rx.match(
        TailorState.active_section,
        (
            "summary",
            rx.el.p(
                "Tighten the summary to reflect the JD's emphasis on product ownership and TypeScript/React. Keep it honest — 3–4 lines max.",
                class_name="text-[11px] text-gray-500 leading-relaxed",
            ),
        ),
        (
            "bullets",
            rx.el.p(
                "Lead each bullet with impact, then the action. Weave in JD keywords only where they're truthfully yours.",
                class_name="text-[11px] text-gray-500 leading-relaxed",
            ),
        ),
        (
            "cover",
            rx.el.p(
                "Speak like a person, not a template. Show you know the company. Keep it under 4 short paragraphs.",
                class_name="text-[11px] text-gray-500 leading-relaxed",
            ),
        ),
        (
            "recruiter",
            rx.el.p(
                "Short, respectful, opt-out friendly. Never bypass an active recruiter conversation or send unsolicited follow-ups.",
                class_name="text-[11px] text-gray-500 leading-relaxed",
            ),
        ),
        rx.el.p("", class_name="text-[11px] text-gray-500"),
    )


def draft_workspace() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Drafts",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    f"Tailored to {TailorState.selected_job['company']} · {TailorState.selected_job['title']}",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.div(
                rx.el.span(
                    f"{TailorState.approved_count} of {TailorState.total_sections} approved",
                    class_name="text-[11px] text-gray-500",
                ),
                _status_pill(TailorState.active_draft_status),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-start justify-between gap-4 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                rx.foreach(TailorState.sections, _section_tab),
                class_name="flex items-center gap-1 p-1 rounded-lg bg-gray-100 w-fit",
            ),
            class_name="px-4 pt-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        TailorState.active_section_label,
                        class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                    ),
                    _tone_hint(),
                    class_name="flex-1 min-w-0",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("refresh-cw", class_name="h-3 w-3"),
                        "Regenerate",
                        on_click=TailorState.regenerate_active,
                        class_name="inline-flex items-center gap-1 h-7 px-2.5 rounded-md border border-gray-200 bg-white text-[11px] font-medium text-gray-700 hover:bg-gray-50",
                        type="button",
                    ),
                    rx.el.button(
                        rx.icon("copy", class_name="h-3 w-3"),
                        "Copy",
                        on_click=rx.set_clipboard(
                            TailorState.active_draft_text
                        ),
                        class_name="inline-flex items-center gap-1 h-7 px-2.5 rounded-md border border-gray-200 bg-white text-[11px] font-medium text-gray-700 hover:bg-gray-50",
                        type="button",
                    ),
                    class_name="flex items-center gap-1.5 shrink-0",
                ),
                class_name="flex items-start justify-between gap-3 mb-2",
            ),
            rx.el.textarea(
                default_value=TailorState.active_draft_text,
                on_change=TailorState.update_draft.debounce(500),
                rows=16,
                class_name="w-full px-3.5 py-3 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 leading-relaxed resize-none font-mono",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "shield-check",
                        class_name="h-3.5 w-3.5 text-blue-600 shrink-0 mt-0.5",
                    ),
                    rx.el.p(
                        "This draft is local. Nothing is sent, submitted, or shared until you approve it and take action outside the app.",
                        class_name="text-[11px] text-gray-600 leading-relaxed",
                    ),
                    class_name="flex items-start gap-2 p-2.5 rounded-md bg-blue-50/60 border border-blue-100",
                ),
                class_name="mt-3",
            ),
            class_name="px-4 py-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.button(
                    rx.icon("rotate-ccw", class_name="h-3.5 w-3.5"),
                    "Back to draft",
                    on_click=TailorState.reset_to_draft,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md text-sm font-medium text-gray-600 hover:bg-gray-100",
                    type="button",
                ),
                class_name="flex items-center gap-1",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("eye", class_name="h-3.5 w-3.5"),
                    "Mark for review",
                    on_click=TailorState.request_review,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                    type="button",
                ),
                rx.cond(
                    TailorState.active_draft_status == "approved",
                    rx.el.button(
                        rx.icon("check", class_name="h-3.5 w-3.5"),
                        "Approved",
                        class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-emerald-600 text-white text-sm font-medium",
                        type="button",
                        disabled=True,
                    ),
                    rx.el.button(
                        rx.icon("check", class_name="h-3.5 w-3.5"),
                        "Approve draft",
                        on_click=TailorState.approve_active,
                        class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700",
                        type="button",
                    ),
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-center justify-between px-4 py-3 border-t border-gray-200 bg-gray-50/50 rounded-b-lg",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )
