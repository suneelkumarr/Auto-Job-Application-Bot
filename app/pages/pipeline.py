import reflex as rx
from app.components.layout import shell
from app.components.pipeline.safety_bar import safety_bar
from app.components.pipeline.status_badge import status_badge
from app.states.pipeline_state import PipelineState, Application, STATUSES


def _stat_pill(label: str, value: rx.Var, tone: str) -> rx.Component:
    tone_cls = {
        "amber": "text-amber-700 bg-amber-50 border-amber-100",
        "blue": "text-blue-700 bg-blue-50 border-blue-100",
        "violet": "text-violet-700 bg-violet-50 border-violet-100",
        "indigo": "text-indigo-700 bg-indigo-50 border-indigo-100",
        "emerald": "text-emerald-700 bg-emerald-50 border-emerald-100",
        "gray": "text-gray-700 bg-gray-50 border-gray-200",
    }[tone]
    return rx.el.div(
        rx.el.p(label, class_name="text-[11px] font-medium text-gray-500"),
        rx.el.p(
            value,
            class_name="text-lg font-semibold text-gray-900 mt-0.5 tabular-nums leading-none",
        ),
        class_name=f"rounded-md border px-3 py-2 {tone_cls}",
    )


def _stat_row() -> rx.Component:
    return rx.el.div(
        _stat_pill("Awaiting review", PipelineState.count_awaiting, "amber"),
        _stat_pill("Approved", PipelineState.count_approved, "blue"),
        _stat_pill("Submitted", PipelineState.count_submitted, "violet"),
        _stat_pill("Interview", PipelineState.count_interview, "indigo"),
        _stat_pill("Offer", PipelineState.count_offer, "emerald"),
        _stat_pill("Drafts", PipelineState.count_draft, "gray"),
        class_name="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2",
    )


def _status_filter_btn(label: str, value: str) -> rx.Component:
    active = PipelineState.status_filter == value
    return rx.el.button(
        label,
        on_click=lambda: PipelineState.set_status_filter(value),
        class_name=rx.cond(
            active,
            "h-7 px-2.5 rounded-md bg-gray-900 text-white text-xs font-medium",
            "h-7 px-2.5 rounded-md text-xs font-medium text-gray-600 hover:bg-gray-100",
        ),
        type="button",
    )


def _filters() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "search", class_name="h-3.5 w-3.5 text-gray-400 shrink-0"
                ),
                rx.el.input(
                    placeholder="Search company, role, tag…",
                    default_value=PipelineState.search_query,
                    on_change=PipelineState.set_search.debounce(500),
                    class_name="bg-transparent border-0 outline-hidden text-sm placeholder:text-gray-400 flex-1 min-w-0",
                ),
                class_name="flex items-center gap-2 h-9 px-3 rounded-md border border-gray-200 bg-white flex-1 min-w-[240px]",
            ),
            rx.el.div(
                rx.el.select(
                    rx.el.option("All sources", value="all"),
                    rx.foreach(
                        PipelineState.sources,
                        lambda s: rx.el.option(s, value=s),
                    ),
                    value=PipelineState.source_filter,
                    on_change=PipelineState.set_source_filter,
                    class_name="h-9 pl-3 pr-8 rounded-md border border-gray-200 bg-white text-sm text-gray-700 appearance-none cursor-pointer focus:border-blue-500 outline-hidden",
                ),
                rx.icon(
                    "chevron-down",
                    class_name="h-3.5 w-3.5 text-gray-400 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none",
                ),
                class_name="relative",
            ),
            rx.el.button(
                rx.icon(
                    "star",
                    class_name=rx.cond(
                        PipelineState.only_high_match,
                        "h-3.5 w-3.5 text-blue-600 fill-blue-600",
                        "h-3.5 w-3.5 text-gray-500",
                    ),
                ),
                "High match only",
                on_click=PipelineState.toggle_high_match,
                class_name=rx.cond(
                    PipelineState.only_high_match,
                    "inline-flex items-center gap-1.5 h-9 px-3 rounded-md border border-blue-200 bg-blue-50 text-blue-700 text-sm font-medium",
                    "inline-flex items-center gap-1.5 h-9 px-3 rounded-md border border-gray-200 bg-white text-gray-700 text-sm font-medium hover:bg-gray-50",
                ),
                type="button",
            ),
            rx.el.button(
                rx.icon("x", class_name="h-3.5 w-3.5"),
                "Clear",
                on_click=PipelineState.clear_filters,
                class_name="inline-flex items-center gap-1.5 h-9 px-3 rounded-md text-sm font-medium text-gray-500 hover:bg-gray-100",
                type="button",
            ),
            class_name="flex items-center gap-2 flex-wrap",
        ),
        rx.el.div(
            _status_filter_btn("All", "all"),
            _status_filter_btn("Draft", "draft"),
            _status_filter_btn("Needs review", "needs_review"),
            _status_filter_btn("Approved", "approved"),
            _status_filter_btn("Submitted", "submitted"),
            _status_filter_btn("Interview", "interview"),
            _status_filter_btn("Offer", "offer"),
            _status_filter_btn("Rejected", "rejected"),
            class_name="flex items-center gap-1 flex-wrap p-1 rounded-md bg-gray-100 w-fit",
        ),
        class_name="flex flex-col gap-3",
    )


