import reflex as rx
from app.components.layout import shell
from app.components.tailor.job_selector import job_selector
from app.components.tailor.jd_analysis import jd_analysis
from app.components.tailor.profile_editor import profile_editor
from app.components.tailor.draft_workspace import draft_workspace
from app.states.tailor_state import TailorState


def _safety_banner() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-4 w-4 text-white"),
                class_name="h-9 w-9 rounded-md bg-blue-600 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    "Drafting workspace — nothing leaves your machine",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Applyr drafts locally. Review every section, approve it, then send it yourself. The assistant never emails recruiters or submits applications on your behalf.",
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
            ),
            class_name="flex items-center gap-3 flex-1 min-w-0",
        ),
        rx.el.div(
            rx.el.span(
                f"{TailorState.approved_count} of {TailorState.total_sections} sections approved",
                class_name="text-[11px] font-medium text-gray-600 px-2 py-1 rounded-md bg-gray-100",
            ),
            class_name="flex items-center gap-2 shrink-0",
        ),
        class_name="flex items-center justify-between gap-4 bg-white border border-gray-200 rounded-lg p-4",
    )


def tailor_page() -> rx.Component:
    return shell(
        "Tailor drafts",
        "Adapt your resume, cover letter, and recruiter outreach to a specific role. Review, edit, approve — before anything is sent.",
        "tailor",
        _safety_banner(),
        rx.el.div(
            rx.el.div(
                job_selector(),
                jd_analysis(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            rx.el.div(
                draft_workspace(),
                class_name="min-w-0",
            ),
            rx.el.div(
                profile_editor(),
                class_name="min-w-0",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-[320px_minmax(0,1fr)_360px] gap-4",
        ),
    )
