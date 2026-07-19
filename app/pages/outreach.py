import reflex as rx
from app.components.layout import shell
from app.components.pipeline.safety_bar import safety_bar
from app.states.pipeline_state import PipelineState, OutreachMessage


def _channel_badge(channel: rx.Var) -> rx.Component:
    return rx.match(
        channel,
        (
            "email",
            rx.el.span(
                rx.icon("mail", class_name="h-3 w-3"),
                "Email",
                class_name="inline-flex items-center gap-1 text-[10px] font-medium px-1.5 py-0.5 rounded bg-gray-100 text-gray-700",
            ),
        ),
        (
            "linkedin",
            rx.el.span(
                rx.icon("external_link", class_name="h-3 w-3"),
                "LinkedIn",
                class_name="inline-flex items-center gap-1 text-[10px] font-medium px-1.5 py-0.5 rounded bg-blue-50 text-blue-700",
            ),
        ),
        rx.el.span(
            channel,
            class_name="text-[10px] font-medium px-1.5 py-0.5 rounded bg-gray-100 text-gray-700",
        ),
    )


def _msg_status_pill(status: rx.Var) -> rx.Component:
    return rx.match(
        status,
        (
            "draft",
            rx.el.span(
                "Draft",
                class_name="inline-flex items-center text-[10px] font-medium px-1.5 py-0.5 rounded bg-gray-100 text-gray-700 border border-gray-200",
            ),
        ),
        (
            "needs_review",
            rx.el.span(
                "Needs review",
                class_name="inline-flex items-center text-[10px] font-medium px-1.5 py-0.5 rounded bg-amber-50 text-amber-700 border border-amber-100",
            ),
        ),
        (
            "reviewed",
            rx.el.span(
                "Reviewed",
                class_name="inline-flex items-center text-[10px] font-medium px-1.5 py-0.5 rounded bg-blue-50 text-blue-700 border border-blue-100",
            ),
        ),
        (
            "sent",
            rx.el.span(
                "Sent",
                class_name="inline-flex items-center text-[10px] font-medium px-1.5 py-0.5 rounded bg-emerald-50 text-emerald-700 border border-emerald-100",
            ),
        ),
        rx.el.span(status),
    )


def _msg_row(m: OutreachMessage) -> rx.Component:
    is_active = PipelineState.selected_message_id == m["id"]
    return rx.el.button(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    m["recipient"],
                    class_name="text-sm font-semibold text-gray-900 text-left leading-tight",
                ),
                rx.el.p(
                    f"{m['recipient_title']} · {m['company']}",
                    class_name="text-[11px] text-gray-500 mt-0.5 text-left",
                ),
                class_name="flex-1 min-w-0",
            ),
            _channel_badge(m["channel"]),
            class_name="flex items-start justify-between gap-2 w-full",
        ),
        rx.el.p(
            m["subject"],
            class_name="text-xs text-gray-700 mt-1.5 text-left line-clamp-1",
        ),
        rx.el.div(
            _msg_status_pill(m["status"]),
            rx.el.span(m["updated"], class_name="text-[10px] text-gray-400"),
            class_name="flex items-center justify-between gap-2 mt-2",
        ),
        rx.cond(
            m["warnings"].length() > 0,
            rx.el.div(
                rx.icon(
                    "shield-alert", class_name="h-3 w-3 text-amber-600 shrink-0"
                ),
                rx.el.span(
                    m["warnings"][0],
                    class_name="text-[10px] text-amber-700 leading-snug text-left",
                ),
                class_name="flex items-start gap-1 mt-1.5 px-1.5 py-1 rounded bg-amber-50 border border-amber-100",
            ),
            rx.fragment(),
        ),
        on_click=lambda: PipelineState.select_message(m["id"]),
        class_name=rx.cond(
            is_active,
            "w-full p-3 rounded-md border border-blue-200 bg-blue-50/50 hover:bg-blue-50 transition-colors",
            "w-full p-3 rounded-md border border-transparent hover:bg-gray-50 transition-colors",
        ),
        type="button",
    )


