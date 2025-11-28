import reflex as rx
from app.states.auth_state import AuthState


class SetupProfileState(rx.State):
    username: str = ""
    full_name: str = ""
    password: str = ""
    confirm_password: str = ""
    error_message: str = ""

    @rx.event
    async def on_load(self):
        auth_state = await self.get_state(AuthState)
        if auth_state.user:
            self.username = auth_state.user.username
            self.full_name = auth_state.user.full_name

    @rx.event
    def set_username(self, val: str):
        self.username = val

    @rx.event
    def set_full_name(self, val: str):
        self.full_name = val

    @rx.event
    def set_password(self, val: str):
        self.password = val

    @rx.event
    def set_confirm_password(self, val: str):
        self.confirm_password = val

    @rx.event
    async def submit_profile(self):
        if self.password != self.confirm_password:
            self.error_message = "Passwords do not match."
            return
        if len(self.password) < 6:
            self.error_message = "Password must be at least 6 characters."
            return
        auth_state = await self.get_state(AuthState)
        return auth_state.complete_profile(self.username, self.full_name, self.password)


def setup_profile_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Complete Your Profile",
                    class_name="text-2xl font-bold text-gray-900",
                ),
                rx.el.p(
                    "Please update your details and set a secure password to continue.",
                    class_name="mt-2 text-sm text-gray-600",
                ),
                class_name="text-center mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "Full Name",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        placeholder="Your Full Name",
                        on_change=SetupProfileState.set_full_name,
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none",
                        default_value=SetupProfileState.full_name,
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Username",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        placeholder="Username",
                        on_change=SetupProfileState.set_username,
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none",
                        default_value=SetupProfileState.username,
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "New Password",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        type="password",
                        placeholder="••••••••",
                        on_change=SetupProfileState.set_password,
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Confirm Password",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.input(
                        type="password",
                        placeholder="••••••••",
                        on_change=SetupProfileState.set_confirm_password,
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none",
                    ),
                    class_name="mb-6",
                ),
                rx.cond(
                    SetupProfileState.error_message != "",
                    rx.el.div(
                        rx.icon("badge_alert", class_name="w-4 h-4 mr-2"),
                        rx.el.span(SetupProfileState.error_message),
                        class_name="flex items-center text-sm text-red-600 bg-red-50 p-3 rounded-lg mb-6",
                    ),
                ),
                rx.el.button(
                    "Save & Continue",
                    on_click=SetupProfileState.submit_profile,
                    class_name="w-full bg-indigo-600 text-white font-semibold py-2.5 rounded-lg hover:bg-indigo-700 transition-all",
                ),
            ),
            class_name="bg-white p-8 rounded-2xl shadow-xl w-full max-w-md border border-gray-100",
        ),
        class_name="min-h-screen bg-gray-50 flex items-center justify-center p-4 font-['Inter']",
    )