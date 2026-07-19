import reflex as rx
from app.components.layout import shell
from app.states.pipeline_state import PipelineState


def _kpi(
    icon: str, label: str, value: rx.Var | str, sub: str, tone: str = "blue"
) -> rx.Component:
    tone_cls = {
        "blue": "bg-blue-50 text-blue-600",
        "emerald": "bg-emerald-50 text-emerald-600",
        "amber": "bg-amber-50 text-amber-600",
        "violet": "bg-violet-50 text-violet-600",
    }[tone]
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name="h-4 w-4"),
                class_name=f"h-8 w-8 rounded-md flex items-center justify-center {tone_cls}",
            ),
            class_name="flex items-center justify-between",
        ),
        rx.el.p(label, class_name="text-xs font-medium text-gray-500 mt-3"),
        rx.el.p(
            value,
            class_name="text-2xl font-semibold text-gray-900 tracking-tight mt-0.5 tabular-nums",
        ),
        rx.el.p(sub, class_name="text-[11px] text-gray-500 mt-1"),
        class_name="bg-white border border-gray-200 rounded-lg p-4",
    )


def _funnel_row(
    label: str, count: rx.Var, total: rx.Var, tone: str
) -> rx.Component:
    bar_cls = {
        "gray": "h-full bg-gray-400 rounded-full",
        "amber": "h-full bg-amber-500 rounded-full",
        "blue": "h-full bg-blue-600 rounded-full",
        "violet": "h-full bg-violet-500 rounded-full",
        "indigo": "h-full bg-indigo-500 rounded-full",
        "emerald": "h-full bg-emerald-500 rounded-full",
        "rose": "h-full bg-rose-500 rounded-full",
    }[tone]
    pct = rx.cond(total > 0, (count * 100) / total, 0)
    return rx.el.div(
        rx.el.div(
            rx.el.span(label, class_name="text-sm text-gray-700 font-medium"),
            rx.el.span(
                count,
                class_name="text-sm font-semibold text-gray-900 tabular-nums",
            ),
            class_name="flex items-center justify-between",
        ),
        rx.el.div(
            rx.el.div(
                class_name=bar_cls,
                style={
                    "width": rx.cond(pct >= 100, "100%", pct.to_string() + "%")
                },
            ),
            class_name="mt-1.5 h-1.5 w-full rounded-full bg-gray-100 overflow-hidden",
        ),
        class_name="flex flex-col",
    )


def _funnel() -> rx.Component:
    total = PipelineState.applications.length()
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Pipeline funnel",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "Where every discovered role lands.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _funnel_row("Draft", PipelineState.count_draft, total, "gray"),
            _funnel_row(
                "Needs review", PipelineState.count_awaiting, total, "amber"
            ),
            _funnel_row(
                "Approved", PipelineState.count_approved, total, "blue"
            ),
            _funnel_row(
                "Submitted", PipelineState.count_submitted, total, "violet"
            ),
            _funnel_row(
                "Interview", PipelineState.count_interview, total, "indigo"
            ),
            _funnel_row("Offer", PipelineState.count_offer, total, "emerald"),
            _funnel_row(
                "Rejected", PipelineState.count_rejected, total, "rose"
            ),
            class_name="px-4 py-4 flex flex-col gap-3",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _trend_chart() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Submissions & responses (14d)",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Pacing stays healthy — quality over volume.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.span(class_name="h-2 w-2 rounded-full bg-blue-600"),
                    rx.el.span(
                        "Submitted", class_name="text-[11px] text-gray-600"
                    ),
                    class_name="flex items-center gap-1.5",
                ),
                rx.el.div(
                    rx.el.span(
                        class_name="h-2 w-2 rounded-full bg-emerald-500"
                    ),
                    rx.el.span(
                        "Responses", class_name="text-[11px] text-gray-600"
                    ),
                    class_name="flex items-center gap-1.5",
                ),
                class_name="flex items-center gap-3",
            ),
            class_name="flex items-start justify-between gap-4 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.recharts.bar_chart(
                rx.recharts.cartesian_grid(
                    horizontal=True, vertical=False, class_name="opacity-40"
                ),
                rx.recharts.graphing_tooltip(),
                rx.recharts.bar(
                    data_key="submitted",
                    fill="#2563eb",
                    radius=4,
                ),
                rx.recharts.bar(
                    data_key="responses",
                    fill="#10b981",
                    radius=4,
                ),
                rx.recharts.x_axis(
                    data_key="day",
                    axis_line=False,
                    tick_line=False,
                    custom_attrs={"fontSize": "11px"},
                ),
                rx.recharts.y_axis(
                    axis_line=False,
                    tick_line=False,
                    custom_attrs={"fontSize": "11px"},
                ),
                data=PipelineState.submissions_trend,
                width="100%",
                height=260,
                margin={"left": 8, "right": 16, "top": 12, "bottom": 4},
            ),
            class_name="px-4 py-3",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _source_breakdown() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "By source", class_name="text-sm font-semibold text-gray-900"
            ),
            rx.el.p(
                "Which channels produce the roles you actually apply to.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(
                PipelineState.source_counts,
                lambda item: rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "globe", class_name="h-3.5 w-3.5 text-gray-500"
                        ),
                        rx.el.span(
                            item["source"],
                            class_name="text-sm font-medium text-gray-800",
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    rx.el.span(
                        item["count"],
                        class_name="text-sm font-semibold text-gray-900 tabular-nums",
                    ),
                    class_name="flex items-center justify-between py-2.5 border-b border-gray-100 last:border-b-0",
                ),
            ),
            class_name="px-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _safety_summary() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-4 w-4 text-blue-600"),
                class_name="h-8 w-8 rounded-md bg-blue-50 flex items-center justify-center",
            ),
            rx.el.div(
                rx.el.p(
                    "Safety posture",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "The assistant enforces these rules even when you'd let it run.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            class_name="flex items-center gap-2.5 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "user-check",
                    class_name="h-3.5 w-3.5 text-emerald-600 mt-0.5",
                ),
                rx.el.p(
                    "Every submission requires your explicit approval — always on.",
                    class_name="text-xs text-gray-700 leading-relaxed",
                ),
                class_name="flex items-start gap-2 py-2",
            ),
            rx.el.div(
                rx.icon(
                    "gauge", class_name="h-3.5 w-3.5 text-emerald-600 mt-0.5"
                ),
                rx.el.p(
                    f"Daily submission cap: {PipelineState.daily_submit_cap} • used {PipelineState.submits_today} today.",
                    class_name="text-xs text-gray-700 leading-relaxed",
                ),
                class_name="flex items-start gap-2 py-2 border-t border-gray-100",
            ),
            rx.el.div(
                rx.icon(
                    "message-square-heart",
                    class_name="h-3.5 w-3.5 text-emerald-600 mt-0.5",
                ),
                rx.el.p(
                    f"Recruiter outreach cap: {PipelineState.recruiter_daily_cap} • used {PipelineState.recruiter_sent_today} today.",
                    class_name="text-xs text-gray-700 leading-relaxed",
                ),
                class_name="flex items-start gap-2 py-2 border-t border-gray-100",
            ),
            rx.el.div(
                rx.icon(
                    "shield-alert",
                    class_name="h-3.5 w-3.5 text-emerald-600 mt-0.5",
                ),
                rx.el.p(
                    "Assistant refuses to message recruiters with active inbound conversations.",
                    class_name="text-xs text-gray-700 leading-relaxed",
                ),
                class_name="flex items-start gap-2 py-2 border-t border-gray-100",
            ),
            class_name="px-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def analytics_page() -> rx.Component:
    return shell(
        "Analytics",
        "Response rates, funnel health, and pacing over time. Signal, not vanity.",
        "analytics",
        rx.el.div(
            _kpi(
                "send",
                "Applications submitted",
                PipelineState.count_submitted
                + PipelineState.count_interview
                + PipelineState.count_offer
                + PipelineState.count_rejected,
                "Across the last 14 days",
                "blue",
            ),
            _kpi(
                "message-square-reply",
                "Response rate",
                f"{PipelineState.response_rate}%",
                "Submitted → any recruiter reply",
                "emerald",
            ),
            _kpi(
                "calendar-check",
                "Interview rate",
                f"{PipelineState.interview_rate}%",
                "Submitted → phone screen or later",
                "violet",
            ),
            _kpi(
                "target",
                "Avg match score",
                f"{PipelineState.avg_match}%",
                "Quality bar the assistant filters against",
                "amber",
            ),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4",
        ),
        _trend_chart(),
        rx.el.div(
            _funnel(),
            rx.el.div(
                _source_breakdown(),
                _safety_summary(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-[minmax(0,1fr)_360px] gap-4",
        ),
    )
