import reflex as rx
from app.components.layout import shell
from app.states.settings_state import SettingsState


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


def _toggle_row(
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


def _label(text: str) -> rx.Component:
    return rx.el.label(
        text,
        class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500",
    )


def _field(
    label: str, value: rx.Var, on_change, type_: str = "text"
) -> rx.Component:
    return rx.el.div(
        _label(label),
        rx.el.input(
            default_value=value,
            on_change=on_change.debounce(400),
            type=type_,
            class_name="w-full h-9 px-3 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white mt-1",
        ),
        class_name="flex flex-col",
    )


def _select(
    label: str, value: rx.Var, on_change, options: list[tuple[str, str]]
) -> rx.Component:
    return rx.el.div(
        _label(label),
        rx.el.div(
            rx.el.select(
                *[rx.el.option(o[0], value=o[1]) for o in options],
                value=value,
                on_change=on_change,
                class_name="w-full h-9 pl-3 pr-8 rounded-md border border-gray-200 bg-white text-sm text-gray-900 appearance-none cursor-pointer focus:border-blue-500 outline-hidden",
            ),
            rx.icon(
                "chevron-down",
                class_name="h-3.5 w-3.5 text-gray-400 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none",
            ),
            class_name="relative mt-1",
        ),
        class_name="flex flex-col",
    )


def _account_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Account", class_name="text-sm font-semibold text-gray-900"
            ),
            rx.el.p(
                "Basic profile the assistant uses when addressing you and rendering exports.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.img(
                    src=f"https://api.dicebear.com/9.x/notionists/svg?seed={SettingsState.avatar_seed}",
                    class_name="h-14 w-14 rounded-full bg-gray-100 border border-gray-200 shrink-0",
                ),
                rx.el.div(
                    _label("Avatar seed"),
                    rx.el.input(
                        default_value=SettingsState.avatar_seed,
                        on_change=SettingsState.set_avatar_seed.debounce(400),
                        class_name="w-full h-9 px-3 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white mt-1",
                    ),
                    rx.el.p(
                        "Type any seed to regenerate your avatar.",
                        class_name="text-[11px] text-gray-500 mt-1",
                    ),
                    class_name="flex-1 min-w-0",
                ),
                class_name="flex items-center gap-3 pb-4 border-b border-gray-100",
            ),
            rx.el.div(
                _field(
                    "Display name",
                    SettingsState.display_name,
                    SettingsState.set_display_name,
                ),
                _field(
                    "Email",
                    SettingsState.email,
                    SettingsState.set_email,
                    type_="email",
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-3 mt-4",
            ),
            rx.el.div(
                _select(
                    "Timezone",
                    SettingsState.timezone,
                    SettingsState.set_timezone,
                    [
                        (
                            "Pacific (America/Los_Angeles)",
                            "America/Los_Angeles",
                        ),
                        ("Mountain (America/Denver)", "America/Denver"),
                        ("Central (America/Chicago)", "America/Chicago"),
                        ("Eastern (America/New_York)", "America/New_York"),
                        ("London (Europe/London)", "Europe/London"),
                        ("Berlin (Europe/Berlin)", "Europe/Berlin"),
                    ],
                ),
                _select(
                    "Language",
                    SettingsState.language,
                    SettingsState.set_language,
                    [
                        ("English (US)", "en-US"),
                        ("English (UK)", "en-GB"),
                        ("Español", "es"),
                        ("Deutsch", "de"),
                        ("Français", "fr"),
                    ],
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-3 mt-3",
            ),
            class_name="p-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("log-out", class_name="h-3.5 w-3.5"),
                "Sign out",
                on_click=SettingsState.sign_out,
                class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                type="button",
            ),
            class_name="px-4 py-3 border-t border-gray-100 bg-gray-50/50 rounded-b-lg",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _notifications_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Notifications",
                class_name="text-sm font-semibold text-gray-900",
            ),
            rx.el.p(
                "Choose what you want to hear about — and where.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _toggle_row(
                "compass",
                "New high-match jobs",
                "Get notified when the assistant surfaces a role above 85% match.",
                SettingsState.notify_new_matches,
                SettingsState.toggle_notify_matches,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "file-pen-line",
                "Drafts ready for review",
                "Ping when tailored resumes and cover letters are waiting on you.",
                SettingsState.notify_drafts_ready,
                SettingsState.toggle_notify_drafts,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "message-square-reply",
                "Recruiter replies",
                "Notify when someone replies in a thread the assistant is tracking.",
                SettingsState.notify_recruiter_replies,
                SettingsState.toggle_notify_replies,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "trending-up",
                "Application status changes",
                "Interviews scheduled, offers received, rejections logged.",
                SettingsState.notify_status_changes,
                SettingsState.toggle_notify_status,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "shield-check",
                "Safety enforcements",
                "Tell you when a safety rule prevented an action on your behalf.",
                SettingsState.notify_safety_blocks,
                SettingsState.toggle_notify_safety,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "newspaper",
                "Weekly digest",
                "Sunday-evening summary of what the assistant did and what needs you.",
                SettingsState.notify_weekly_digest,
                SettingsState.toggle_notify_digest,
            ),
            class_name="px-4 divide-y divide-gray-100",
        ),
        rx.el.div(
            rx.el.p(
                "Channels",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500 mb-2",
            ),
            _toggle_row(
                "mail",
                "Email",
                f"Sent to {SettingsState.email}.",
                SettingsState.notify_channel_email,
                SettingsState.toggle_channel_email,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "bell",
                "Push notifications",
                "Delivered to your phone if you've installed the Applyr mobile app.",
                SettingsState.notify_channel_push,
                SettingsState.toggle_channel_push,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "monitor",
                "Desktop",
                "Native browser notifications while Applyr is open.",
                SettingsState.notify_channel_desktop,
                SettingsState.toggle_channel_desktop,
            ),
            class_name="px-4 py-3 border-t border-gray-100 divide-y divide-gray-100",
        ),
        rx.el.div(
            rx.el.p(
                "Digest schedule",
                class_name="text-[11px] font-semibold uppercase tracking-wider text-gray-500 mb-2",
            ),
            rx.el.div(
                _select(
                    "Day",
                    SettingsState.digest_day,
                    SettingsState.set_digest_day,
                    [
                        ("Sunday", "sunday"),
                        ("Monday", "monday"),
                        ("Tuesday", "tuesday"),
                        ("Wednesday", "wednesday"),
                        ("Thursday", "thursday"),
                        ("Friday", "friday"),
                        ("Saturday", "saturday"),
                    ],
                ),
                rx.el.div(
                    _label("Time"),
                    rx.el.input(
                        type="time",
                        default_value=SettingsState.digest_time,
                        on_change=SettingsState.set_digest_time.debounce(400),
                        class_name="w-full h-9 px-3 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white mt-1",
                    ),
                    class_name="flex flex-col",
                ),
                class_name="grid grid-cols-2 gap-3",
            ),
            class_name="px-4 py-3 border-t border-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _workspace_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Workspace", class_name="text-sm font-semibold text-gray-900"
            ),
            rx.el.p(
                "How the app looks and behaves for you.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                _select(
                    "Theme",
                    SettingsState.theme,
                    SettingsState.set_theme,
                    [("Light", "light"), ("Match system", "system")],
                ),
                _select(
                    "Density",
                    SettingsState.density,
                    SettingsState.set_density,
                    [("Comfortable", "comfortable"), ("Compact", "compact")],
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-3",
            ),
            rx.el.div(
                _select(
                    "Default landing page",
                    SettingsState.default_landing,
                    SettingsState.set_default_landing,
                    [
                        ("Dashboard", "/"),
                        ("Discover jobs", "/discover"),
                        ("Application pipeline", "/pipeline"),
                        ("Recruiter outreach", "/outreach"),
                        ("Analytics", "/analytics"),
                    ],
                ),
                class_name="mt-3",
            ),
            class_name="p-4",
        ),
        rx.el.div(
            _toggle_row(
                "panels-left-bottom",
                "Collapsed sidebar by default",
                "Start with a compact sidebar. Expand on hover.",
                SettingsState.sidebar_collapsed,
                SettingsState.toggle_sidebar_collapsed,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "target",
                "Show match scores in lists",
                "Percentage badges on every discovered role.",
                SettingsState.show_match_score,
                SettingsState.toggle_match_score,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "banknote",
                "Show salary ranges",
                "Include listed pay ranges on job cards and detail views.",
                SettingsState.show_salary,
                SettingsState.toggle_salary,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "globe",
                "Show source badges",
                "LinkedIn / Greenhouse / Lever labels on each job card.",
                SettingsState.show_source_badges,
                SettingsState.toggle_source_badges,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "keyboard",
                "Keyboard shortcuts",
                "Enable ⌘K search, J/K navigation, and quick actions.",
                SettingsState.keyboard_shortcuts,
                SettingsState.toggle_shortcuts,
            ),
            class_name="px-4 pb-3 divide-y divide-gray-100 border-t border-gray-100",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _privacy_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.icon("shield-check", class_name="h-4 w-4 text-blue-600"),
                class_name="h-7 w-7 rounded-md bg-blue-50 flex items-center justify-center",
            ),
            rx.el.div(
                rx.el.p(
                    "Privacy & local data",
                    class_name="text-sm font-semibold text-gray-900",
                ),
                rx.el.p(
                    "Your profile, drafts, applications, and preferences stay on your device.",
                    class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                ),
            ),
            class_name="flex items-center gap-2.5 px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            _toggle_row(
                "hard-drive",
                "Store all data locally",
                "Applyr never syncs your profile or applications to a server.",
                SettingsState.store_locally_only,
                SettingsState.toggle_local_only,
                locked=True,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "line-chart",
                "Anonymous usage analytics",
                "Share aggregated, anonymous usage metrics to help improve the assistant.",
                SettingsState.anonymous_analytics,
                SettingsState.toggle_analytics,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "bug",
                "Crash reporting",
                "Send crash reports when the app fails. No personal data included.",
                SettingsState.crash_reporting,
                SettingsState.toggle_crash_reports,
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "history", class_name="h-4 w-4 text-gray-500 mt-0.5"
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Activity retention",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "How long to keep activity log entries before automatic pruning.",
                            class_name="text-xs text-gray-500 mt-0.5",
                        ),
                        rx.el.div(
                            rx.el.input(
                                type="number",
                                default_value=SettingsState.retain_activity_days.to_string(),
                                on_change=SettingsState.set_retain_days.debounce(
                                    400
                                ),
                                min="7",
                                max="365",
                                class_name="w-20 h-8 px-2 text-sm rounded-md border border-gray-200 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 outline-hidden text-gray-900 bg-white",
                            ),
                            rx.el.span(
                                "days", class_name="text-xs text-gray-500"
                            ),
                            class_name="flex items-center gap-2 mt-2",
                        ),
                        class_name="flex-1",
                    ),
                    class_name="flex items-start gap-2.5",
                ),
                class_name="py-3",
            ),
            rx.el.div(class_name="border-t border-gray-100"),
            _toggle_row(
                "trash-2",
                "Auto-delete dismissed roles",
                "Roles you've dismissed are removed from local storage after 30 days.",
                SettingsState.auto_delete_dismissed,
                SettingsState.toggle_auto_delete_dismissed,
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
                    "Applyr never uploads your resume, applications, or drafts. Nothing here leaves your device unless you explicitly export it.",
                    class_name="text-[11px] text-gray-600 leading-relaxed",
                ),
                class_name="flex items-start gap-2 p-3 rounded-md bg-blue-50/60 border border-blue-100",
            ),
            class_name="px-4 pb-4 pt-1",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _danger_card() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.p(
                "Danger zone", class_name="text-sm font-semibold text-gray-900"
            ),
            rx.el.p(
                "Export or reset your Applyr data. Actions here are local and immediate.",
                class_name="text-xs text-gray-500 mt-0.5",
            ),
            class_name="px-4 py-3 border-b border-gray-200",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "download", class_name="h-4 w-4 text-gray-500 mt-0.5"
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Export your data",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "Download a JSON file with your profile, applications, drafts, and settings.",
                            class_name="text-xs text-gray-500 mt-0.5",
                        ),
                        class_name="flex-1",
                    ),
                    class_name="flex items-start gap-2.5 flex-1",
                ),
                rx.el.button(
                    "Export",
                    on_click=SettingsState.export_data,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                    type="button",
                ),
                class_name="flex items-center justify-between gap-3 py-3",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "rotate-ccw", class_name="h-4 w-4 text-amber-600 mt-0.5"
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Reset workspace preferences",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "Restore theme, notifications, and workspace defaults. Your profile, applications, and drafts are unchanged.",
                            class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                        ),
                        class_name="flex-1",
                    ),
                    class_name="flex items-start gap-2.5 flex-1",
                ),
                rx.el.button(
                    "Reset preferences",
                    on_click=SettingsState.open_reset_confirm,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-amber-200 bg-amber-50 text-sm font-medium text-amber-700 hover:bg-amber-100",
                    type="button",
                ),
                class_name="flex items-center justify-between gap-3 py-3 border-t border-gray-100",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "trash-2", class_name="h-4 w-4 text-rose-600 mt-0.5"
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Delete all local data",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        rx.el.p(
                            "Wipe every profile, application, draft, and setting stored on this device. This can't be undone.",
                            class_name="text-xs text-gray-500 mt-0.5 leading-relaxed",
                        ),
                        class_name="flex-1",
                    ),
                    class_name="flex items-start gap-2.5 flex-1",
                ),
                rx.el.button(
                    "Delete everything",
                    on_click=SettingsState.open_delete_confirm,
                    class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md border border-rose-200 bg-rose-50 text-sm font-medium text-rose-700 hover:bg-rose-100",
                    type="button",
                ),
                class_name="flex items-center justify-between gap-3 py-3 border-t border-gray-100",
            ),
            class_name="px-4",
        ),
        class_name="bg-white border border-gray-200 rounded-lg",
    )


