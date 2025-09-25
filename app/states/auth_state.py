import reflex as rx
from reflex_google_auth import GoogleAuthState


class AuthState(GoogleAuthState):
    """The authentication state for the app."""

    @rx.var
    def is_logged_in(self) -> bool:
        return self.token_is_valid

    @rx.var
    def user_name(self) -> str:
        if self.token_is_valid:
            return self.tokeninfo.get("name", "User")
        return ""

    @rx.event
    def on_load(self):
        pass