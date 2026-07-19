import reflex as rx
from app.states.dashboard_state import DashboardState, SourceItem


def _source_card(source: SourceItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(source["icon"], class_name="h-4 w-4 text-gray-700"),
                class_name="h-9 w-9 rounded-md bg-gray-50 border border-gray-200 flex items-center justify-center",
            ),
            rx.el.div(
                rx.el.p(
                    source["name"],
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.div(
                    rx.el.div(
                        class_name="h-1.5 w-1.5 rounded-full bg-emerald-500"
                    ),
                    rx.el.span(
                        source["status"], class_name="text-[11px] text-gray-500"
                    ),
                    class_name="flex items-center gap-1.5 mt-0.5",
                ),
            ),
            class_name="flex items-center gap-2.5",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p("Today", class_name="text-[11px] text-gray-500"),
                rx.el.p(
                    source["jobs_today"],
                    class_name="text-lg font-semibold text-gray-900 leading-tight",
                ),
            ),
            rx.el.div(
                rx.el.p("All-time", class_name="text-[11px] text-gray-500"),
                rx.el.p(
                    source["total"],
                    class_name="text-lg font-semibold text-gray-900 leading-tight",
                ),
            ),
            class_name="grid grid-cols-2 gap-3 mt-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon("refresh-cw", class_name="h-3 w-3 text-gray-400"),
                rx.el.span(
                    f"Synced {source['last_sync']}",
                    class_name="text-[11px] text-gray-500",
                ),
                class_name="flex items-center gap-1",
            ),
            rx.el.button(
                "Configure",
                class_name="text-[11px] font-medium text-blue-600 hover:text-blue-700",
            ),
            class_name="flex items-center justify-between mt-3 pt-3 border-t border-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg p-4 hover:border-gray-300 transition-colors",
    )


def source_cards() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Job sources",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Where the assistant is watching for roles.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.a(
                rx.icon("plus", class_name="h-3.5 w-3.5"),
                "Add source",
                href="/sources",
                class_name="flex items-center gap-1 h-7 px-2.5 rounded-md border border-gray-200 bg-white text-xs font-medium text-gray-700 hover:bg-gray-50",
            ),
            class_name="flex items-center justify-between mb-3",
        ),
        rx.el.div(
            rx.foreach(DashboardState.sources, _source_card),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3",
        ),
    )
