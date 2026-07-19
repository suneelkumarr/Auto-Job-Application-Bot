import reflex as rx
from app.states.tailor_state import TailorState, ExperienceItem


def _field(
    label: str, value: rx.Var, on_change, placeholder: str = ""
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="text-[11px] font-semibold text-gray-500 uppercase tracking-wider",
        ),
        rx.el.input(
            default_value=value,
            on_change=on_change.debounce(400),
            placeholder=placeholder,
            class_name="w-full h-8 px-2.5 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 mt-1",
        ),
        class_name="flex flex-col",
    )


def _textarea(
    label: str, value: rx.Var, on_change, rows: int = 4
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="text-[11px] font-semibold text-gray-500 uppercase tracking-wider",
        ),
        rx.el.textarea(
            default_value=value,
            on_change=on_change.debounce(500),
            rows=rows,
            class_name="w-full px-2.5 py-2 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 mt-1 leading-relaxed resize-none",
        ),
        class_name="flex flex-col",
    )


def _experience_row(exp: ExperienceItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    exp["role"],
                    class_name="text-sm font-semibold text-gray-900 leading-tight",
                ),
                rx.el.p(
                    exp["company"],
                    class_name="text-xs text-gray-600 mt-0.5",
                ),
            ),
            rx.el.span(
                exp["dates"],
                class_name="text-[11px] text-gray-500 shrink-0",
            ),
            class_name="flex items-start justify-between gap-3",
        ),
        rx.el.ul(
            rx.foreach(
                exp["bullets"],
                lambda b: rx.el.li(
                    b,
                    class_name="text-xs text-gray-600 leading-relaxed pl-3 relative before:content-['•'] before:absolute before:left-0 before:text-gray-400",
                ),
            ),
            class_name="flex flex-col gap-1 mt-2",
        ),
        class_name="py-3 border-b border-gray-100 last:border-b-0",
    )


def profile_editor() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Base profile",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Source of truth. Edits here influence future drafts.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.span(
                rx.icon("lock", class_name="h-3 w-3"),
                "Local only",
                class_name="inline-flex items-center gap-1 text-[10px] font-medium px-1.5 py-0.5 rounded bg-gray-100 text-gray-600",
            ),
            class_name="flex items-start justify-between px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                _field(
                    "Full name",
                    TailorState.full_name,
                    TailorState.set_full_name,
                ),
                _field(
                    "Headline", TailorState.headline, TailorState.set_headline
                ),
                class_name="grid grid-cols-1 sm:grid-cols-2 gap-3",
            ),
            rx.el.div(
                _field("Email", TailorState.email, TailorState.set_email),
                _field("Phone", TailorState.phone, TailorState.set_phone),
                class_name="grid grid-cols-1 sm:grid-cols-2 gap-3 mt-3",
            ),
            _field(
                "Location",
                TailorState.location,
                TailorState.set_location,
            ),
            _textarea(
                "Summary",
                TailorState.summary,
                TailorState.set_summary,
                rows=4,
            ),
            _textarea(
                "Skills (comma separated)",
                TailorState.skills_text,
                TailorState.set_skills,
                rows=3,
            ),
            class_name="px-4 py-4 flex flex-col gap-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Experience",
                    class_name="text-[11px] font-semibold text-gray-500 uppercase tracking-wider",
                ),
                rx.el.button(
                    rx.icon("pencil", class_name="h-3 w-3"),
                    "Edit",
                    class_name="inline-flex items-center gap-1 h-6 px-2 rounded-md text-[11px] font-medium text-gray-600 hover:bg-gray-100",
                    type="button",
                ),
                class_name="flex items-center justify-between mb-1",
            ),
            rx.foreach(TailorState.experience, _experience_row),
            class_name="px-4 pb-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )
