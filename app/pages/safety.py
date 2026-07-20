import reflex as rx
from app.components.layout import shell
from app.states.safety_state import SafetyState, BlockedAction, SafetyEvent


def _toggle(checked: rx.Var, on_click, disabled: bool = False) -> rx.Component:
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
        disabled=disabled,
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


def _number_row(
    icon: str,
    title: str,
    detail: str,
    value: rx.Var,
    on_change,
    suffix: str,
    min_v: str = "1",
    max_v: str = "100",
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="h-4 w-4 text-gray-500 mt-0.5"),
            rx.el.div(
                rx.el.p(title, class_name="text-sm font-medium text-gray-900"),
                rx.el.p(
                    detail,
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
                rx.el.div(
                    rx.el.input(
                        type="number",
                        default_value=value.to_string(),
                        on_change=on_change.debounce(400),
                        min=min_v,
                        max=max_v,
                        class_name="w-20 h-8 px-2 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white",
                    ),
                    rx.el.span(suffix, class_name="text-xs text-gray-500"),
                    class_name="flex items-center gap-2 mt-2",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-start gap-2.5 flex-1",
        ),
        class_name="py-3",
    )


def _header_banner() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-4 w-4 text-white"),
                class_name="h-9 w-9 rounded-md bg-blue-600 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    "Applyr is an assistant — not an auto-applier",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "These rules enforce quality-over-volume behavior. No unsupervised applying. No recruiter spam. No bypassing humans. Every submission is reviewed and sent by you.",
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-center gap-3 flex-1 min-w-0",
        ),
        rx.el.div(
            rx.cond(
                SafetyState.master_pause,
                rx.el.button(
                    rx.icon("play", class_name="h-3.5 w-3.5"),
                    "Resume assistant",
                    on_click=SafetyState.toggle_master_pause,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-gray-900 text-white text-sm font-medium hover:bg-gray-800",
                    type="button",
                ),
                rx.el.button(
                    rx.icon("pause", class_name="h-3.5 w-3.5"),
                    "Pause all assistant activity",
                    on_click=SafetyState.toggle_master_pause,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-gray-700 text-sm font-medium hover:bg-gray-50",
                    type="button",
                ),
            ),
            class_name="shrink-0",
        ),
        class_name="flex items-center justify-between gap-4 bg-white border border-gray-200 rounded-lg p-4",
    )


def _pledge_card() -> rx.Component:
    def _item(text: str) -> rx.Component:
        return rx.el.li(
            rx.icon(
                "check",
                class_name="h-3.5 w-3.5 text-emerald-600 mt-0.5 shrink-0",
            ),
            rx.el.span(
                text, class_name="text-xs text-gray-700 leading-relaxed"
            ),
            class_name="flex items-start gap-2",
        )

    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Safe-assistant pledge",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "The commitments Applyr makes to you and to the recruiters on the other side.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.ul(
            _item(
                "Applyr never submits an application without your explicit approval."
            ),
            _item(
                "Applyr never sends recruiter messages on your behalf — you review and send from your own account."
            ),
            _item(
                "Applyr respects active recruiter conversations and won't cold-message people already talking to you."
            ),
            _item(
                "Applyr enforces daily and hourly pacing caps to prevent burst applying."
            ),
            _item(
                "Applyr only reads public job listings. It never logs into your accounts or bypasses anti-bot systems."
            ),
            _item(
                "Your profile, applications, and drafts stay on your device."
            ),
            class_name="flex flex-col gap-2 p-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _approval_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Approval rules",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "You stay in the loop on every material before it's used.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _row(
                "user-check",
                "Require approval before applying",
                "Every application queues as a draft. Assistant cannot submit anything without you.",
                rx.Var.create(True),
                SafetyState.toggle_approval_all,
                locked=True,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "file-text",
                "Require approval on tailored resume",
                "Assistant drafts a tailored resume per role. You approve it before it's attached.",
                SafetyState.require_approval_resume,
                SafetyState.toggle_approval_resume,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "mail",
                "Require approval on cover letters",
                "You review every generated cover letter before it counts as part of an application.",
                SafetyState.require_approval_cover,
                SafetyState.toggle_approval_cover,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "message-square",
                "Require approval on recruiter outreach",
                "Cold messages are drafts. You mark reviewed, then send from your own account.",
                SafetyState.require_approval_outreach,
                SafetyState.toggle_approval_outreach,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "shield-question",
                "Extra confirm on high-stakes submissions",
                "Show a confirm dialog before marking any application submitted.",
                SafetyState.require_double_confirm,
                SafetyState.toggle_double_confirm,
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _pacing_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Pacing controls",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "Hard caps that keep the search sustainable — for you and for the recruiters on the other side.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _number_row(
                "gauge",
                "Daily submission cap",
                "Max applications you can approve for submission in a single day.",
                SafetyState.daily_submit_cap,
                SafetyState.set_daily_cap,
                "approved applications / day",
                "1",
                "20",
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _number_row(
                "calendar-days",
                "Weekly submission cap",
                "Rolling 7-day ceiling. Prevents front-loading a whole week into one day.",
                SafetyState.weekly_submit_cap,
                SafetyState.set_weekly_cap,
                "applications / 7 days",
                "1",
                "100",
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _number_row(
                "building-2",
                "Per-company cap",
                "Max distinct roles queued at a single company. Avoids looking desperate.",
                SafetyState.per_company_cap,
                SafetyState.set_per_company_cap,
                "roles per company",
                "1",
                "10",
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _number_row(
                "zap",
                "Hourly burst cap",
                "Max drafts prepared per hour. Smooths pacing across your day.",
                SafetyState.hourly_burst_cap,
                SafetyState.set_hourly_burst,
                "drafts / hour",
                "1",
                "10",
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _recruiter_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Recruiter etiquette",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "Rules of respect for the humans on the other side.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _row(
                "message-square-heart",
                "Respect active recruiter conversations",
                "If a recruiter reached out to you in the last 30 days, no cold outreach is drafted for their company.",
                SafetyState.respect_active_conversations,
                SafetyState.toggle_respect_conversations,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "user-x",
                "Skip recently-applied recipients",
                "Don't draft outreach to someone you've applied to in the last 14 days.",
                SafetyState.skip_recent_applicants,
                SafetyState.toggle_skip_recent,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "circle-slash",
                "Include opt-out line in every message",
                'Every draft ends with "no worries if not a fit." Recruiters can bow out gracefully.',
                SafetyState.include_opt_out,
                SafetyState.toggle_opt_out,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _number_row(
                "gauge",
                "Recruiter outreach cap",
                "Max recruiter messages you can send per day. Prevents inbox flooding.",
                SafetyState.recruiter_daily_cap,
                SafetyState.set_recruiter_cap,
                "messages / day",
                "1",
                "20",
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _number_row(
                "history",
                "Cooldown per recipient",
                "Minimum wait between messages to the same person. No follow-up spam.",
                SafetyState.recruiter_cooldown_days,
                SafetyState.set_recruiter_cooldown,
                "days between messages",
                "1",
                "90",
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _quiet_hours_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Quiet hours & cooldowns",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "When the assistant sleeps.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _row(
                "moon",
                "Enable quiet hours",
                "Pause discovery and drafting during your chosen window each day.",
                SafetyState.quiet_hours_enabled,
                SafetyState.toggle_quiet_hours,
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "Start",
                        class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                    ),
                    rx.el.input(
                        type="time",
                        default_value=SafetyState.quiet_hours_start,
                        on_change=SafetyState.set_quiet_start.debounce(400),
                        class_name="w-full h-9 px-2.5 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white mt-1",
                    ),
                    class_name="flex flex-col flex-1",
                ),
                rx.el.div(
                    rx.el.label(
                        "End",
                        class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
                    ),
                    rx.el.input(
                        type="time",
                        default_value=SafetyState.quiet_hours_end,
                        on_change=SafetyState.set_quiet_end.debounce(400),
                        class_name="w-full h-9 px-2.5 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white mt-1",
                    ),
                    class_name="flex flex-col flex-1",
                ),
                class_name="flex items-end gap-3 py-3",
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _row(
                "calendar-x",
                "Pause on weekends",
                "No discovery, no drafts, no outreach on Saturdays and Sundays.",
                SafetyState.weekend_pause,
                SafetyState.toggle_weekend_pause,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _number_row(
                "timer",
                "Draft cooldown",
                "Minimum wait between drafting new applications for the same role type.",
                SafetyState.draft_cooldown_minutes,
                SafetyState.set_draft_cooldown,
                "minutes",
                "0",
                "180",
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _number_row(
                "hourglass",
                "Same-company cooldown",
                "Wait between drafting multiple roles at the same company.",
                SafetyState.same_company_cooldown_hours,
                SafetyState.set_same_company_cooldown,
                "hours",
                "0",
                "168",
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _blocked_row(action: BlockedAction) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(action["icon"], class_name="h-4 w-4 text-rose-600"),
            class_name="h-8 w-8 rounded-md bg-rose-50 border border-rose-100 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    action["title"],
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.span(
                    rx.icon("lock", class_name="h-2.5 w-2.5"),
                    "Blocked by design",
                    class_name="inline-flex items-center gap-1 text-[10px] font-semibold px-1.5 py-0.5 rounded bg-rose-50 text-rose-700 border border-rose-100",
                ),
                class_name="flex items-center gap-2 flex-wrap",
            ),
            rx.el.p(
                action["detail"],
                class_name="text-xs text-gray-700 mt-1 leading-relaxed",
            ),
            rx.el.p(
                action["rationale"],
                class_name="text-[11px] text-gray-500 mt-1 leading-relaxed italic",
            ),
            class_name="flex-1 min-w-0",
        ),
        class_name="flex items-start gap-3 py-3 border-b border-gray-100 last:border-b-0",
    )


def _blocked_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Blocked by design",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Things the assistant will never do — no toggle, no override, no exception.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(SafetyState.blocked_actions, _blocked_row),
            class_name="px-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("shield-off", class_name="h-3.5 w-3.5"),
                "Try enable auto-apply",
                on_click=SafetyState.try_enable_auto_apply,
                class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-500 hover:bg-gray-50",
                type="button",
            ),
            rx.el.button(
                rx.icon("shield-off", class_name="h-3.5 w-3.5"),
                "Try enable auto-outreach",
                on_click=SafetyState.try_enable_auto_outreach,
                class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-500 hover:bg-gray-50",
                type="button",
            ),
            rx.el.button(
                rx.icon("shield-off", class_name="h-3.5 w-3.5"),
                "Try enable auto-login",
                on_click=SafetyState.try_enable_auto_login,
                class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-500 hover:bg-gray-50",
                type="button",
            ),
            class_name="flex items-center gap-2 px-4 py-3 border-t border-gray-100 bg-gray-50/50 rounded-b-lg flex-wrap",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _event_row(ev: SafetyEvent) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(ev["icon"], class_name="h-3.5 w-3.5"),
            class_name="h-7 w-7 rounded-full bg-amber-50 text-amber-700 flex items-center justify-center border border-amber-100 shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                ev["title"],
                class_name="text-sm font-medium text-gray-900 leading-snug",
            ),
            rx.el.p(
                ev["detail"],
                class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
            ),
            rx.el.div(
                rx.el.span(ev["time"], class_name="text-[11px] text-gray-400"),
                rx.el.span("·", class_name="text-[11px] text-gray-300"),
                rx.el.span(
                    ev["rule"],
                    class_name="text-[11px] font-medium text-amber-700 bg-amber-50 border border-amber-100 rounded px-1.5 py-0.5",
                ),
                class_name="flex items-center gap-1.5 mt-1.5 flex-wrap",
            ),
            class_name="flex-1 min-w-0",
        ),
        class_name="flex items-start gap-3 py-3 border-b border-gray-100 last:border-b-0",
    )


def _recent_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Recent safety enforcements",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Every rule that fired, so you can trust the assistant is holding the line.",
                    class_name="text-xs text-gray-500 mt-0.5",
                ),
            ),
            rx.el.a(
                "View activity log",
                href="/activity",
                class_name="text-xs font-medium text-blue-600 hover:text-blue-700",
            ),
            class_name="flex items-center justify-between gap-3 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.foreach(SafetyState.recent_events, _event_row),
            class_name="px-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _footer_actions() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("info", class_name="h-3.5 w-3.5 text-blue-600 shrink-0"),
            rx.el.p(
                "Rules apply immediately. Existing drafts are re-checked against the new limits.",
                class_name="text-[11px] text-gray-600 leading-relaxed",
            ),
            class_name="flex items-center gap-2 flex-1 min-w-0",
        ),
        rx.el.button(
            rx.icon("rotate-ccw", class_name="h-3.5 w-3.5"),
            "Restore defaults",
            on_click=SafetyState.reset_defaults,
            class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
            type="button",
        ),
        rx.el.button(
            rx.icon("check", class_name="h-3.5 w-3.5"),
            "Save rules",
            on_click=SafetyState.save_rules,
            class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700",
            type="button",
        ),
        class_name="flex items-center gap-3 bg-white border border-gray-200 rounded-lg p-3 flex-wrap",
    )


def safety_page() -> rx.Component:
    return shell(
        "Safety & rules",
        "The rules the assistant enforces on your behalf — no unsupervised applying, no recruiter spam, no bypassing humans.",
        "safety",
        _header_banner(),
        _pledge_card(),
        rx.el.div(
            rx.el.div(
                _approval_card(),
                _pacing_card(),
                _recruiter_card(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            rx.el.div(
                _quiet_hours_card(),
                _blocked_card(),
                _recent_card(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-2 gap-4",
        ),
        _footer_actions(),
    )
