import reflex as rx
from app.components.sidebar import sidebar
from app.states.auth_state import AuthState
from app.components.credential_modal import credential_modal


def layout(content: rx.Component, require_auth: bool = True) -> rx.Component:
    """Main layout component that wraps pages."""
    access_condition = rx.cond(require_auth, AuthState.is_authenticated, True)
    return rx.el.div(
        credential_modal(),
        rx.cond(AuthState.is_authenticated, sidebar(), rx.fragment()),
        rx.el.main(
            rx.cond(
                access_condition,
                content,
                rx.el.div(
                    rx.el.h1("Access Denied"),
                    rx.el.p("Please log in to view this page."),
                    rx.el.a(
                        "Go to Login",
                        href="/",
                        class_name="text-blue-600 hover:underline mt-4 block",
                    ),
                    class_name="flex flex-col items-center justify-center h-full",
                ),
            ),
            class_name=rx.cond(
                AuthState.is_authenticated,
                "flex-1 ml-0 md:ml-64 min-h-screen bg-gray-50 p-4 md:p-8 transition-all duration-300",
                "flex-1 min-h-screen bg-gray-50 p-4 md:p-8 transition-all duration-300",
            ),
        ),
        class_name="flex min-h-screen font-['Inter']",
    )