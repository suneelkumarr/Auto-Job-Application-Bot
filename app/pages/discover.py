import reflex as rx
from app.components.layout import shell
from app.states.discover_state import DiscoverState, DiscoverJob


def _safety_banner() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-4 w-4 text-white"),
                class_name="h-9 w-9 rounded-md bg-blue-600 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    "Discovery, not auto-apply",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Assistant surfaces matching roles and prepares them for review. Nothing is applied to, saved externally, or messaged without your explicit approval.",
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-center gap-3 flex-1 min-w-0",
        ),
        rx.el.div(
            rx.el.span(
                rx.el.span(
                    class_name="h-1.5 w-1.5 rounded-full bg-emerald-500"
                ),
                "Live discovery",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium text-emerald-700 bg-emerald-50 border border-emerald-100 px-2 py-1 rounded-md",
            ),
            class_name="shrink-0",
        ),
        class_name="flex items-center justify-between gap-4 bg-white border border-gray-200 rounded-lg p-4",
    )


def _stat(icon: str, label: str, value: rx.Var | int) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="h-4 w-4 text-blue-600"),
            class_name="h-8 w-8 rounded-md bg-blue-50 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(label, class_name="text-[11px] font-medium text-gray-500"),
            rx.el.p(
                value,
                class_name="text-lg font-semibold text-gray-900 tabular-nums leading-none mt-0.5",
            ),
        ),
        class_name="flex items-center gap-2.5 bg-white border border-gray-200 rounded-lg p-3",
    )


def _stat_row() -> rx.Component:
    return rx.el.div(
        _stat("compass", "Discovered", DiscoverState.total_count),
        _stat("target", "High match (≥85%)", DiscoverState.high_match_count),
        _stat("globe", "Remote-friendly", DiscoverState.remote_count),
        _stat("bookmark", "Saved", DiscoverState.saved_count),
        class_name="grid grid-cols-2 lg:grid-cols-4 gap-3",
    )


def _source_chip(source: rx.Var) -> rx.Component:
    is_active = DiscoverState.source_filter == source
    return rx.el.button(
        rx.icon("globe", class_name="h-3 w-3"),
        source,
        on_click=lambda: DiscoverState.set_source(source),
        class_name=rx.cond(
            is_active,
            "inline-flex items-center gap-1 h-7 px-2.5 rounded-full bg-blue-600 text-white text-[11px] font-medium",
            "inline-flex items-center gap-1 h-7 px-2.5 rounded-full bg-white border border-gray-200 text-gray-700 text-[11px] font-medium hover:bg-gray-50",
        ),
        type="button",
    )


def _seniority_btn(label: str, value: str) -> rx.Component:
    active = DiscoverState.seniority_filter == value
    return rx.el.button(
        label,
        on_click=lambda: DiscoverState.set_seniority(value),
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
                    placeholder="Search title, company, stack, team…",
                    default_value=DiscoverState.search_query,
                    on_change=DiscoverState.set_search.debounce(500),
                    class_name="bg-transparent border-0 outline-hidden text-sm placeholder:text-gray-400 flex-1 min-w-0",
                ),
                rx.el.span(
                    "⌘K",
                    class_name="text-[10px] text-gray-400 border border-gray-200 rounded px-1 py-0.5",
                ),
                class_name="flex items-center gap-2 h-9 px-3 rounded-md border border-gray-200 bg-white flex-1 min-w-[240px]",
            ),
            rx.el.button(
                rx.icon(
                    "globe",
                    class_name=rx.cond(
                        DiscoverState.only_remote,
                        "h-3.5 w-3.5 text-blue-600",
                        "h-3.5 w-3.5 text-gray-500",
                    ),
                ),
                "Remote only",
                on_click=DiscoverState.toggle_remote,
                class_name=rx.cond(
                    DiscoverState.only_remote,
                    "inline-flex items-center gap-1.5 h-9 px-3 rounded-md border border-blue-200 bg-blue-50 text-blue-700 text-sm font-medium",
                    "inline-flex items-center gap-1.5 h-9 px-3 rounded-md border border-gray-200 bg-white text-gray-700 text-sm font-medium hover:bg-gray-50",
                ),
                type="button",
            ),
            rx.el.button(
                rx.icon(
                    "star",
                    class_name=rx.cond(
                        DiscoverState.only_high_match,
                        "h-3.5 w-3.5 text-blue-600 fill-blue-600",
                        "h-3.5 w-3.5 text-gray-500",
                    ),
                ),
                "High match",
                on_click=DiscoverState.toggle_high_match,
                class_name=rx.cond(
                    DiscoverState.only_high_match,
                    "inline-flex items-center gap-1.5 h-9 px-3 rounded-md border border-blue-200 bg-blue-50 text-blue-700 text-sm font-medium",
                    "inline-flex items-center gap-1.5 h-9 px-3 rounded-md border border-gray-200 bg-white text-gray-700 text-sm font-medium hover:bg-gray-50",
                ),
                type="button",
            ),
            rx.el.button(
                rx.icon(
                    "eye-off",
                    class_name=rx.cond(
                        DiscoverState.hide_dismissed,
                        "h-3.5 w-3.5 text-blue-600",
                        "h-3.5 w-3.5 text-gray-500",
                    ),
                ),
                "Hide dismissed",
                on_click=DiscoverState.toggle_hide_dismissed,
                class_name=rx.cond(
                    DiscoverState.hide_dismissed,
                    "inline-flex items-center gap-1.5 h-9 px-3 rounded-md border border-blue-200 bg-blue-50 text-blue-700 text-sm font-medium",
                    "inline-flex items-center gap-1.5 h-9 px-3 rounded-md border border-gray-200 bg-white text-gray-700 text-sm font-medium hover:bg-gray-50",
                ),
                type="button",
            ),
            rx.el.button(
                rx.icon("x", class_name="h-3.5 w-3.5"),
                "Clear",
                on_click=DiscoverState.clear_filters,
                class_name="inline-flex items-center gap-1.5 h-9 px-3 rounded-md text-sm font-medium text-gray-500 hover:bg-gray-100",
                type="button",
            ),
            class_name="flex items-center gap-2 flex-wrap",
        ),
        rx.el.div(
            rx.el.p(
                "Sources",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-400 mr-1",
            ),
            rx.el.button(
                "All",
                on_click=lambda: DiscoverState.set_source("all"),
                class_name=rx.cond(
                    DiscoverState.source_filter == "all",
                    "inline-flex items-center h-7 px-2.5 rounded-full bg-blue-600 text-white text-[11px] font-medium",
                    "inline-flex items-center h-7 px-2.5 rounded-full bg-white border border-gray-200 text-gray-700 text-[11px] font-medium hover:bg-gray-50",
                ),
                type="button",
            ),
            rx.foreach(DiscoverState.sources, _source_chip),
            class_name="flex items-center gap-1.5 flex-wrap",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Seniority",
                    class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-400 mr-1",
                ),
                _seniority_btn("All", "all"),
                _seniority_btn("Mid", "Mid"),
                _seniority_btn("Senior", "Senior"),
                _seniority_btn("Staff", "Staff"),
                class_name="flex items-center gap-1 flex-wrap p-1 rounded-md bg-gray-100 w-fit",
            ),
            rx.el.div(
                rx.el.label(
                    "Min match",
                    class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-400",
                ),
                rx.el.input(
                    type="range",
                    min="0",
                    max="100",
                    step="5",
                    default_value=DiscoverState.min_match.to_string(),
                    on_change=DiscoverState.set_min_match.throttle(200),
                    class_name="h-1.5 w-40 accent-blue-600 cursor-pointer",
                ),
                rx.el.span(
                    f"{DiscoverState.min_match}%",
                    class_name="text-xs font-semibold text-gray-700 tabular-nums w-10 text-right",
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.div(
                rx.el.label(
                    "Sort",
                    class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-400",
                ),
                rx.el.div(
                    rx.el.select(
                        rx.el.option("Best match", value="match"),
                        rx.el.option("Most recent", value="posted"),
                        value=DiscoverState.sort_by,
                        on_change=DiscoverState.set_sort,
                        class_name="h-8 pl-2.5 pr-7 rounded-md border border-gray-200 bg-white text-xs text-gray-700 appearance-none cursor-pointer focus:border-blue-500 outline-hidden",
                    ),
                    rx.icon(
                        "chevron-down",
                        class_name="h-3 w-3 text-gray-400 absolute right-2 top-1/2 -translate-y-1/2 pointer-events-none",
                    ),
                    class_name="relative",
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-center gap-4 flex-wrap",
        ),
        class_name="bg-white border border-gray-200 rounded-lg p-4 flex flex-col gap-3",
    )


def _match_pill(match: rx.Var) -> rx.Component:
    return rx.el.span(
        rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-current"),
        f"{match}% match",
        class_name=rx.cond(
            match >= 90,
            "inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 text-[11px] font-semibold",
            rx.cond(
                match >= 80,
                "inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-blue-50 text-blue-700 text-[11px] font-semibold",
                "inline-flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-gray-100 text-gray-600 text-[11px] font-semibold",
            ),
        ),
    )


def _tag_chip(tag: rx.Var) -> rx.Component:
    return rx.el.span(
        tag,
        class_name="text-[11px] font-medium text-gray-600 bg-gray-100 rounded px-1.5 py-0.5",
    )


def _job_card(job: DiscoverJob) -> rx.Component:
    is_selected = DiscoverState.selected_id == job["id"]
    is_saved = DiscoverState.saved_ids.contains(job["id"])
    is_dismissed = DiscoverState.dismissed_ids.contains(job["id"])
    return rx.el.button(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    job["company"][0],
                    class_name="text-sm font-semibold text-gray-700",
                ),
                class_name="h-9 w-9 rounded-md bg-gray-100 border border-gray-200 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        job["title"],
                        class_name="text-sm font-semibold text-gray-900 text-left leading-tight",
                    ),
                    _match_pill(job["match"]),
                    class_name="flex items-start justify-between gap-2 flex-wrap",
                ),
                rx.el.div(
                    rx.el.span(
                        job["company"],
                        class_name="text-xs font-medium text-gray-700",
                    ),
                    rx.el.span("·", class_name="text-xs text-gray-300"),
                    rx.el.span(
                        job["location"], class_name="text-xs text-gray-500"
                    ),
                    rx.cond(
                        job["remote"],
                        rx.el.span(
                            "Remote",
                            class_name="text-[10px] font-medium text-emerald-700 bg-emerald-50 border border-emerald-100 rounded px-1 py-0.5",
                        ),
                        rx.fragment(),
                    ),
                    rx.el.span("·", class_name="text-xs text-gray-300"),
                    rx.el.span(
                        job["salary"], class_name="text-xs text-gray-500"
                    ),
                    class_name="flex items-center gap-1.5 flex-wrap mt-0.5",
                ),
                rx.el.div(
                    rx.foreach(job["tags"], _tag_chip),
                    class_name="flex items-center gap-1 mt-1.5 flex-wrap",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-start gap-3 w-full",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("clock", class_name="h-3 w-3 text-gray-400"),
                rx.el.span(
                    job["posted"], class_name="text-[11px] text-gray-500"
                ),
                rx.el.span("·", class_name="text-[11px] text-gray-300"),
                rx.icon("globe", class_name="h-3 w-3 text-gray-400"),
                rx.el.span(
                    job["source"], class_name="text-[11px] text-gray-500"
                ),
                class_name="flex items-center gap-1",
            ),
            rx.el.div(
                rx.cond(
                    is_saved,
                    rx.el.span(
                        rx.icon("bookmark-check", class_name="h-3 w-3"),
                        "Saved",
                        class_name="inline-flex items-center gap-1 text-[10px] font-medium px-1.5 py-0.5 rounded bg-blue-50 text-blue-700 border border-blue-100",
                    ),
                    rx.fragment(),
                ),
                rx.cond(
                    is_dismissed,
                    rx.el.span(
                        rx.icon("eye-off", class_name="h-3 w-3"),
                        "Dismissed",
                        class_name="inline-flex items-center gap-1 text-[10px] font-medium px-1.5 py-0.5 rounded bg-gray-100 text-gray-600 border border-gray-200",
                    ),
                    rx.fragment(),
                ),
                class_name="flex items-center gap-1",
            ),
            class_name="flex items-center justify-between mt-3 pt-3 border-t border-gray-100",
        ),
        on_click=lambda: DiscoverState.select_job(job["id"]),
        class_name=rx.cond(
            is_selected,
            "text-left p-3.5 rounded-lg border border-blue-300 bg-blue-50/40 ring-1 ring-blue-100 transition-all",
            rx.cond(
                is_dismissed,
                "text-left p-3.5 rounded-lg border border-gray-200 bg-white opacity-60 hover:opacity-100 hover:border-gray-300 transition-all",
                "text-left p-3.5 rounded-lg border border-gray-200 bg-white hover:border-gray-300 hover:bg-gray-50/60 transition-all",
            ),
        ),
        type="button",
    )


