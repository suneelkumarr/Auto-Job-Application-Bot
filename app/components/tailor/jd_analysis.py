import reflex as rx
from app.states.tailor_state import TailorState


def _kw_matched(kw: rx.Var) -> rx.Component:
    return rx.el.span(
        rx.icon("check", class_name="h-3 w-3"),
        kw,
        class_name="inline-flex items-center gap-1 text-[11px] font-medium px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-100",
    )


def _kw_missing(kw: rx.Var) -> rx.Component:
    return rx.el.span(
        rx.icon("circle-alert", class_name="h-3 w-3"),
        kw,
        class_name="inline-flex items-center gap-1 text-[11px] font-medium px-2 py-0.5 rounded-full bg-amber-50 text-amber-700 border border-amber-100",
    )


def jd_analysis() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Job description",
                    class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-400",
                ),
                rx.el.p(
                    TailorState.selected_job["title"],
                    class_name="text-sm font-semibold text-gray-900 mt-0.5",
                ),
                rx.el.div(
                    rx.el.span(
                        TailorState.selected_job["company"],
                        class_name="text-xs font-medium text-gray-700",
                    ),
                    rx.el.span("·", class_name="text-xs text-gray-300"),
                    rx.el.span(
                        TailorState.selected_job["salary"],
                        class_name="text-xs text-gray-500",
                    ),
                    rx.el.span("·", class_name="text-xs text-gray-300"),
                    rx.el.span(
                        TailorState.selected_job["source"],
                        class_name="text-xs text-gray-500",
                    ),
                    class_name="flex items-center gap-1.5 flex-wrap mt-0.5",
                ),
            ),
            rx.el.div(
                rx.el.p(
                    f"{TailorState.match_score}%",
                    class_name="text-2xl font-semibold text-gray-900 tracking-tight leading-none",
                ),
                rx.el.p(
                    "keyword match",
                    class_name="text-[10px] text-gray-500 uppercase tracking-wider mt-1",
                ),
                class_name="text-right shrink-0",
            ),
            class_name="flex items-start justify-between gap-4 px-4 pt-4 pb-3 border-b border-gray-100",
        ),
        rx.el.div(
            rx.el.p(
                TailorState.selected_job["description"],
                class_name="text-xs text-gray-600 leading-relaxed",
            ),
            class_name="px-4 py-3 border-b border-gray-100 bg-gray-50/50",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Matched in your profile",
                    class_name="text-[11px] font-semibold text-gray-700",
                ),
                rx.el.span(
                    TailorState.matched_keywords.length(),
                    class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-emerald-50 text-emerald-700",
                ),
                class_name="flex items-center gap-2 mb-2",
            ),
            rx.el.div(
                rx.foreach(TailorState.matched_keywords, _kw_matched),
                class_name="flex flex-wrap gap-1.5",
            ),
            class_name="px-4 py-3 border-b border-gray-100",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Gaps to address",
                    class_name="text-[11px] font-semibold text-gray-700",
                ),
                rx.el.span(
                    TailorState.missing_keywords.length(),
                    class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-amber-50 text-amber-700",
                ),
                class_name="flex items-center gap-2 mb-2",
            ),
            rx.cond(
                TailorState.missing_keywords.length() > 0,
                rx.el.div(
                    rx.foreach(TailorState.missing_keywords, _kw_missing),
                    class_name="flex flex-wrap gap-1.5",
                ),
                rx.el.p(
                    "No obvious gaps — your profile covers this JD's keywords.",
                    class_name="text-xs text-gray-500",
                ),
            ),
            rx.el.p(
                "Consider weaving missing terms into your summary or a bullet — only where they're honestly true of your experience.",
                class_name="text-[11px] text-gray-500 mt-2 leading-relaxed",
            ),
            class_name="px-4 py-3",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )
