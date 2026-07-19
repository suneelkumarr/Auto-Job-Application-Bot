import reflex as rx
from app.components.layout import shell
from app.states.pipeline_state import PipelineState, ActivityEvent


def _kind_icon(kind: rx.Var, icon: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.icon(icon, class_name="h-3.5 w-3.5"),
        class_name=rx.match(
            kind,
            (
                "safety",
                "h-7 w-7 rounded-full bg-amber-50 text-amber-700 flex items-center justify-center border border-amber-100 shrink-0",
            ),
            (
                "approved",
                "h-7 w-7 rounded-full bg-emerald-50 text-emerald-700 flex items-center justify-center border border-emerald-100 shrink-0",
            ),
            (
                "draft",
                "h-7 w-7 rounded-full bg-blue-50 text-blue-700 flex items-center justify-center border border-blue-100 shrink-0",
            ),
            (
                "submitted",
                "h-7 w-7 rounded-full bg-violet-50 text-violet-700 flex items-center justify-center border border-violet-100 shrink-0",
            ),
            (
                "recruiter",
                "h-7 w-7 rounded-full bg-indigo-50 text-indigo-700 flex items-center justify-center border border-indigo-100 shrink-0",
            ),
            (
                "status",
                "h-7 w-7 rounded-full bg-gray-100 text-gray-700 flex items-center justify-center border border-gray-200 shrink-0",
            ),
            (
                "discovery",
                "h-7 w-7 rounded-full bg-sky-50 text-sky-700 flex items-center justify-center border border-sky-100 shrink-0",
            ),
            "h-7 w-7 rounded-full bg-gray-100 text-gray-600 flex items-center justify-center border border-gray-200 shrink-0",
        ),
    )


def _kind_pill(kind: rx.Var) -> rx.Component:
    return rx.match(
        kind,
        (
            "safety",
            rx.el.span(
                "Safety",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-amber-50 text-amber-700 border border-amber-100",
            ),
        ),
        (
            "approved",
            rx.el.span(
                "Approved",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-emerald-50 text-emerald-700 border border-emerald-100",
            ),
        ),
        (
            "draft",
            rx.el.span(
                "Draft",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-blue-50 text-blue-700 border border-blue-100",
            ),
        ),
        (
            "submitted",
            rx.el.span(
                "Submitted",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-violet-50 text-violet-700 border border-violet-100",
            ),
        ),
        (
            "recruiter",
            rx.el.span(
                "Recruiter",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-indigo-50 text-indigo-700 border border-indigo-100",
            ),
        ),
        (
            "status",
            rx.el.span(
                "Status change",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-gray-100 text-gray-700 border border-gray-200",
            ),
        ),
        (
            "discovery",
            rx.el.span(
                "Discovery",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-sky-50 text-sky-700 border border-sky-100",
            ),
        ),
        rx.el.span(
            kind,
            class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-gray-100 text-gray-700",
        ),
    )


def _event_row(ev: ActivityEvent) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            _kind_icon(ev["kind"], ev["icon"]),
            rx.el.div(class_name="w-px flex-1 bg-gray-100 mt-1"),
            class_name="flex flex-col items-center shrink-0",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    ev["title"],
                    class_name="text-sm font-medium text-gray-900 leading-snug",
                ),
                _kind_pill(ev["kind"]),
                class_name="flex items-start justify-between gap-3 flex-wrap",
            ),
            rx.el.p(
                ev["detail"],
                class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
            ),
            rx.el.div(
                rx.el.span(ev["time"], class_name="text-[11px] text-gray-400"),
                rx.cond(
                    ev["application_id"] != "",
                    rx.el.button(
                        rx.icon("arrow-up-right", class_name="h-3 w-3"),
                        "Open application",
                        on_click=[
                            PipelineState.select_application(
                                ev["application_id"]
                            ),
                            rx.redirect("/pipeline"),
                        ],
                        class_name="inline-flex items-center gap-1 text-[11px] font-medium text-blue-600 hover:text-blue-700",
                        type="button",
                    ),
                    rx.fragment(),
                ),
                class_name="flex items-center gap-3 mt-1.5",
            ),
            class_name="flex-1 pb-4 min-w-0",
        ),
        class_name="flex items-stretch gap-3",
    )


def _day_group(day: str, events: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                day,
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.span(
                events.length(),
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-gray-100 text-gray-600",
            ),
            class_name="flex items-center gap-2 px-4 py-2.5 bg-gray-50/60 border-b border-gray-100 sticky top-0 z-[1]",
        ),
        rx.el.div(
            rx.foreach(events, _event_row),
            class_name="px-4 pt-4",
        ),
    )


def _timeline() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Activity log",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Every action the assistant took — and every safety rule it enforced on your behalf.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.span(
                f"{PipelineState.activity.length()} events",
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-gray-100 text-gray-600",
            ),
            class_name="flex items-center justify-between gap-3 px-4 py-3 border-b border-gray-200",
        ),
        _day_group("Today", PipelineState.activity_today),
        _day_group("Yesterday", PipelineState.activity_yesterday),
        _day_group("This week", PipelineState.activity_this_week),
        class_name="bg-white border border-gray-200 rounded-lg overflow-hidden",
    )


def _summary() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Assistant summary",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "What ran and what was blocked.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Drafts created today", class_name="text-xs text-gray-500"
                ),
                rx.el.p(
                    "4",
                    class_name="text-lg font-semibold text-gray-900 tabular-nums",
                ),
                class_name="py-3",
            ),
            rx.el.div(
                rx.el.p(
                    "Applications you submitted today",
                    class_name="text-xs text-gray-500",
                ),
                rx.el.p(
                    PipelineState.submits_today,
                    class_name="text-lg font-semibold text-gray-900 tabular-nums",
                ),
                class_name="py-3 border-t border-gray-100",
            ),
            rx.el.div(
                rx.el.p(
                    "Outreach you sent today",
                    class_name="text-xs text-gray-500",
                ),
                rx.el.p(
                    PipelineState.recruiter_sent_today,
                    class_name="text-lg font-semibold text-gray-900 tabular-nums",
                ),
                class_name="py-3 border-t border-gray-100",
            ),
            rx.el.div(
                rx.el.p(
                    "Safety rules enforced", class_name="text-xs text-gray-500"
                ),
                rx.el.p(
                    PipelineState.safety_event_count,
                    class_name="text-lg font-semibold text-amber-700 tabular-nums",
                ),
                class_name="py-3 border-t border-gray-100",
            ),
            class_name="px-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "shield-check",
                    class_name="h-3.5 w-3.5 text-blue-600 shrink-0 mt-0.5",
                ),
                rx.el.p(
                    "The assistant is an assistant. It cannot submit applications, send messages, or bypass recruiter conversations on its own — all it does is draft, and log what it did for you.",
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-3 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 py-3",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def activity_page() -> rx.Component:
    return shell(
        "Activity log",
        "Chronological record of everything the assistant did — and everything it refused to do.",
        "activity",
        rx.el.div(
            _timeline(),
            _summary(),
            class_name="grid grid-cols-1 lg:grid-cols-[minmax(0,1fr)_320px] gap-4",
        ),
    )
