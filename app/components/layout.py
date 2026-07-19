import reflex as rx
from app.components.sidebar import sidebar
from app.components.topbar import topbar


def shell(
    title: str, subtitle: str, active: str, *content: rx.Component
) -> rx.Component:
    return rx.el.div(
        sidebar(active=active),
        rx.el.div(
            topbar(title, subtitle),
            rx.el.main(
                *content,
                class_name="px-6 py-6 flex flex-col gap-6",
            ),
            class_name="flex-1 min-w-0 bg-gray-50 min-h-screen",
        ),
        class_name="flex min-h-screen w-full bg-gray-50 font-['Inter'] text-gray-900 antialiased",
    )
