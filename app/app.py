import reflex as rx
from app.components.navbar import navbar
from app.components.footer import footer


def hero_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.h1(
                "Boost Your Google Reviews Effortlessly",
                class_name="text-4xl md:text-6xl font-bold text-white text-center mb-6",
            ),
            rx.el.p(
                "Turn your client list into a 5-star review engine. DOZA Media helps you send mass messages to gather more Google reviews and boost your online presence.",
                class_name="text-lg md:text-xl text-gray-300 text-center max-w-3xl mx-auto mb-10",
            ),
            rx.el.a(
                rx.el.button(
                    "Start Boosting Reviews Now",
                    rx.icon("arrow-right", class_name="ml-2"),
                    class_name="bg-green-600 text-white px-8 py-4 rounded-lg hover:bg-green-700 transition-colors flex items-center font-semibold text-lg mx-auto",
                ),
                href="/get-started",
            ),
            class_name="container mx-auto px-4 py-20 md:py-32",
        ),
        class_name="bg-slate-900",
    )


def features_section() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.h2(
                "Why Choose DOZA Media?",
                class_name="text-3xl md:text-4xl font-bold text-white text-center mb-12",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("cloud_upload", class_name="w-12 h-12 text-green-500 mb-4"),
                    rx.el.h3(
                        "Easy Client List Upload",
                        class_name="text-xl font-semibold text-white mb-2",
                    ),
                    rx.el.p(
                        "Quickly upload your client contacts with a simple CSV file.",
                        class_name="text-gray-300 text-center",
                    ),
                    class_name="flex flex-col items-center p-6 border border-slate-700 rounded-lg bg-slate-900",
                ),
                rx.el.div(
                    rx.icon(
                        "message-square", class_name="w-12 h-12 text-green-500 mb-4"
                    ),
                    rx.el.h3(
                        "Mass Messaging",
                        class_name="text-xl font-semibold text-white mb-2",
                    ),
                    rx.el.p(
                        "Send personalized messages to your entire client list in just a few clicks.",
                        class_name="text-gray-300 text-center",
                    ),
                    class_name="flex flex-col items-center p-6 border border-slate-700 rounded-lg bg-slate-900",
                ),
                rx.el.div(
                    rx.icon("star", class_name="w-12 h-12 text-green-500 mb-4"),
                    rx.el.h3(
                        "Boost Google Listings",
                        class_name="text-xl font-semibold text-white mb-2",
                    ),
                    rx.el.p(
                        "Increase your review count and improve your visibility on Google.",
                        class_name="text-gray-300 text-center",
                    ),
                    class_name="flex flex-col items-center p-6 border border-slate-700 rounded-lg bg-slate-900",
                ),
                class_name="grid md:grid-cols-3 gap-8 max-w-6xl mx-auto",
            ),
            class_name="container mx-auto px-4 py-20",
        ),
        class_name="bg-slate-800",
    )


def index() -> rx.Component:
    return rx.el.main(
        navbar(),
        hero_section(),
        features_section(),
        footer(),
        class_name="font-['Inter'] bg-slate-900",
    )


from app.states.dashboard_state import DashboardState
from app.states.auth_state import AuthState
from app.components.dashboard.stat_card import stat_card
from app.components.dashboard.rating_distribution_chart import rating_distribution_chart
from app.components.dashboard.review_activity_chart import review_activity_chart
from app.pages.get_started import get_started
from app.pages.payment import payment_page
from app.pages.competitors import competitors_map_page
from reflex_google_auth import require_google_login


