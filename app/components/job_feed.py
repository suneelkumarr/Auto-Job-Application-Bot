import reflex as rx
from app.states.dashboard_state import DashboardState, JobItem


def _match_pill(match: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            class_name="h-1.5 w-1.5 rounded-full bg-current",
        ),
        rx.el.span(f"{match}% match", class_name="text-[11px] font-semibold"),
        class_name=rx.cond(
            match >= 90,
            "flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700",
            rx.cond(
                match >= 80,
                "flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-blue-50 text-blue-700",
                "flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-gray-100 text-gray-600",
            ),
        ),
    )


def _status_badge(status: rx.Var) -> rx.Component:
    lower = status.lower()
    return rx.el.span(
        status,
        class_name=rx.cond(
            lower.contains("draft ready"),
            "text-[11px] font-medium px-2 py-0.5 rounded-full bg-blue-50 text-blue-700 border border-blue-100",
            rx.cond(
                lower.contains("awaiting"),
                "text-[11px] font-medium px-2 py-0.5 rounded-full bg-amber-50 text-amber-700 border border-amber-100",
                rx.cond(
                    lower.contains("skipped"),
                    "text-[11px] font-medium px-2 py-0.5 rounded-full bg-gray-50 text-gray-600 border border-gray-200",
                    "text-[11px] font-medium px-2 py-0.5 rounded-full bg-violet-50 text-violet-700 border border-violet-100",
                ),
            ),
        ),
    )


def _tag(tag: rx.Var) -> rx.Component:
    return rx.el.span(
        tag,
        class_name="text-[11px] font-medium text-gray-600 bg-gray-100 rounded px-1.5 py-0.5",
    )


def _job_row(job: JobItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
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
                            class_name="text-sm font-semibold text-gray-900",
                        ),
                        _match_pill(job["match"]),
                        class_name="flex items-center gap-2 flex-wrap",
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
                                class_name="text-[10px] font-medium text-emerald-700 bg-emerald-50 border border-emerald-100 rounded px-1.5 py-0.5",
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
                        rx.foreach(job["tags"], _tag),
                        class_name="flex items-center gap-1 mt-1.5",
                    ),
                    class_name="flex-1 min-w-0",
                ),
                class_name="flex items-start gap-3 flex-1 min-w-0",
            ),
            rx.el.div(
                _status_badge(job["status"]),
                rx.el.div(
                    rx.icon("clock", class_name="h-3 w-3"),
                    rx.el.span(job["posted"]),
                    class_name="flex items-center gap-1 text-[11px] text-gray-500 mt-1.5",
                ),
                rx.el.div(
                    rx.icon("globe", class_name="h-3 w-3"),
                    rx.el.span(job["source"]),
                    class_name="flex items-center gap-1 text-[11px] text-gray-500 mt-0.5",
                ),
                class_name="flex flex-col items-end shrink-0",
            ),
            class_name="flex items-start justify-between gap-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("eye", class_name="h-3.5 w-3.5"),
                "Review draft",
                class_name="flex items-center gap-1.5 h-7 px-2.5 rounded-md border border-gray-200 bg-white text-xs font-medium text-gray-700 hover:bg-gray-50",
            ),
            rx.el.button(
                rx.icon("file-pen-line", class_name="h-3.5 w-3.5"),
                "Edit resume",
                class_name="flex items-center gap-1.5 h-7 px-2.5 rounded-md border border-gray-200 bg-white text-xs font-medium text-gray-700 hover:bg-gray-50",
            ),
            rx.el.button(
                rx.icon("bookmark", class_name="h-3.5 w-3.5"),
                "Save",
                class_name="flex items-center gap-1.5 h-7 px-2.5 rounded-md border border-gray-200 bg-white text-xs font-medium text-gray-700 hover:bg-gray-50",
            ),
            rx.el.div(class_name="flex-1"),
            rx.el.button(
                rx.icon("x", class_name="h-3.5 w-3.5"),
                "Dismiss",
                class_name="flex items-center gap-1.5 h-7 px-2.5 rounded-md text-xs font-medium text-gray-500 hover:bg-gray-100",
            ),
            rx.el.button(
                rx.icon("check", class_name="h-3.5 w-3.5"),
                "Approve for application",
                class_name="flex items-center gap-1.5 h-7 px-2.5 rounded-md bg-blue-600 text-white text-xs font-medium hover:bg-blue-700",
            ),
            class_name="flex items-center gap-1.5 mt-3 pl-12 flex-wrap",
        ),
        class_name="px-4 py-3.5 border-b border-gray-100 last:border-b-0 hover:bg-gray-50/60 transition-colors",
    )


def job_feed() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Latest job discovery",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Assistant found these roles — nothing is applied to until you approve.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.div(
                rx.el.button(
                    "All",
                    class_name="h-7 px-2.5 rounded-md bg-gray-900 text-white text-xs font-medium",
                ),
                rx.el.button(
                    "High match",
                    class_name="h-7 px-2.5 rounded-md text-xs font-medium text-gray-600 hover:bg-gray-100",
                ),
                rx.el.button(
                    "Awaiting review",
                    class_name="h-7 px-2.5 rounded-md text-xs font-medium text-gray-600 hover:bg-gray-100",
                ),
                rx.el.button(
                    "Remote",
                    class_name="h-7 px-2.5 rounded-md text-xs font-medium text-gray-600 hover:bg-gray-100",
                ),
                rx.el.a(
                    "View all",
                    rx.icon("arrow-up-right", class_name="h-3.5 w-3.5"),
                    href="/discover",
                    class_name="flex items-center gap-1 h-7 px-2.5 rounded-md text-xs font-medium text-blue-600 hover:bg-blue-50 ml-1",
                ),
                class_name="flex items-center gap-1",
            ),
            class_name="flex items-start justify-between gap-4 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(DashboardState.jobs, _job_row),
        ),
        class_name="bg-white border border-gray-200 rounded-lg overflow-hidden",
    )
