import reflex as rx
from app.states.dashboard_state import DashboardState


def _stat(
    icon: str,
    label: str,
    value: rx.Var | str | int,
    delta: str,
    positive: bool = True,
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name="h-4 w-4 text-blue-600"),
                class_name="h-8 w-8 rounded-md bg-blue-50 flex items-center justify-center",
            ),
            rx.el.span(
                delta,
                class_name=(
                    rx.cond(
                        positive,
                        "text-[11px] font-medium px-1.5 py-0.5 rounded bg-green-50 text-green-700",
                        "text-[11px] font-medium px-1.5 py-0.5 rounded bg-gray-100 text-gray-600",
                    )
                ),
            ),
            class_name="flex items-center justify-between",
        ),
        rx.el.p(label, class_name="text-xs font-medium text-gray-500 mt-3"),
        rx.el.p(
            value,
            class_name="text-2xl font-semibold text-gray-900 tracking-tight mt-0.5",
        ),
        class_name="bg-white border border-gray-200 rounded-lg p-4",
    )


def stat_cards() -> rx.Component:
    return rx.el.div(
        _stat(
            "compass",
            "Jobs discovered today",
            DashboardState.jobs_today,
            "+4 vs yesterday",
            True,
        ),
        _stat(
            "target",
            "High-match roles (≥85%)",
            DashboardState.high_match_count,
            "+2 today",
            True,
        ),
        _stat(
            "file-pen-line",
            "Drafts ready for review",
            DashboardState.drafts_ready,
            "Needs you",
            False,
        ),
        _stat(
            "shield-check",
            "Applications submitted",
            0,
            "Awaiting approval",
            False,
        ),
        class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4",
    )
