import reflex as rx
from app.components.layout import shell
from app.components.stat_cards import stat_cards
from app.components.job_feed import job_feed
from app.components.automation_panel import automation_panel
from app.components.activity_timeline import activity_timeline
from app.components.source_cards import source_cards
from app.components.review_banner import review_banner


def dashboard_page() -> rx.Component:
    return shell(
        "Dashboard",
        "Your job search assistant — discovers, drafts, and prepares applications for your approval.",
        "dashboard",
        review_banner(),
        stat_cards(),
        rx.el.div(
            rx.el.div(
                job_feed(),
                source_cards(),
                class_name="flex flex-col gap-6 min-w-0",
            ),
            rx.el.div(
                automation_panel(),
                activity_timeline(),
                class_name="flex flex-col gap-6 min-w-0",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-[minmax(0,1fr)_360px] gap-6",
        ),
        rx.el.div(
            rx.el.p(
                "Applyr is an assistant, not an auto-applier. It helps you apply thoughtfully — with tailored materials — while keeping humans (you and recruiters) in the loop.",
                class_name="text-[11px] text-gray-400 text-center",
            ),
            class_name="pt-2 pb-6",
        ),
    )


def placeholder_page(
    title: str, subtitle: str, icon: str, active: str
) -> rx.Component:
    return shell(
        title,
        subtitle,
        active,
        rx.el.div(
            rx.el.div(
                rx.icon(icon, class_name="h-5 w-5 text-blue-600"),
                class_name="h-10 w-10 rounded-md bg-blue-50 flex items-center justify-center mb-4",
            ),
            rx.el.h2(
                f"{title} coming next",
                class_name="text-lg font-semibold text-gray-900",
            ),
            rx.el.p(
                "This section is part of the assistant's planned workspace. The dashboard is live — this view is where you'll manage this area soon.",
                class_name="text-sm text-gray-500 mt-1 max-w-md",
            ),
            rx.el.a(
                rx.icon("arrow-left", class_name="h-3.5 w-3.5"),
                "Back to dashboard",
                href="/",
                class_name="inline-flex items-center gap-1.5 h-8 px-3 mt-5 rounded-md border border-gray-200 bg-white text-sm font-medium text-gray-700 hover:bg-gray-50",
            ),
            class_name="bg-white border border-gray-200 rounded-lg p-8",
        ),
    )
