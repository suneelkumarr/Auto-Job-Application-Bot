import reflex as rx


def _nav_link(
    icon: str, label: str, href: str, active: bool = False, badge: str = ""
) -> rx.Component:
    base = "flex items-center gap-2.5 px-2.5 py-1.5 rounded-md text-sm font-medium transition-colors"
    active_cls = f"{base} bg-blue-50 text-blue-700"
    idle_cls = f"{base} text-gray-600 hover:bg-gray-100 hover:text-gray-900"
    return rx.el.a(
        rx.icon(icon, class_name="h-4 w-4 shrink-0"),
        rx.el.span(label, class_name="flex-1"),
        rx.cond(
            badge != "",
            rx.el.span(
                badge,
                class_name="text-[10px] font-semibold px-1.5 py-0.5 rounded bg-blue-100 text-blue-700",
            ),
            rx.fragment(),
        ),
        href=href,
        class_name=active_cls if active else idle_cls,
    )


def _section_label(text: str) -> rx.Component:
    return rx.el.p(
        text,
        class_name="px-2.5 pt-5 pb-1.5 text-[11px] font-semibold uppercase tracking-wider text-gray-400",
    )


def sidebar(active: str = "dashboard") -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "briefcase-business", class_name="h-4 w-4 text-white"
                    ),
                    class_name="h-7 w-7 rounded-md bg-blue-600 flex items-center justify-center",
                ),
                rx.el.div(
                    rx.el.p(
                        "Applyr",
                        class_name="text-sm font-semibold text-gray-900 leading-tight",
                    ),
                    rx.el.p(
                        "Job assistant",
                        class_name="text-[11px] text-gray-500 leading-tight",
                    ),
                ),
                class_name="flex items-center gap-2.5 px-2.5 py-3",
            ),
            class_name="border-b border-gray-200",
        ),
        rx.el.nav(
            _section_label("Workspace"),
            _nav_link(
                "layout-dashboard", "Dashboard", "/", active == "dashboard"
            ),
            _nav_link(
                "compass",
                "Discover jobs",
                "/discover",
                active == "discover",
                badge="12",
            ),
            _nav_link(
                "file-pen-line",
                "Tailor drafts",
                "/tailor",
                active == "tailor",
                badge="4",
            ),
            _nav_link(
                "send",
                "Application pipeline",
                "/pipeline",
                active == "pipeline",
            ),
            _nav_link(
                "message-square",
                "Recruiter outreach",
                "/outreach",
                active == "outreach",
            ),
            _section_label("Insights"),
            _nav_link(
                "chart-line", "Analytics", "/analytics", active == "analytics"
            ),
            _nav_link(
                "history", "Activity log", "/activity", active == "activity"
            ),
            _section_label("Setup"),
            _nav_link(
                "user", "Profile & resume", "/profile", active == "profile"
            ),
            _nav_link("plug", "Job sources", "/sources", active == "sources"),
            _nav_link(
                "shield-check", "Safety & rules", "/safety", active == "safety"
            ),
            _nav_link(
                "settings", "Settings", "/settings", active == "settings"
            ),
            class_name="flex flex-col gap-0.5 px-2 py-2 flex-1 overflow-y-auto",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.img(
                    src="https://api.dicebear.com/9.x/notionists/svg?seed=applyr",
                    class_name="h-8 w-8 rounded-full bg-gray-100",
                ),
                rx.el.div(
                    rx.el.p(
                        "Alex Morgan",
                        class_name="text-sm font-medium text-gray-900 leading-tight",
                    ),
                    rx.el.p(
                        "alex@applyr.dev",
                        class_name="text-[11px] text-gray-500 leading-tight",
                    ),
                    class_name="flex-1 min-w-0",
                ),
                rx.icon(
                    "chevrons-up-down", class_name="h-3.5 w-3.5 text-gray-400"
                ),
                class_name="flex items-center gap-2 px-2 py-2 rounded-md hover:bg-gray-100 cursor-pointer",
            ),
            class_name="border-t border-gray-200 p-2",
        ),
        class_name="w-60 shrink-0 h-screen sticky top-0 bg-white border-r border-gray-200 flex flex-col",
    )
