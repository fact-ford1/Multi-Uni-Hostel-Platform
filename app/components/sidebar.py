import reflex as rx
from app.states.auth_state import AuthState


def sidebar_item(text: str, icon: str, href: str) -> rx.Component:
    is_active = rx.State.router.page.path == href
    active_class = "bg-indigo-50 text-indigo-700"
    inactive_class = "text-gray-600 hover:bg-indigo-50 hover:text-indigo-700"
    return rx.el.a(
        rx.el.div(
            rx.icon(icon, class_name="w-5 h-5 mr-3"),
            rx.el.span(text, class_name="font-medium"),
            class_name=rx.cond(
                is_active,
                f"flex items-center px-4 py-3 transition-colors duration-200 transform rounded-lg {active_class}",
                f"flex items-center px-4 py-3 transition-colors duration-200 transform rounded-lg {inactive_class}",
            ),
        ),
        href=href,
        class_name="w-full",
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("building-2", class_name="w-8 h-8 text-indigo-600"),
                rx.el.span(
                    "UniHostel", class_name="ml-2 text-xl font-bold text-gray-800"
                ),
                class_name="flex items-center justify-center h-16 border-b border-gray-200",
            ),
            rx.el.nav(
                rx.el.div(
                    sidebar_item("Dashboard", "layout-dashboard", "/dashboard"),
                    rx.cond(
                        AuthState.is_super_admin,
                        rx.fragment(
                            rx.el.p(
                                "Administration",
                                class_name="px-4 mt-6 mb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider",
                            ),
                            sidebar_item(
                                "Universities", "graduation-cap", "/universities"
                            ),
                            sidebar_item("Hostel Admins", "user-cog", "/hostel-admins"),
                            sidebar_item("All Hostels", "building", "/hostels"),
                            sidebar_item(
                                "Activity Logs", "clipboard-list", "/activity-logs"
                            ),
                            sidebar_item(
                                "Fraud Monitor", "shield-alert", "/fraud-monitoring"
                            ),
                            sidebar_item(
                                "Credential Center", "key", "/credential-center"
                            ),
                            sidebar_item(
                                "Hostel Moderation",
                                "shield-check",
                                "/hostel-moderation",
                            ),
                            sidebar_item("Users", "users", "/users"),
                        ),
                    ),
                    rx.cond(
                        AuthState.is_hostel_admin,
                        rx.fragment(
                            rx.el.p(
                                "Hostel Management",
                                class_name="px-4 mt-6 mb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider",
                            ),
                            sidebar_item("My Hostel", "home", "/my-hostel"),
                            sidebar_item(
                                "Bookings", "calendar-check", "/bookings-admin"
                            ),
                            sidebar_item("Rooms", "bed", "/rooms"),
                            sidebar_item("Messages", "message-square", "/messages"),
                        ),
                    ),
                    rx.cond(
                        AuthState.is_student,
                        rx.fragment(
                            rx.el.p(
                                "Student Portal",
                                class_name="px-4 mt-6 mb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider",
                            ),
                            sidebar_item("Browse Hostels", "search", "/browse"),
                            sidebar_item("My Bookings", "ticket", "/my-bookings"),
                            sidebar_item("Favorites", "heart", "/favorites"),
                        ),
                    ),
                    rx.el.p(
                        "Account",
                        class_name="px-4 mt-6 mb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider",
                    ),
                    sidebar_item("Profile", "user", "/profile"),
                    sidebar_item("Settings", "settings", "/settings"),
                    class_name="flex flex-col gap-1 px-4 py-4",
                ),
                class_name="flex-1 overflow-y-auto",
            ),
            rx.el.div(
                rx.cond(
                    AuthState.user,
                    rx.el.div(
                        rx.el.div(
                            rx.el.p(
                                AuthState.user.full_name,
                                class_name="text-sm font-medium text-gray-900",
                            ),
                            rx.el.p(
                                AuthState.user.email,
                                class_name="text-xs text-gray-500 truncate",
                            ),
                            class_name="flex flex-col",
                        ),
                        rx.el.button(
                            rx.icon(
                                "log-out",
                                class_name="w-5 h-5 text-gray-500 hover:text-red-600 transition-colors",
                            ),
                            on_click=AuthState.handle_logout,
                            class_name="ml-auto p-2 rounded-md hover:bg-gray-100",
                        ),
                        class_name="flex items-center w-full",
                    ),
                ),
                class_name="p-4 border-t border-gray-200",
            ),
            class_name="flex flex-col h-full bg-white border-r border-gray-200",
        ),
        class_name="hidden md:flex flex-col w-64 h-screen fixed left-0 top-0 z-20",
    )