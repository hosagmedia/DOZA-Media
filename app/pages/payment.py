import reflex as rx
from app.states.payment_state import PaymentState
from app.components.navbar import navbar
from app.components.footer import footer


def pricing_card(
    name: str, price: str, features: list[str], is_selected: rx.Var[bool]
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(name, class_name="text-2xl font-bold text-white"),
            rx.el.p(
                rx.el.span(f"R{price}", class_name="text-4xl font-bold text-white"),
                rx.el.span("/month", class_name="text-gray-400"),
                class_name="mt-4",
            ),
            class_name="p-6",
        ),
        rx.el.div(
            rx.foreach(
                features,
                lambda feature: rx.el.div(
                    rx.icon("square_check", class_name="text-green-400"),
                    rx.el.span(feature, class_name="text-gray-300"),
                    class_name="flex items-center gap-2",
                ),
            ),
            class_name="p-6 space-y-4",
        ),
        rx.el.div(
            rx.el.button(
                "Choose Plan",
                on_click=lambda: PaymentState.select_plan(name),
                class_name=rx.cond(
                    is_selected,
                    "w-full bg-green-600 text-white px-6 py-3 rounded-lg font-semibold",
                    "w-full bg-slate-700 text-white px-6 py-3 rounded-lg font-semibold hover:bg-slate-600",
                ),
            ),
            class_name="p-6",
        ),
        class_name=rx.cond(
            is_selected,
            "bg-slate-800 rounded-xl shadow-lg border-2 border-green-600 transform scale-105",
            "bg-slate-800 rounded-xl shadow-md border border-slate-700",
        ),
    )


def payment_page() -> rx.Component:
    return rx.el.main(
        navbar(),
        rx.el.section(
            rx.el.div(
                rx.el.h1(
                    "Choose Your Plan",
                    class_name="text-4xl md:text-5xl font-bold text-white text-center mb-4",
                ),
                rx.el.p(
                    "Affordable pricing for businesses in Namibia and South Africa.",
                    class_name="text-lg md:text-xl text-gray-300 text-center max-w-2xl mx-auto mb-12",
                ),
                rx.el.div(
                    pricing_card(
                        "Basic",
                        "299",
                        [
                            "Up to 1000 contacts",
                            "Basic Review Analytics",
                            "Email Support",
                        ],
                        PaymentState.selected_plan == "Basic",
                    ),
                    pricing_card(
                        "Pro",
                        "799",
                        [
                            "Up to 5000 contacts",
                            "Advanced Analytics",
                            "Priority Support",
                            "Competitor Tracking",
                        ],
                        PaymentState.selected_plan == "Pro",
                    ),
                    pricing_card(
                        "Enterprise",
                        "1,499",
                        [
                            "Unlimited contacts",
                            "Full Analytics Suite",
                            "Dedicated Account Manager",
                            "API Access",
                        ],
                        PaymentState.selected_plan == "Enterprise",
                    ),
                    class_name="grid md:grid-cols-2 lg:grid-cols-3 gap-8 max-w-6xl mx-auto",
                ),
                rx.el.div(
                    rx.el.button(
                        "Proceed to Payment",
                        class_name="bg-green-600 text-white px-10 py-4 rounded-lg hover:bg-green-700 transition-colors flex items-center font-semibold text-lg mx-auto mt-12",
                    ),
                    class_name="text-center",
                ),
                class_name="container mx-auto px-4 py-20 md:py-28",
            ),
            class_name="bg-slate-900",
        ),
        footer(),
        class_name="font-['Inter'] bg-slate-900",
    )