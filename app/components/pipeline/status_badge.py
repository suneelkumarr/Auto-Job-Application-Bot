import reflex as rx


def status_badge(status: rx.Var) -> rx.Component:
    return rx.match(
        status,
        (
            "draft",
            rx.el.span(
                rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-gray-400"),
                "Draft",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium px-2 py-0.5 rounded-full bg-gray-100 text-gray-700 border border-gray-200",
            ),
        ),
        (
            "needs_review",
            rx.el.span(
                rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-amber-500"),
                "Needs review",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium px-2 py-0.5 rounded-full bg-amber-50 text-amber-700 border border-amber-100",
            ),
        ),
        (
            "approved",
            rx.el.span(
                rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-blue-500"),
                "Approved",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium px-2 py-0.5 rounded-full bg-blue-50 text-blue-700 border border-blue-100",
            ),
        ),
        (
            "submitted",
            rx.el.span(
                rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-violet-500"),
                "Submitted",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium px-2 py-0.5 rounded-full bg-violet-50 text-violet-700 border border-violet-100",
            ),
        ),
        (
            "interview",
            rx.el.span(
                rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-indigo-500"),
                "Interview",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium px-2 py-0.5 rounded-full bg-indigo-50 text-indigo-700 border border-indigo-100",
            ),
        ),
        (
            "offer",
            rx.el.span(
                rx.el.span(
                    class_name="h-1.5 w-1.5 rounded-full bg-emerald-500"
                ),
                "Offer",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-100",
            ),
        ),
        (
            "rejected",
            rx.el.span(
                rx.el.span(class_name="h-1.5 w-1.5 rounded-full bg-rose-500"),
                "Rejected",
                class_name="inline-flex items-center gap-1.5 text-[11px] font-medium px-2 py-0.5 rounded-full bg-rose-50 text-rose-700 border border-rose-100",
            ),
        ),
        rx.el.span(
            status,
            class_name="inline-flex items-center gap-1.5 text-[11px] font-medium px-2 py-0.5 rounded-full bg-gray-100 text-gray-700 border border-gray-200",
        ),
    )