def _confirm_dialog(
    open_var: rx.Var,
    icon: str,
    tone: str,
    title: str,
    body: str,
    action_label: str,
    on_confirm,
    on_cancel,
) -> rx.Component:
    tone_btn = {
        "amber": "inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-amber-600 text-white text-sm font-medium hover:bg-amber-700",
        "rose": "inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-rose-600 text-white text-sm font-medium hover:bg-rose-700",
    }[tone]
    tone_icon = {
        "amber": "h-9 w-9 rounded-md bg-amber-50 border border-amber-100 flex items-center justify-center shrink-0 text-amber-700",
        "rose": "h-9 w-9 rounded-md bg-rose-50 border border-rose-100 flex items-center justify-center shrink-0 text-rose-700",
    }[tone]
    return rx.cond(
        open_var,
        rx.el.div(
            rx.el.div(
                on_click=on_cancel,
                class_name="fixed inset-0 bg-black/40 z-40",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(icon, class_name="h-4 w-4"),
                        class_name=tone_icon,
                    ),
                    rx.el.div(
                        rx.el.p(
                            title,
                            class_name="text-sm font-semibold text-gray-900",
                        ),
                        rx.el.p(
                            body,
                            class_name="text-xs text-gray-600 mt-1 leading-relaxed",
                        ),
                        class_name="flex-1 min-w-0",
                    ),
                    class_name="flex items-start gap-3 p-4 border-b border-gray-100",
                ),
                rx.el.div(
                    rx.el.button(
                        "Cancel",
                        on_click=on_cancel,
                        class_name="inline-flex items-center h-8 px-3 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
                        type="button",
                    ),
                    rx.el.button(
                        rx.icon("check", class_name="h-3.5 w-3.5"),
                        action_label,
                        on_click=on_confirm,
                        class_name=tone_btn,
                        type="button",
                    ),
                    class_name="flex items-center justify-end gap-2 px-4 py-3 bg-gray-50/50 rounded-b-lg",
                ),
                class_name="fixed left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 w-[92vw] max-w-md bg-white border border-gray-200 rounded-lg z-50",
            ),
        ),
        rx.fragment(),
    )


