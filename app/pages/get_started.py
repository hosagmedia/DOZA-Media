import reflex as rx
from reflex_google_auth import google_login, google_oauth_provider


def get_started() -> rx.Component:
    return google_oauth_provider(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Get Started with DOZA Media",
                    class_name="text-3xl font-bold text-white mb-4 text-center",
                ),
                rx.el.p(
                    "Sign in with your Google Business Account to start boosting your reviews.",
                    class_name="text-gray-300 mb-8 text-center",
                ),
                rx.el.div(
                    google_login(redirect_uri="/payment"),
                    class_name="flex justify-center",
                ),
                class_name="bg-slate-800 p-8 rounded-lg shadow-md border border-slate-700 max-w-md mx-auto",
            ),
            class_name="font-['Inter'] flex items-center justify-center min-h-screen bg-slate-900",
        )
    )