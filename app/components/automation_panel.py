import reflex as rx
from app.states.dashboard_state import DashboardState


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


def _row(
    icon: str,
    title: str,
    detail: str,
    checked: rx.Var,
    on_click,
    locked: bool = False,
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="h-4 w-4 text-gray-500 mt-0.5"),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        title, class_name="text-sm font-medium text-gray-900"
                    ),
                    rx.cond(
                        locked,
                        rx.el.span(
                            rx.icon("lock", class_name="h-2.5 w-2.5"),
                            "Enforced",
                            class_name="flex items-center gap-1 text-[10px] font-semibold px-1.5 py-0.5 rounded bg-blue-50 text-blue-700",
                        ),
                        rx.fragment(),
                    ),
                    class_name="flex items-center gap-2",
                ),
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


def automation_panel() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("shield-check", class_name="h-4 w-4 text-blue-600"),
                    class_name="h-7 w-7 rounded-md bg-blue-50 flex items-center justify-center",
                ),
                rx.el.div(
                    rx.el.p(
                        "Automation & safety",
                        class_name="text-sm font-semibold text-gray-900",
                    ),
                    rx.el.p(
                        "You stay in control — the assistant drafts, you approve.",
                        class_name="text-xs text-gray-500 mt-0.5",
                    ),
                ),
                class_name="flex items-center gap-2.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _row(
                "user-check",
                "Require my approval before applying",
                "Every application is queued as a draft. Nothing is submitted without your explicit review.",
                DashboardState.require_approval,
                DashboardState.toggle_approval,
                locked=True,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "sparkles",
                "Auto-tailor resume and cover letter",
                "Assistant drafts tailored versions per role. You edit and approve before anything is sent.",
                DashboardState.tailor_drafts,
                DashboardState.toggle_tailor,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "message-square-heart",
                "Respect active recruiter conversations",
                "Skip roles where a recruiter has already reached out — don't spam or bypass humans.",
                DashboardState.respect_recruiters,
                DashboardState.toggle_recruiters,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            rx.el.div(
                rx.el.div(
                    rx.icon("gauge", class_name="h-4 w-4 text-gray-500 mt-0.5"),
                    rx.el.div(
                        rx.el.p(
                            "Daily application cap",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "Keep pacing healthy and quality high. Prevents burst applying.",
                            class_name="text-xs text-gray-500 mt-0.5",
                        ),
                        rx.el.div(
                            rx.el.input(
                                type="number",
                                default_value=DashboardState.daily_cap.to_string(),
                                on_change=DashboardState.set_cap.debounce(400),
                                min="1",
                                max="50",
                                class_name="w-16 h-7 px-2 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden",
                            ),
                            rx.el.span(
                                "approved applications per day",
                                class_name="text-xs text-gray-500",
                            ),
                            class_name="flex items-center gap-2 mt-2",
                        ),
                        class_name="flex-1",
                    ),
                    class_name="flex items-start gap-2.5 flex-1",
                ),
                _toggle(
                    DashboardState.daily_cap_enabled, DashboardState.toggle_cap
                ),
                class_name="flex items-start justify-between gap-3 py-3",
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "info",
                    class_name="h-3.5 w-3.5 text-blue-600 shrink-0 mt-0.5",
                ),
                rx.el.p(
                    "Applyr never bypasses recruiters, ATS anti-bot systems, or applies without your review. It's an assistant that helps you apply thoughtfully, not a bot that sprays applications.",
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-3 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 pb-4 pt-1",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )
