import reflex as rx
import reflex_enterprise as rxe
from app.states.map_state import MapState
from app.components.navbar import navbar
from app.components.footer import footer
from reflex_google_auth import require_google_login


@require_google_login
def competitors_map_page() -> rx.Component:
    return rx.el.main(
        navbar(),
        rx.el.div(
            rx.el.h1("Competitor Map", class_name="text-3xl font-bold text-white mb-2"),
            rx.el.p(
                "Visualize plumbing businesses in your area.",
                class_name="text-gray-300 mb-8",
            ),
            rxe.map(
                rxe.map.tile_layer(
                    url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png",
                    attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>',
                ),
                rx.foreach(
                    MapState.competitors,
                    lambda competitor: rxe.map.marker(
                        rxe.map.popup(
                            rx.el.h3(competitor["name"], class_name="font-bold")
                        ),
                        position=competitor["position"],
                    ),
                ),
                id="competitor-map",
                center=MapState.center,
                zoom=MapState.zoom,
                height="70vh",
                width="100%",
                class_name="rounded-lg shadow-md border border-slate-700",
            ),
            class_name="container mx-auto p-4 md:p-8",
        ),
        footer(),
        class_name="font-['Inter'] bg-slate-900 min-h-screen",
    )