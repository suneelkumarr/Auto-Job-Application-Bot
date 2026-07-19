import reflex as rx
from app.states.dashboard_state import DashboardState


def review_banner() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("inbox", class_name="h-4 w-4 text-white"),
                class_name="h-9 w-9 rounded-md bg-blue-600 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        DashboardState.awaiting_review,
                        class_name="text-sm font-semibold text-gray-900",
                    ),
                    rx.el.span(
                        "applications waiting for your review",
                        class_name="text-sm text-gray-600",
                    ),
                    class_name="flex items-center gap-1.5",
                ),
                rx.el.p(
                    "Tailored resumes and cover letters are drafted. Review, edit, and approve before anything is sent.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-center gap-3 flex-1",
        ),
        rx.el.div(
            rx.el.a(
                "Later",
                href="/pipeline",
                class_name="h-8 px-3 rounded-md text-sm font-medium text-gray-600 hover:bg-gray-100 flex items-center",
            ),
            rx.el.a(
                rx.icon("arrow-right", class_name="h-3.5 w-3.5"),
                "Open review queue",
                href="/pipeline",
                class_name="flex items-center gap-1.5 flex-row-reverse h-8 px-3 rounded-md bg-gray-900 text-white text-sm font-medium hover:bg-gray-800",
            ),
            class_name="flex items-center gap-2",
        ),
        class_name="flex items-center justify-between gap-4 bg-white border border-gray-200 rounded-lg p-4",
    )
