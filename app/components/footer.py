import reflex as rx


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.p(
                "© 2024 DOZA Media. All rights reserved.",
                class_name="text-sm text-gray-400",
            ),
            class_name="container mx-auto p-4 text-center",
        ),
        class_name="bg-slate-900 border-t border-slate-700",
    )