def _results_list() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Latest discovery",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    rx.el.span(DiscoverState.filtered_jobs.length()),
                    rx.el.span(" of ", class_name="text-gray-400"),
                    rx.el.span(DiscoverState.total_count),
                    rx.el.span(" roles surfaced", class_name="text-gray-400"),
                    class_name="text-xs text-gray-600 mt-0.5",
                ),
            ),
            rx.el.div(
                rx.el.span(
                    f"{DiscoverState.saved_count} saved",
                    class_name="text-[11px] font-medium text-gray-600 px-2 py-0.5 rounded bg-gray-100",
                ),
                rx.el.span(
                    f"{DiscoverState.dismissed_count} dismissed",
                    class_name="text-[11px] font-medium text-gray-500 px-2 py-0.5 rounded bg-gray-50 border border-gray-200",
                ),
                class_name="flex items-center gap-1.5",
            ),
            class_name="flex items-center justify-between px-4 py-3 border-b border-gray-200",
        ),
        rx.cond(
            DiscoverState.filtered_jobs.length() == 0,
            rx.el.div(
                rx.icon("compass", class_name="h-6 w-6 text-gray-400 mb-2"),
                rx.el.p(
                    "No roles match your filters.",
                    class_name="text-sm font-medium text-gray-800",
                ),
                rx.el.p(
                    "Loosen filters or clear the search — new roles arrive every few minutes.",
                    class_name="text-xs text-gray-500 mt-1 max-w-xs",
                ),
                rx.el.button(
                    "Clear filters",
                    on_click=DiscoverState.clear_filters,
                    class_name="mt-3 inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                    type="button",
                ),
                class_name="px-4 py-12 flex flex-col items-center text-center",
            ),
            rx.el.div(
                rx.foreach(DiscoverState.filtered_jobs, _job_card),
                class_name="flex flex-col gap-2 p-3",
            ),
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _highlight(item: rx.Var) -> rx.Component:
    return rx.el.li(
        rx.icon("check", class_name="h-3 w-3 text-emerald-600 mt-0.5 shrink-0"),
        rx.el.span(item, class_name="text-xs text-gray-700 leading-relaxed"),
        class_name="flex items-start gap-2",
    )


def _reason(item: rx.Var) -> rx.Component:
    return rx.el.li(
        rx.icon(
            "sparkles",
            class_name="h-3 w-3 text-blue-600 mt-0.5 shrink-0",
        ),
        rx.el.span(item, class_name="text-xs text-gray-700 leading-relaxed"),
        class_name="flex items-start gap-2",
    )


def _keyword_chip(kw: rx.Var) -> rx.Component:
    return rx.el.span(
        kw,
        class_name="text-[11px] font-medium text-gray-700 bg-white border border-gray-200 rounded px-1.5 py-0.5",
    )


def _detail_panel() -> rx.Component:
    job = DiscoverState.selected_job
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        job["company"][0],
                        class_name="text-base font-semibold text-gray-700",
                    ),
                    class_name="h-11 w-11 rounded-md bg-gray-100 border border-gray-200 flex items-center justify-center shrink-0",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.p(
                            job["title"],
                            class_name="text-base font-semibold text-gray-900 leading-tight",
                        ),
                        _match_pill(job["match"]),
                        class_name="flex items-start justify-between gap-2 flex-wrap",
                    ),
                    rx.el.div(
                        rx.el.span(
                            job["company"],
                            class_name="text-sm font-medium text-gray-800",
                        ),
                        rx.el.span("·", class_name="text-sm text-gray-300"),
                        rx.el.span(
                            job["location"],
                            class_name="text-sm text-gray-600",
                        ),
                        rx.cond(
                            job["remote"],
                            rx.el.span(
                                "Remote",
                                class_name="text-[10px] font-medium text-emerald-700 bg-emerald-50 border border-emerald-100 rounded px-1 py-0.5",
                            ),
                            rx.fragment(),
                        ),
                        class_name="flex items-center gap-1.5 flex-wrap mt-1",
                    ),
                    class_name="flex-1 min-w-0",
                ),
                class_name="flex items-start gap-3",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("banknote", class_name="h-3 w-3 text-gray-400"),
                    rx.el.span(
                        job["salary"], class_name="text-xs text-gray-600"
                    ),
                    class_name="flex items-center gap-1.5",
                ),
                rx.el.div(
                    rx.icon("users", class_name="h-3 w-3 text-gray-400"),
                    rx.el.span(
                        f"{job['company_size']} employees",
                        class_name="text-xs text-gray-600",
                    ),
                    class_name="flex items-center gap-1.5",
                ),
                rx.el.div(
                    rx.icon("layers", class_name="h-3 w-3 text-gray-400"),
                    rx.el.span(
                        f"{job['seniority']} · {job['team']}",
                        class_name="text-xs text-gray-600",
                    ),
                    class_name="flex items-center gap-1.5",
                ),
                rx.el.div(
                    rx.icon("clock", class_name="h-3 w-3 text-gray-400"),
                    rx.el.span(
                        f"Posted {job['posted']}",
                        class_name="text-xs text-gray-600",
                    ),
                    class_name="flex items-center gap-1.5",
                ),
                rx.el.div(
                    rx.icon("globe", class_name="h-3 w-3 text-gray-400"),
                    rx.el.span(
                        f"Via {job['source']}",
                        class_name="text-xs text-gray-600",
                    ),
                    class_name="flex items-center gap-1.5",
                ),
                class_name="grid grid-cols-2 gap-2 mt-4",
            ),
            class_name="px-4 py-4 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.p(
                "Description",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.p(
                job["description"],
                class_name="text-xs text-gray-700 mt-1.5 leading-relaxed",
            ),
            class_name="px-4 py-3 border-b border-gray-100",
        ),
        rx.el.div(
            rx.el.p(
                "Role highlights",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.ul(
                rx.foreach(job["highlights"], _highlight),
                class_name="flex flex-col gap-1.5 mt-2",
            ),
            class_name="px-4 py-3 border-b border-gray-100",
        ),
        rx.el.div(
            rx.el.p(
                "Why the assistant surfaced this",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.ul(
                rx.foreach(job["reasons"], _reason),
                class_name="flex flex-col gap-1.5 mt-2",
            ),
            class_name="px-4 py-3 border-b border-gray-100 bg-blue-50/30",
        ),
        rx.el.div(
            rx.el.p(
                "Keywords in this JD",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.div(
                rx.foreach(job["keywords"], _keyword_chip),
                class_name="flex flex-wrap gap-1.5 mt-2",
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
                    "Reviewing this role does not apply, notify the company, or send any outreach. It only queues a tailored draft for your approval.",
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-2.5 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 pt-3",
        ),
        rx.el.div(
            rx.cond(
                DiscoverState.selected_is_dismissed,
                rx.el.button(
                    rx.icon("rotate-ccw", class_name="h-3.5 w-3.5"),
                    "Un-dismiss",
                    on_click=lambda: DiscoverState.undismiss(
                        DiscoverState.selected_id
                    ),
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                    type="button",
                ),
                rx.el.button(
                    rx.icon("x", class_name="h-3.5 w-3.5"),
                    "Dismiss",
                    on_click=lambda: DiscoverState.dismiss(
                        DiscoverState.selected_id
                    ),
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md text-sm font-medium text-gray-500 hover:bg-gray-100",
                    type="button",
                ),
            ),
            rx.el.div(class_name="flex-1"),
            rx.cond(
                DiscoverState.selected_is_saved,
                rx.el.button(
                    rx.icon("bookmark-check", class_name="h-3.5 w-3.5"),
                    "Saved",
                    on_click=lambda: DiscoverState.toggle_save(
                        DiscoverState.selected_id
                    ),
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-blue-200 bg-blue-50 text-blue-700 text-sm font-medium hover:bg-blue-100",
                    type="button",
                ),
                rx.el.button(
                    rx.icon("bookmark", class_name="h-3.5 w-3.5"),
                    "Save",
                    on_click=lambda: DiscoverState.toggle_save(
                        DiscoverState.selected_id
                    ),
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                    type="button",
                ),
            ),
            rx.el.a(
                rx.icon("file-pen-line", class_name="h-3.5 w-3.5"),
                "Send to tailor",
                href="/tailor",
                on_click=lambda: DiscoverState.send_to_tailor(
                    DiscoverState.selected_id
                ),
                class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700",
            ),
            class_name="flex items-center gap-2 px-4 py-3 border-t border-gray-200 bg-gray-50/50 rounded-b-lg",
        ),
        class_name="bg-white border border-gray-200 rounded-lg flex flex-col sticky top-24",
    )


def discover_page() -> rx.Component:
    return shell(
        "Discover jobs",
        "Roles the assistant surfaced across your connected sources — reviewed and prepared, never auto-applied.",
        "discover",
        _safety_banner(),
        _stat_row(),
        _filters(),
        rx.el.div(
            _results_list(),
            _detail_panel(),
            class_name="grid grid-cols-1 xl:grid-cols-[minmax(0,1fr)_420px] gap-4 items-start",
        ),
    )
