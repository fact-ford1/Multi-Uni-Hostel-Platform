import reflex as rx
from app.components.layout import layout
from app.states.auth_state import AuthState


def profile_field(label: str, value: str, icon: str) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="block text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1",
        ),
        rx.el.div(
            rx.icon(icon, class_name="w-5 h-5 text-gray-400 mr-3"),
            rx.el.span(value, class_name="text-gray-900 font-medium"),
            class_name="flex items-center p-3 bg-gray-50 rounded-lg border border-gray-200",
        ),
        class_name="mb-6",
    )


def profile_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.h1(
                "User Profile", class_name="text-2xl font-bold text-gray-900 mb-8"
            ),
            rx.el.div(
                rx.el.div(
                    rx.image(
                        src=f"https://api.dicebear.com/9.x/initials/svg?seed={AuthState.user.username}",
                        class_name="w-32 h-32 rounded-full mb-4 shadow-md",
                    ),
                    rx.el.h2(
                        AuthState.user.full_name,
                        class_name="text-xl font-bold text-gray-900",
                    ),
                    rx.el.span(
                        AuthState.user.role.upper(),
                        class_name="px-3 py-1 mt-2 text-xs font-semibold text-indigo-600 bg-indigo-100 rounded-full",
                    ),
                    class_name="flex flex-col items-center p-8 border-r border-gray-200 w-full md:w-1/3",
                ),
                rx.el.div(
                    rx.el.h3(
                        "Personal Information",
                        class_name="text-lg font-semibold text-gray-800 mb-6",
                    ),
                    profile_field("Username", AuthState.user.username, "user"),
                    profile_field("Email Address", AuthState.user.email, "mail"),
                    profile_field("Role", AuthState.user.role, "shield"),
                    rx.el.div(
                        rx.el.button(
                            "Edit Profile",
                            class_name="px-4 py-2 bg-white border border-gray-300 text-gray-700 font-medium rounded-lg hover:bg-gray-50 transition-colors shadow-sm",
                        ),
                        rx.el.button(
                            "Change Password",
                            class_name="px-4 py-2 bg-indigo-600 text-white font-medium rounded-lg hover:bg-indigo-700 transition-colors shadow-sm",
                        ),
                        class_name="flex gap-4 mt-8",
                    ),
                    class_name="p-8 w-full md:w-2/3",
                ),
                class_name="flex flex-col md:flex-row bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden",
            ),
            class_name="max-w-4xl",
        )
    )