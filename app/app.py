import reflex as rx
from app.pages.dashboard import dashboard_page, placeholder_page
from app.pages.tailor import tailor_page
from app.pages.pipeline import pipeline_page
from app.pages.outreach import outreach_page
from app.pages.analytics import analytics_page
from app.pages.activity import activity_page


def index() -> rx.Component:
    return dashboard_page()


def discover() -> rx.Component:
    return placeholder_page(
        "Discover jobs",
        "Browse and filter roles the assistant has surfaced.",
        "compass",
        "discover",
    )


def tailor() -> rx.Component:
    return tailor_page()


def pipeline() -> rx.Component:
    return pipeline_page()


def outreach() -> rx.Component:
    return outreach_page()


def analytics() -> rx.Component:
    return analytics_page()


def activity() -> rx.Component:
    return activity_page()


def profile() -> rx.Component:
    return placeholder_page(
        "Profile & resume",
        "Your base resume, experience, and preferences.",
        "user",
        "profile",
    )


def sources() -> rx.Component:
    return placeholder_page(
        "Job sources",
        "Connect the boards and company sites to watch.",
        "plug",
        "sources",
    )


def safety() -> rx.Component:
    return placeholder_page(
        "Safety & rules",
        "Approval rules, pacing, and recruiter etiquette.",
        "shield-check",
        "safety",
    )


def settings() -> rx.Component:
    return placeholder_page(
        "Settings",
        "Account, notifications, and preferences.",
        "settings",
        "settings",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")
app.add_page(discover, route="/discover")
app.add_page(tailor, route="/tailor")
app.add_page(pipeline, route="/pipeline")
app.add_page(outreach, route="/outreach")
app.add_page(analytics, route="/analytics")
app.add_page(activity, route="/activity")
app.add_page(profile, route="/profile")
app.add_page(sources, route="/sources")
app.add_page(safety, route="/safety")
app.add_page(settings, route="/settings")