def dashboard_example() -> rx.Component:
    return rx.el.main(
        navbar(),
        rx.el.div(
            rx.el.h1(
                "Reputation Dashboard - Example",
                class_name="text-3xl font-bold text-white mb-8",
            ),
            rx.el.p(
                "This is an example dashboard. Log in to see your own data.",
                class_name="text-gray-300 mb-8",
            ),
            rx.el.h2(
                "Overall Reputation Snapshot",
                class_name="text-xl font-semibold text-gray-200 mb-4",
            ),
            rx.el.div(
                stat_card(
                    "Average Rating", DashboardState.avg_rating.to_string(), "star"
                ),
                stat_card(
                    "Total Reviews",
                    DashboardState.total_reviews.to_string(),
                    "message-circle",
                ),
                rating_distribution_chart(),
                class_name="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8",
            ),
            rx.el.h2(
                "Review Activity & Trends",
                class_name="text-xl font-semibold text-gray-200 mb-4",
            ),
            rx.el.div(review_activity_chart(), class_name="mb-8"),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Customer Engagement",
                        class_name="text-xl font-semibold text-gray-200 mb-4",
                    ),
                    rx.el.div(
                        stat_card(
                            "Response Rate",
                            DashboardState.response_rate.to_string() + "%",
                            "percent",
                        ),
                        stat_card(
                            "Avg. Response Time",
                            DashboardState.avg_response_time,
                            "clock",
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 gap-6",
                    ),
                ),
                rx.el.div(
                    rx.el.h2(
                        "Profile Performance",
                        class_name="text-xl font-semibold text-gray-200 mb-4",
                    ),
                    rx.el.div(
                        stat_card(
                            "Profile Views",
                            DashboardState.profile_views.to_string(),
                            "eye",
                        ),
                        stat_card(
                            "Website Clicks",
                            DashboardState.website_clicks.to_string(),
                            "mouse_pointer_click",
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 gap-6",
                    ),
                ),
                class_name="grid lg:grid-cols-2 gap-8",
            ),
            class_name="container mx-auto p-4 md:p-8",
        ),
        footer(),
        class_name="font-['Inter'] bg-slate-900 min-h-screen",
    )


def dashboard_controls() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.label("Date Range:", class_name="font-medium text-gray-300"),
            rx.el.select(
                ["last_7_days", "last_30_days", "last_90_days", "all_time"],
                value=DashboardState.date_range,
                on_change=DashboardState.set_date_range,
                class_name="p-2 border border-slate-600 bg-slate-800 text-white rounded-md",
            ),
            class_name="flex items-center gap-2",
        ),
        rx.el.div(
            rx.el.label("Location:", class_name="font-medium text-gray-300"),
            rx.el.select(
                ["all", "Namibia", "South Africa"],
                value=DashboardState.location_filter,
                on_change=DashboardState.set_location_filter,
                class_name="p-2 border border-slate-600 bg-slate-800 text-white rounded-md",
            ),
            class_name="flex items-center gap-2",
        ),
        rx.el.button(
            rx.icon("download", class_name="mr-2"),
            "Export Data",
            on_click=DashboardState.export_data,
            class_name="bg-green-600 text-white px-4 py-2 rounded-lg hover:bg-green-700 font-medium flex items-center",
        ),
        class_name="flex flex-wrap items-center gap-4 mb-8",
    )


@require_google_login
def dashboard() -> rx.Component:
    return rx.el.main(
        navbar(),
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    f"Welcome, {AuthState.user_name}!",
                    class_name="text-3xl font-bold text-white",
                ),
                rx.el.p("Here's your reputation overview.", class_name="text-gray-300"),
                class_name="mb-8",
            ),
            dashboard_controls(),
            rx.el.h2(
                "Overall Reputation Snapshot",
                class_name="text-xl font-semibold text-gray-200 mb-4",
            ),
            rx.el.div(
                stat_card(
                    "Average Rating", DashboardState.avg_rating.to_string(), "star"
                ),
                stat_card(
                    "Total Reviews",
                    DashboardState.total_reviews.to_string(),
                    "message-circle",
                ),
                rating_distribution_chart(),
                class_name="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8",
            ),
            rx.el.h2(
                "Review Activity & Trends",
                class_name="text-xl font-semibold text-gray-200 mb-4",
            ),
            rx.el.div(review_activity_chart(), class_name="mb-8"),
            class_name="container mx-auto p-4 md:p-8",
        ),
        footer(),
        class_name="font-['Inter'] bg-slate-900 min-h-screen",
    )


import reflex_enterprise as rxe

app = rxe.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index)
app.add_page(dashboard_example, route="/dashboard-example")
app.add_page(get_started, route="/get-started")
app.add_page(payment_page, route="/payment")
app.add_page(competitors_map_page, route="/competitors")
app.add_page(dashboard, on_load=AuthState.on_load)