def _match_cell(match: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.span(
            f"{match}%", class_name="text-xs font-semibold tabular-nums"
        ),
        class_name=rx.cond(
            match >= 90,
            "inline-flex items-center px-1.5 py-0.5 rounded bg-emerald-50 text-emerald-700",
            rx.cond(
                match >= 80,
                "inline-flex items-center px-1.5 py-0.5 rounded bg-blue-50 text-blue-700",
                "inline-flex items-center px-1.5 py-0.5 rounded bg-gray-100 text-gray-600",
            ),
        ),
    )


def _row(app: Application) -> rx.Component:
    is_selected = PipelineState.selected_id == app["id"]
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        app["company"][0],
                        class_name="text-xs font-semibold text-gray-700",
                    ),
                    class_name="h-7 w-7 rounded-md bg-gray-100 border border-gray-200 flex items-center justify-center shrink-0",
                ),
                rx.el.div(
                    rx.el.p(
                        app["title"],
                        class_name="text-sm font-semibold text-gray-900 leading-tight",
                    ),
                    rx.el.div(
                        rx.el.span(
                            app["company"],
                            class_name="text-[11px] font-medium text-gray-700",
                        ),
                        rx.el.span("·", class_name="text-[11px] text-gray-300"),
                        rx.el.span(
                            app["location"],
                            class_name="text-[11px] text-gray-500",
                        ),
                        rx.cond(
                            app["remote"],
                            rx.el.span(
                                "Remote",
                                class_name="text-[10px] font-medium text-emerald-700 bg-emerald-50 border border-emerald-100 rounded px-1 py-0.5 ml-0.5",
                            ),
                            rx.fragment(),
                        ),
                        class_name="flex items-center gap-1 mt-0.5 flex-wrap",
                    ),
                    class_name="flex-1 min-w-0",
                ),
                class_name="flex items-start gap-2.5",
            ),
            class_name="px-3 py-3 align-top",
        ),
        rx.el.td(status_badge(app["status"]), class_name="px-3 py-3 align-top"),
        rx.el.td(_match_cell(app["match"]), class_name="px-3 py-3 align-top"),
        rx.el.td(
            rx.el.span(app["source"], class_name="text-xs text-gray-600"),
            class_name="px-3 py-3 align-top",
        ),
        rx.el.td(
            rx.el.span(app["updated"], class_name="text-xs text-gray-500"),
            class_name="px-3 py-3 align-top",
        ),
        rx.el.td(
            rx.el.div(
                rx.cond(
                    app["resume_approved"],
                    rx.icon("check", class_name="h-3.5 w-3.5 text-emerald-600"),
                    rx.icon(
                        "circle-dashed", class_name="h-3.5 w-3.5 text-gray-300"
                    ),
                ),
                rx.cond(
                    app["cover_approved"],
                    rx.icon("check", class_name="h-3.5 w-3.5 text-emerald-600"),
                    rx.icon(
                        "circle-dashed", class_name="h-3.5 w-3.5 text-gray-300"
                    ),
                ),
                class_name="flex items-center gap-1",
            ),
            class_name="px-3 py-3 align-top",
        ),
        on_click=lambda: PipelineState.select_application(app["id"]),
        class_name=rx.cond(
            is_selected,
            "cursor-pointer bg-blue-50/60 border-l-2 border-l-blue-600",
            "cursor-pointer hover:bg-gray-50 border-l-2 border-l-transparent",
        ),
    )