def _footer_actions() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("info", class_name="h-3.5 w-3.5 text-blue-600 shrink-0"),
            rx.el.p(
                "Settings apply immediately. Nothing is uploaded — changes stay on this device.",
                class_name="text-[11px] text-gray-600 leading-relaxed",
            ),
            class_name="flex items-center gap-2 flex-1 min-w-0",
        ),
        rx.el.button(
            rx.icon("check", class_name="h-3.5 w-3.5"),
            "Save settings",
            on_click=SettingsState.save_settings,
            class_name="inline-flex items-center gap-1.5 h-8 px-3 rounded-md bg-blue-600 text-white text-sm font-medium hover:bg-blue-700",
            type="button",
        ),
        class_name="flex items-center gap-3 bg-white border border-gray-200 rounded-lg p-3 flex-wrap",
    )


def settings_page() -> rx.Component:
    return shell(
        "Settings",
        "Account, notifications, workspace, and privacy — configured on your terms.",
        "settings",
        rx.el.div(
            rx.el.div(
                _account_card(),
                _workspace_card(),
                _privacy_card(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            rx.el.div(
                _notifications_card(),
                _danger_card(),
                class_name="flex flex-col gap-4 min-w-0",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-2 gap-4",
        ),
        _footer_actions(),
        _confirm_dialog(
            SettingsState.confirm_reset_open,
            "rotate-ccw",
            "amber",
            "Reset workspace preferences?",
            "Theme, notifications, and workspace defaults will be restored. Your profile, applications, drafts, and safety rules will not be touched.",
            "Reset preferences",
            SettingsState.confirm_reset,
            SettingsState.close_reset_confirm,
        ),
        _confirm_dialog(
            SettingsState.confirm_delete_open,
            "trash-2",
            "rose",
            "Delete all local Applyr data?",
            "Every profile, application, draft, message, and setting stored on this device will be wiped. This action is immediate and cannot be undone.",
            "Delete everything",
            SettingsState.confirm_delete,
            SettingsState.close_delete_confirm,
        ),
    )
