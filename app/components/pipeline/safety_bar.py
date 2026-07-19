import reflex as rx
from app.states.pipeline_state import PipelineState


def _meter(
    label: str, current: rx.Var, total: rx.Var, percent: rx.Var, tone: str
) -> rx.Component:
    fill_cls = {
        "blue": "h-full bg-blue-600 rounded-full transition-all",
        "amber": "h-full bg-amber-500 rounded-full transition-all",
    }[tone]
    return rx.el.div(
        rx.el.div(
            rx.el.p(label, class_name="text-[11px] font-medium text-gray-500"),
            rx.el.p(
                rx.el.span(
                    current, class_name="text-sm font-semibold text-gray-900"
                ),
                rx.el.span(f" / {total}", class_name="text-xs text-gray-500"),
                class_name="mt-0.5",
            ),
            class_name="flex items-center justify-between",
        ),
        rx.el.div(
            rx.el.div(
                class_name=fill_cls,
                style={
                    "width": rx.cond(
                        percent >= 100, "100%", percent.to_string() + "%"
                    )
                },
            ),
            class_name="mt-1.5 h-1.5 w-full rounded-full bg-gray-100 overflow-hidden",
        ),
        class_name="flex-1 min-w-[160px]",
    )


def safety_bar() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-4 w-4 text-white"),
                class_name="h-9 w-9 rounded-md bg-blue-600 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    "Safety guardrails are active",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Assistant drafts, you approve, you submit. Caps prevent burst-applying and recruiter spam.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-center gap-3 shrink-0",
        ),
        rx.el.div(
            _meter(
                "Submissions today",
                PipelineState.submits_today,
                PipelineState.daily_submit_cap,
                PipelineState.cap_percent,
                "blue",
            ),
            _meter(
                "Recruiter outreach today",
                PipelineState.recruiter_sent_today,
                PipelineState.recruiter_daily_cap,
                PipelineState.recruiter_cap_percent,
                "amber",
            ),
            rx.el.div(
                rx.cond(
                    PipelineState.pause_all,
                    rx.el.button(
                        rx.icon("play", class_name="h-3.5 w-3.5"),
                        "Resume",
                        on_click=PipelineState.toggle_pause,
                        class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-gray-900 text-white text-sm font-medium hover:bg-gray-800",
                        type="button",
                    ),
                    rx.el.button(
                        rx.icon("pause", class_name="h-3.5 w-3.5"),
                        "Pause all",
                        on_click=PipelineState.toggle_pause,
                        class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-gray-700 text-sm font-medium hover:bg-gray-50",
                        type="button",
                    ),
                ),
                class_name="shrink-0",
            ),
            class_name="flex items-center gap-6 flex-wrap",
        ),
        class_name="flex items-center justify-between gap-6 bg-white border border-gray-200 rounded-lg p-4 flex-wrap",
    )