def _table() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Applications",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    rx.el.span(PipelineState.filtered_applications.length()),
                    rx.el.span(" of ", class_name="text-gray-400"),
                    rx.el.span(PipelineState.applications.length()),
                    rx.el.span(" showing", class_name="text-gray-400"),
                    class_name="text-xs text-gray-600 mt-0.5",
                ),
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th(
                            "Role",
                            class_name="px-3 py-2 text-left text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                        ),
                        rx.el.th(
                            "Status",
                            class_name="px-3 py-2 text-left text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                        ),
                        rx.el.th(
                            "Match",
                            class_name="px-3 py-2 text-left text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                        ),
                        rx.el.th(
                            "Source",
                            class_name="px-3 py-2 text-left text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                        ),
                        rx.el.th(
                            "Updated",
                            class_name="px-3 py-2 text-left text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                        ),
                        rx.el.th(
                            "Materials",
                            class_name="px-3 py-2 text-left text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                        ),
                        class_name="bg-gray-50 border-b border-gray-200",
                    ),
                ),
                rx.el.tbody(
                    rx.foreach(PipelineState.filtered_applications, _row),
                    class_name="divide-y divide-gray-100",
                ),
                class_name="table-auto w-full",
            ),
            class_name="overflow-x-auto",
        ),
        rx.cond(
            PipelineState.filtered_applications.length() == 0,
            rx.el.div(
                rx.icon("inbox", class_name="h-5 w-5 text-gray-400 mb-2"),
                rx.el.p(
                    "No applications match your filters.",
                    class_name="text-sm font-medium text-gray-700",
                ),
                rx.el.p(
                    "Try clearing filters or a different query.",
                    class_name="text-xs text-gray-500 mt-1",
                ),
                class_name="px-4 py-10 flex flex-col items-center justify-center text-center",
            ),
            rx.fragment(),
        ),
        class_name="bg-white border border-gray-200 rounded-lg overflow-hidden",
    )


def _status_option(status: str) -> rx.Component:
    return rx.el.button(
        status_badge(status),
        on_click=lambda: PipelineState.set_status(
            PipelineState.selected_id, status
        ),
        class_name=rx.cond(
            PipelineState.selected_application["status"] == status,
            "flex items-center h-7 px-1.5 rounded-md bg-gray-100 ring-1 ring-inset ring-gray-200",
            "flex items-center h-7 px-1.5 rounded-md hover:bg-gray-100",
        ),
        type="button",
    )


def _detail_panel() -> rx.Component:
    app = PipelineState.selected_application
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        app["company"][0],
                        class_name="text-sm font-semibold text-gray-700",
                    ),
                    class_name="h-9 w-9 rounded-md bg-gray-100 border border-gray-200 flex items-center justify-center shrink-0",
                ),
                rx.el.div(
                    rx.el.p(
                        app["title"],
                        class_name="text-sm font-semibold text-gray-900 leading-tight",
                    ),
                    rx.el.p(
                        f"{app['company']} · {app['location']} · {app['salary']}",
                        class_name="text-xs text-gray-500 mt-0.5",
                    ),
                    class_name="flex-1 min-w-0",
                ),
                class_name="flex items-start gap-2.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.p(
                "Status",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.div(
                rx.foreach(PipelineState.statuses, _status_option),
                class_name="flex flex-wrap gap-1 mt-2",
            ),
            class_name="px-4 py-3 border-b border-gray-100",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Materials",
                    class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                ),
                rx.el.p(
                    "Assistant drafts. You approve each item before submitting.",
                    class_name="text-[11px] text-gray-500 mt-0.5",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "file-text", class_name="h-3.5 w-3.5 text-gray-500"
                        ),
                        rx.el.span(
                            "Tailored resume",
                            class_name="text-sm text-gray-800 font-medium",
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    rx.cond(
                        app["resume_approved"],
                        rx.el.span(
                            rx.icon("check", class_name="h-3 w-3"),
                            "Approved",
                            class_name="inline-flex items-center gap-1 text-[11px] font-medium px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-100",
                        ),
                        rx.el.button(
                            "Approve",
                            on_click=lambda: PipelineState.approve_resume(
                                PipelineState.selected_id
                            ),
                            class_name="h-7 px-2.5 rounded-md border border-gray-200 bg-white text-xs font-medium text-gray-700 hover:bg-gray-50",
                            type="button",
                        ),
                    ),
                    class_name="flex items-center justify-between py-2",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon("mail", class_name="h-3.5 w-3.5 text-gray-500"),
                        rx.el.span(
                            "Cover letter",
                            class_name="text-sm text-gray-800 font-medium",
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    rx.cond(
                        app["cover_approved"],
                        rx.el.span(
                            rx.icon("check", class_name="h-3 w-3"),
                            "Approved",
                            class_name="inline-flex items-center gap-1 text-[11px] font-medium px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-100",
                        ),
                        rx.el.button(
                            "Approve",
                            on_click=lambda: PipelineState.approve_cover(
                                PipelineState.selected_id
                            ),
                            class_name="h-7 px-2.5 rounded-md border border-gray-200 bg-white text-xs font-medium text-gray-700 hover:bg-gray-50",
                            type="button",
                        ),
                    ),
                    class_name="flex items-center justify-between py-2 border-t border-gray-100",
                ),
                class_name="mt-2",
            ),
            class_name="px-4 py-3 border-b border-gray-100",
        ),
        rx.el.div(
            rx.el.p(
                "Assistant notes",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.p(
                app["notes"],
                class_name="text-xs text-gray-600 mt-1.5 leading-relaxed",
            ),
            class_name="px-4 py-3 border-b border-gray-100",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "shield-check",
                    class_name="h-3.5 w-3.5 text-blue-600 shrink-0 mt-0.5",
                ),
                rx.el.p(
                    "Applications are only marked submitted after you approve resume and cover letter. Daily submission cap prevents burst-applying.",
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-2.5 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 pt-3",
        ),
        rx.el.div(
            rx.el.a(
                rx.icon("file-pen-line", class_name="h-3.5 w-3.5"),
                "Edit in tailor",
                href="/tailor",
                class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
            ),
            rx.el.div(class_name="flex-1"),
            rx.cond(
                (PipelineState.selected_application["resume_approved"])
                & (PipelineState.selected_application["cover_approved"]),
                rx.el.button(
                    rx.icon("send", class_name="h-3.5 w-3.5"),
                    "Mark submitted",
                    on_click=lambda: PipelineState.mark_submitted(
                        PipelineState.selected_id
                    ),
                    disabled=PipelineState.blocked_by_safety,
                    class_name=rx.cond(
                        PipelineState.blocked_by_safety,
                        "inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-gray-200 text-gray-500 text-sm font-medium cursor-not-allowed",
                        "inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-gray-900 text-white text-sm font-medium hover:bg-gray-800",
                    ),
                    type="button",
                ),
                rx.el.button(
                    rx.icon("check", class_name="h-3.5 w-3.5"),
                    "Approve application",
                    on_click=lambda: PipelineState.approve_application(
                        PipelineState.selected_id
                    ),
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700",
                    type="button",
                ),
            ),
            class_name="flex items-center gap-2 px-4 py-3 border-t border-gray-200 bg-gray-50/50",
        ),
        class_name="bg-white border border-gray-200 rounded-lg flex flex-col",
    )


def _approval_queue() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Approval queue",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    f"{PipelineState.count_awaiting} drafts waiting for you",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.span(
                rx.cond(
                    PipelineState.blocked_by_safety,
                    "Paused by safety",
                    f"{PipelineState.cap_remaining} submits left today",
                ),
                class_name=rx.cond(
                    PipelineState.blocked_by_safety,
                    "text-[11px] font-semibold px-2 py-0.5 rounded-full bg-rose-50 text-rose-700 border border-rose-100",
                    "text-[11px] font-semibold px-2 py-0.5 rounded-full bg-gray-100 text-gray-700",
                ),
            ),
            class_name="flex items-center justify-between px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(
                PipelineState.filtered_applications,
                lambda a: rx.cond(
                    a["status"] == "needs_review",
                    rx.el.div(
                        rx.el.div(
                            rx.el.p(
                                a["title"],
                                class_name="text-sm font-semibold text-gray-900 leading-tight",
                            ),
                            rx.el.p(
                                f"{a['company']} · {a['match']}% match",
                                class_name="text-[11px] text-gray-500 mt-0.5",
                            ),
                            class_name="flex-1 min-w-0",
                        ),
                        rx.el.button(
                            "Open",
                            on_click=lambda: PipelineState.select_application(
                                a["id"]
                            ),
                            class_name="h-7 px-2.5 rounded-md border border-gray-200 bg-white text-xs font-medium text-gray-700 hover:bg-gray-50",
                            type="button",
                        ),
                        class_name="flex items-center justify-between gap-3 px-4 py-2.5 border-b border-gray-100 last:border-b-0 hover:bg-gray-50",
                    ),
                    rx.fragment(),
                ),
            ),
        ),
        class_name="bg-white border border-gray-200 rounded-lg overflow-hidden",
    )


def pipeline_page() -> rx.Component:
    return shell(
        "Application pipeline",
        "Review drafts, approve, and track every application. Nothing is submitted until you say so.",
        "pipeline",
        safety_bar(),
        _stat_row(),
        _filters(),
        rx.el.div(
            rx.el.div(
                _table(),
                _approval_queue(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            rx.el.div(
                _detail_panel(),
                class_name="min-w-0",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-[minmax(0,1fr)_380px] gap-4",
        ),
    )
