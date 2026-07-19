import reflex as rx
from app.states.dashboard_state import DashboardState


def topbar(title: str, subtitle: str = "") -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.a(
                        "Workspace",
                        href="/",
                        class_name="text-gray-500 hover:text-gray-700",
                    ),
                    rx.icon(
                        "chevron-right", class_name="h-3.5 w-3.5 text-gray-400"
                    ),
                    rx.el.span(title, class_name="text-gray-900 font-medium"),
                    class_name="flex items-center gap-1.5 text-xs text-gray-500",
                ),
                rx.el.h1(
                    title,
                    class_name="text-xl font-semibold text-gray-900 tracking-tight mt-1",
                ),
                rx.cond(
                    subtitle != "",
                    rx.el.p(
                        subtitle, class_name="text-sm text-gray-500 mt-0.5"
                    ),
                    rx.fragment(),
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("search", class_name="h-3.5 w-3.5 text-gray-400"),
                    rx.el.input(
                        placeholder="Search jobs, companies…",
                        class_name="bg-transparent border-0 outline-hidden text-sm placeholder:text-gray-400 w-56",
                    ),
                    rx.el.span(
                        "⌘K",
                        class_name="text-[10px] text-gray-400 border border-gray-200 rounded px-1 py-0.5",
                    ),
                    class_name="flex items-center gap-2 h-9 px-2.5 rounded-md border border-gray-200 bg-white",
                ),
                rx.el.button(
                    rx.icon("bell", class_name="h-4 w-4 text-gray-600"),
                    rx.el.span(
                        class_name="absolute top-1.5 right-1.5 h-1.5 w-1.5 rounded-full bg-blue-500"
                    ),
                    class_name="relative h-9 w-9 rounded-md border border-gray-200 bg-white hover:bg-gray-50 flex items-center justify-center",
                ),
                rx.cond(
                    DashboardState.pause_discovery,
                    rx.el.button(
                        rx.icon("play", class_name="h-3.5 w-3.5"),
                        "Resume discovery",
                        on_click=DashboardState.toggle_pause,
                        class_name="flex items-center gap-1.5 h-9 px-3 rounded-md bg-gray-900 text-white text-sm font-medium hover:bg-gray-800",
                    ),
                    rx.el.button(
                        rx.icon("pause", class_name="h-3.5 w-3.5"),
                        "Pause discovery",
                        on_click=DashboardState.toggle_pause,
                        class_name="flex items-center gap-1.5 h-9 px-3 rounded-md border border-gray-200 bg-white text-gray-700 text-sm font-medium hover:bg-gray-50",
                    ),
                ),
                rx.el.a(
                    rx.icon("check-check", class_name="h-3.5 w-3.5"),
                    "Review queue",
                    href="/pipeline",
                    class_name="flex items-center gap-1.5 h-9 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700",
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-start justify-between gap-4 px-6 py-4",
        ),
        class_name="border-b border-gray-200 bg-white sticky top-0 z-10",
    )
