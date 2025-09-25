import reflex as rx


class PaymentState(rx.State):
    selected_plan: str = "Pro"

    def select_plan(self, plan: str):
        self.selected_plan = plan