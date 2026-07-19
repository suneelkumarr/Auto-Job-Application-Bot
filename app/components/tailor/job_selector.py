import reflex as rx
from app.states.tailor_state import TailorState, TargetJob


def _job_option(job: TargetJob) -> rx.Component:
    is_active = TailorState.selected_job_id == job["id"]
    return rx.el.button(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    job["company"][0],
                    class_name="text-xs font-semibold text-gray-700",
                ),
                class_name="h-8 w-8 rounded-md bg-gray-100 border border-gray-200 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    job["title"],
                    class_name="text-sm font-semibold text-gray-900 text-left leading-tight",
                ),
                rx.el.div(
                    rx.el.span(
                        job["company"],
                        class_name="text-[11px] text-gray-600 font-medium",
                    ),
                    rx.el.span("·", class_name="text-[11px] text-gray-300"),
                    rx.el.span(
                        job["location"],
                        class_name="text-[11px] text-gray-500",
                    ),
                    rx.cond(
                        job["remote"],
                        rx.el.span(
                            "Remote",
                            class_name="text-[10px] font-medium text-emerald-700 bg-emerald-50 border border-emerald-100 rounded px-1 py-0.5 ml-1",
                        ),
                        rx.fragment(),
                    ),
                    class_name="flex items-center gap-1 mt-0.5 flex-wrap",
                ),
                class_name="flex-1 min-w-0",
            ),
            rx.cond(
                is_active,
                rx.icon("check", class_name="h-4 w-4 text-blue-600 shrink-0"),
                rx.fragment(),
            ),
            class_name="flex items-start gap-2.5 w-full",
        ),
        on_click=lambda: TailorState.select_job(job["id"]),
        class_name=rx.cond(
            is_active,
            "w-full text-left p-2.5 rounded-md border border-blue-200 bg-blue-50/60 hover:bg-blue-50 transition-colors",
            "w-full text-left p-2.5 rounded-md border border-transparent hover:bg-gray-50 transition-colors",
        ),
        type="button",
    )


def job_selector() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Target role",
                    class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-400",
                ),
                rx.el.p(
                    "Drafts tailor to this job.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.span(
                f"{TailorState.target_jobs.length()} eligible",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-gray-100 text-gray-600",
            ),
            class_name="flex items-start justify-between px-3 pt-3 pb-2",
        ),
        rx.el.div(
            rx.foreach(TailorState.target_jobs, _job_option),
            class_name="flex flex-col gap-1 px-2 pb-2",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )
