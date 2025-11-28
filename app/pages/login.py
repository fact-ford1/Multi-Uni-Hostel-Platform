import reflex as rx
from app.states.auth_state import AuthState


def login_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1("Welcome back", class_name="text-2xl font-bold text-gray-900"),
                rx.el.p(
                    "Enter your details to access your account",
                    class_name="mt-2 text-sm text-gray-600",
                ),
                class_name="text-center mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "Username",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        placeholder="Enter your username",
                        on_change=AuthState.set_login_username,
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all",
                        default_value=AuthState.login_username,
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Password",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        type="password",
                        placeholder="••••••••",
                        on_change=AuthState.set_login_password,
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all",
                        default_value=AuthState.login_password,
                    ),
                    class_name="mb-6",
                ),
                rx.cond(
                    AuthState.error_message != "",
                    rx.el.div(
                        rx.icon("badge_alert", class_name="w-4 h-4 mr-2"),
                        rx.el.span(AuthState.error_message),
                        class_name="flex items-center text-sm text-red-600 bg-red-50 p-3 rounded-lg mb-6",
                    ),
                ),
                rx.el.button(
                    "Sign In",
                    on_click=AuthState.handle_login,
                    class_name="w-full bg-indigo-600 text-white font-semibold py-2.5 rounded-lg hover:bg-indigo-700 focus:ring-4 focus:ring-indigo-500/20 transition-all",
                ),
                rx.el.div(
                    rx.el.p(
                        "Demo Accounts:",
                        class_name="text-xs font-semibold text-gray-500 mb-2",
                    ),
                    rx.el.div(
                        rx.el.span("Super Admin: admin / admin123", class_name="block"),
                        rx.el.span(
                            "Hostel Admin: hostel / hostel123", class_name="block"
                        ),
                        rx.el.span("Student: student / student123", class_name="block"),
                        class_name="text-xs text-gray-400 space-y-1",
                    ),
                    class_name="mt-8 p-4 bg-gray-50 rounded-lg border border-gray-100",
                ),
            ),
            class_name="bg-white p-8 rounded-2xl shadow-xl w-full max-w-md border border-gray-100",
        ),
        class_name="min-h-screen bg-gradient-to-br from-indigo-100 via-white to-purple-100 flex items-center justify-center p-4 font-['Inter']",
    )