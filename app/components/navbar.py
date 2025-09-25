import reflex as rx
from app.states.auth_state import AuthState


def navbar() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.a(
                rx.el.h2(
                    rx.el.span("DOZA ", class_name="text-green-500"),
                    rx.el.span("Media", class_name="text-white"),
                    class_name="text-2xl font-bold",
                ),
                href="/",
            ),
            rx.cond(
                AuthState.is_logged_in,
                rx.el.div(
                    rx.el.a(
                        rx.el.button(
                            "Dashboard",
                            class_name="bg-slate-800 text-gray-200 px-4 py-2 rounded-lg hover:bg-slate-700 font-medium",
                        ),
                        href="/dashboard",
                    ),
                    rx.el.a(
                        rx.el.button(
                            "Competitors",
                            class_name="bg-slate-800 text-gray-200 px-4 py-2 rounded-lg hover:bg-slate-700 font-medium",
                        ),
                        href="/competitors",
                    ),
                    rx.el.button(
                        "Log Out",
                        on_click=AuthState.logout,
                        class_name="bg-red-500 text-white px-4 py-2 rounded-lg hover:bg-red-600 font-medium",
                    ),
                    class_name="flex items-center gap-4",
                ),
                rx.el.a(
                    rx.el.button(
                        "Get Started",
                        class_name="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 font-medium",
                    ),
                    href="/get-started",
                ),
            ),
            class_name="container mx-auto flex items-center justify-between p-4",
        ),
        class_name="bg-slate-900 border-b border-slate-700 sticky top-0 z-50",
    )