import reflex as rx


def stat_card(
    title: str, value: rx.Var, icon: str, sub_value: rx.Var | None = None
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(title, class_name="text-sm font-medium text-gray-400"),
            rx.icon(icon, class_name="h-6 w-6 text-gray-500"),
            class_name="flex items-center justify-between",
        ),
        rx.el.div(
            rx.el.p(value, class_name="text-3xl font-bold text-white"),
            rx.cond(
                sub_value,
                rx.el.p(sub_value, class_name="text-sm text-gray-400 mt-1"),
                rx.el.div(),
            ),
            class_name="mt-2",
        ),
        class_name="bg-slate-800 p-6 rounded-lg border border-slate-700",
    )