def _list() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Outreach drafts",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    f"{PipelineState.messages_needing_review} need your review",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            class_name="px-3 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(PipelineState.messages, _msg_row),
            class_name="flex flex-col gap-1 p-2",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _editor() -> rx.Component:
    m = PipelineState.selected_message
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        m["subject"],
                        class_name="text-sm font-semibold text-gray-900",
                    ),
                    rx.el.p(
                        f"To {m['recipient']} · {m['recipient_title']} · {m['company']}",
                        class_name="text-xs text-gray-500 mt-0.5",
                    ),
                ),
                rx.el.div(
                    _channel_badge(m["channel"]),
                    _msg_status_pill(m["status"]),
                    class_name="flex items-center gap-1.5",
                ),
                class_name="flex items-start justify-between gap-3 px-4 py-3 border-b border-gray-200",
            ),
        ),
        rx.cond(
            m["warnings"].length() > 0,
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "shield-alert",
                        class_name="h-4 w-4 text-amber-600 mt-0.5 shrink-0",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Safety rule prevents sending this message",
                            class_name="text-sm font-semibold text-amber-800",
                        ),
                        rx.el.ul(
                            rx.foreach(
                                m["warnings"],
                                lambda w: rx.el.li(
                                    w,
                                    class_name="text-xs text-amber-700 leading-relaxed pl-3 relative before:content-['•'] before:absolute before:left-0",
                                ),
                            ),
                            class_name="flex flex-col gap-0.5 mt-1",
                        ),
                    ),
                    class_name="flex items-start gap-2.5",
                ),
                class_name="mx-4 mt-4 p-3 rounded-md bg-amber-50 border border-amber-200",
            ),
            rx.fragment(),
        ),
        rx.el.div(
            rx.el.label(
                "Message body",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
            ),
            rx.el.textarea(
                default_value=m["body"],
                on_change=PipelineState.update_message_body.debounce(500),
                rows=14,
                disabled=m["warnings"].length() > 0,
                class_name=rx.cond(
                    m["warnings"].length() > 0,
                    "w-full mt-1.5 px-3.5 py-3 text-sm rounded-md border border-gray-200 bg-gray-50 text-gray-500 leading-relaxed resize-none font-mono cursor-not-allowed",
                    "w-full mt-1.5 px-3.5 py-3 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 leading-relaxed resize-none font-mono",
                ),
            ),
            class_name="px-4 py-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "shield-check",
                    class_name="h-3.5 w-3.5 text-blue-600 shrink-0 mt-0.5",
                ),
                rx.el.p(
                    "Assistant never sends outreach on your behalf. Review, mark reviewed, then send it yourself from your inbox or LinkedIn.",
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-2.5 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 pb-3",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("copy", class_name="h-3.5 w-3.5"),
                "Copy",
                on_click=rx.set_clipboard(
                    PipelineState.selected_message["body"]
                ),
                class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                type="button",
            ),
            rx.el.div(class_name="flex-1"),
            rx.el.button(
                rx.icon("eye", class_name="h-3.5 w-3.5"),
                "Mark reviewed",
                on_click=lambda: PipelineState.mark_message_reviewed(
                    PipelineState.selected_message_id
                ),
                disabled=(m["status"] == "sent") | (m["warnings"].length() > 0),
                class_name=rx.cond(
                    (m["status"] == "sent") | (m["warnings"].length() > 0),
                    "inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-gray-100 text-gray-400 text-sm font-medium cursor-not-allowed",
                    "inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                ),
                type="button",
            ),
            rx.el.button(
                rx.icon("send", class_name="h-3.5 w-3.5"),
                "I sent this",
                on_click=lambda: PipelineState.mark_message_sent(
                    PipelineState.selected_message_id
                ),
                disabled=(m["status"] != "reviewed")
                | (m["warnings"].length() > 0),
                class_name=rx.cond(
                    (m["status"] != "reviewed") | (m["warnings"].length() > 0),
                    "inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-gray-200 text-gray-500 text-sm font-medium cursor-not-allowed",
                    "inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700",
                ),
                type="button",
            ),
            class_name="flex items-center gap-2 px-4 py-3 border-t border-gray-200 bg-gray-50/50",
        ),
        class_name="bg-white border border-gray-200 rounded-lg flex flex-col",
    )


def _guardrails() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Outreach guardrails",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "Prevents recruiter spam and honors existing conversations.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("gauge", class_name="h-4 w-4 text-gray-500 mt-0.5"),
                    rx.el.div(
                        rx.el.p(
                            "Recruiter outreach cap",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "Never send more than this per day, no matter what.",
                            class_name="text-xs text-gray-500 mt-0.5",
                        ),
                        rx.el.div(
                            rx.el.input(
                                type="number",
                                default_value=PipelineState.recruiter_daily_cap.to_string(),
                                on_change=PipelineState.set_recruiter_cap.debounce(
                                    400
                                ),
                                min="1",
                                max="20",
                                class_name="w-16 h-7 px-2 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden",
                            ),
                            rx.el.span(
                                "per day", class_name="text-xs text-gray-500"
                            ),
                            class_name="flex items-center gap-2 mt-2",
                        ),
                    ),
                    class_name="flex items-start gap-2.5",
                ),
                class_name="py-3",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "message-square-heart",
                        class_name="h-4 w-4 text-gray-500 mt-0.5",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Respect active recruiter conversations",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "If a recruiter has already reached out, assistant won't message them — you should reply to their thread directly.",
                            class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                        ),
                    ),
                    class_name="flex items-start gap-2.5",
                ),
                class_name="py-3 border-t border-gray-100",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("clock", class_name="h-4 w-4 text-gray-500 mt-0.5"),
                    rx.el.div(
                        rx.el.p(
                            "Cooldown between messages",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            f"Minimum {PipelineState.cooldown_minutes} minutes between drafts to the same recipient.",
                            class_name="text-xs text-gray-500 mt-0.5",
                        ),
                    ),
                    class_name="flex items-start gap-2.5",
                ),
                class_name="py-3 border-t border-gray-100",
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def outreach_page() -> rx.Component:
    return shell(
        "Recruiter outreach",
        "Thoughtful, opt-out friendly recruiter messages — drafted by the assistant, reviewed and sent by you.",
        "outreach",
        safety_bar(),
        rx.el.div(
            rx.el.div(
                _list(),
                _guardrails(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            rx.el.div(
                _editor(),
                class_name="min-w-0",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-[340px_minmax(0,1fr)] gap-4",
        ),
    )
