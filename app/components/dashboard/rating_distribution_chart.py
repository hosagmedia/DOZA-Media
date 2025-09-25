import reflex as rx
from app.states.dashboard_state import DashboardState


def rating_distribution_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Rating Distribution", class_name="text-lg font-semibold text-white mb-4"
        ),
        rx.recharts.bar_chart(
            rx.recharts.graphing_tooltip(
                cursor=False, content_style={"background": "#1e293b"}
            ),
            rx.recharts.x_axis(
                data_key="name", axis_line=False, tick_line=False, stroke="#94a3b8"
            ),
            rx.recharts.y_axis(
                axis_line=False, tick_line=False, allow_decimals=False, stroke="#94a3b8"
            ),
            rx.recharts.bar(data_key="count", fill="#22c55e", radius=[4, 4, 0, 0]),
            data=DashboardState.rating_distribution,
            height=300,
        ),
        class_name="bg-slate-800 p-6 rounded-lg border border-slate-700",
    )