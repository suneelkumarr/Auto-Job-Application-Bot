import reflex as rx
from app.states.dashboard_state import DashboardState, ActivityItem


def _activity_row(item: ActivityItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(item["icon"], class_name="h-3.5 w-3.5"),
                class_name=rx.cond(
                    item["kind"] == "safety",
                    "h-7 w-7 rounded-full bg-amber-50 text-amber-700 flex items-center justify-center border border-amber-100",
                    rx.cond(
                        item["kind"] == "approved",
                        "h-7 w-7 rounded-full bg-emerald-50 text-emerald-700 flex items-center justify-center border border-emerald-100",
                        rx.cond(
                            item["kind"] == "draft",
                            "h-7 w-7 rounded-full bg-blue-50 text-blue-700 flex items-center justify-center border border-blue-100",
                            "h-7 w-7 rounded-full bg-gray-100 text-gray-600 flex items-center justify-center border border-gray-200",
                        ),
                    ),
                ),
            ),
            rx.el.div(class_name="w-px flex-1 bg-gray-200 mt-1"),
            class_name="flex flex-col items-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                item["title"],
                class_name="text-sm font-medium text-gray-900 leading-snug",
            ),
            rx.el.p(item["detail"], class_name="text-xs text-gray-500 mt-0.5"),
            rx.el.p(item["time"], class_name="text-[11px] text-gray-400 mt-1"),
            class_name="flex-1 pb-4",
        ),
        class_name="flex items-stretch gap-3",
    )


def activity_timeline() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Activity", class_name="text-sm font-semibold text-gray-900"
                ),
                rx.el.p(
                    "What your assistant did recently.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.a(
                "View all",
                href="/activity",
                class_name="text-xs font-medium text-blue-600 hover:text-blue-700",
            ),
            class_name="flex items-start justify-between px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(DashboardState.activity, _activity_row),
            class_name="px-4 pt-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )
