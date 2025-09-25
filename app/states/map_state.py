import reflex as rx
import reflex_enterprise as rxe
from reflex_enterprise.components.map.types import LatLng, latlng


class MapState(rx.State):
    center: LatLng = latlng(lat=-29.0, lng=24.0)
    zoom: float = 4.0
    competitors: list[dict] = [
        {"name": "Jozi Plumbers", "position": latlng(lat=-26.2041, lng=28.0473)},
        {"name": "Cape Town Pipes", "position": latlng(lat=-33.9249, lng=18.4241)},
        {"name": "Durban Drains", "position": latlng(lat=-29.8587, lng=31.0218)},
        {"name": "Windhoek Water Works", "position": latlng(lat=-22.5594, lng=17.0832)},
        {
            "name": "Pretoria Plumbing Pros",
            "position": latlng(lat=-25.7479, lng=28.2293),
        },
    ]