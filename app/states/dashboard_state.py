import reflex as rx


class DashboardState(rx.State):
    """State for the dashboard page."""

    avg_rating: float = 4.8
    total_reviews: int = 1256
    rating_distribution: list[dict[str, int | str]] = [
        {"name": "5 Stars", "count": 980},
        {"name": "4 Stars", "count": 160},
        {"name": "3 Stars", "count": 45},
        {"name": "2 Stars", "count": 21},
        {"name": "1 Star", "count": 50},
    ]
    review_activity: list[dict[str, str | int]] = [
        {"month": "Jan", "reviews": 80},
        {"month": "Feb", "reviews": 110},
        {"month": "Mar", "reviews": 95},
        {"month": "Apr", "reviews": 140},
        {"month": "May", "reviews": 130},
        {"month": "Jun", "reviews": 160},
    ]
    response_rate: int = 92
    avg_response_time: str = "2.5 hours"
    profile_views: int = 12400
    search_queries: int = 8900
    website_clicks: int = 1500
    date_range: str = "last_30_days"
    location_filter: str = "all"

    def export_data(self):
        return rx.toast("Exporting data... (Not implemented yet)")