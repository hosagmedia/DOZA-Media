import reflex as rx
from app.states.dashboard_state import DashboardState


def review_activity_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "New Reviews Trend", class_name="text-lg font-semibold text-white mb-4"
        ),
        rx.recharts.line_chart(
            rx.recharts.graphing_tooltip(
                cursor=False, content_style={"background": "#1e293b"}
            ),
            rx.recharts.x_axis(
                data_key="month", axis_line=False, tick_line=False, stroke="#94a3b8"
            ),
            rx.recharts.y_axis(
                axis_line=False, tick_line=False, allow_decimals=False, stroke="#94a3b8"
            ),
            rx.recharts.line(data_key="reviews", type_="monotone", stroke="#22c55e"),
            data=DashboardState.review_activity,
            height=300,
        ),
        class_name="bg-slate-800 p-6 rounded-lg border border-slate-700",
    )