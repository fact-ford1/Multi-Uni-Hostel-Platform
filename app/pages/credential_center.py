import reflex as rx
from app.components.layout import layout
from app.states.super_admin_state import SuperAdminState
from app.models import User


def request_row(request: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(request["full_name"], class_name="font-medium text-gray-900"),
                rx.el.div(request["username"], class_name="text-gray-500 text-xs"),
                class_name="flex flex-col",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            request["university"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            rx.el.span(
                request["reason"],
                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-orange-100 text-orange-800",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            request["request_date"],
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            rx.el.button(
                "Reset Password",
                on_click=lambda: SuperAdminState.reset_password(request["username"]),
                class_name="text-white bg-indigo-600 hover:bg-indigo-700 px-3 py-1.5 rounded-md text-xs font-medium transition-colors shadow-sm",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def account_row(user: User) -> rx.Component:
    status_color = rx.cond(
        user.status == "active",
        "bg-green-100 text-green-800",
        "bg-gray-100 text-gray-800",
    )
    status_text = rx.cond(user.status == "active", "Active", "Disabled")
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(user.full_name, class_name="font-medium text-gray-900"),
                rx.el.div(user.email, class_name="text-gray-500 text-xs"),
                class_name="flex flex-col",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            user.username,
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500 font-mono",
        ),
        rx.el.td(
            rx.el.span(
                status_text,
                class_name=f"inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium {status_color}",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.cond(user.status == "active", "Disable", "Enable"),
                    on_click=lambda: SuperAdminState.toggle_account_status(
                        user.username
                    ),
                    class_name=rx.cond(
                        user.status == "active",
                        "text-red-600 hover:text-red-900 mr-4 text-xs font-medium",
                        "text-green-600 hover:text-green-900 mr-4 text-xs font-medium",
                    ),
                ),
                rx.el.button(
                    "Reset Password",
                    on_click=lambda: SuperAdminState.reset_password(user.username),
                    class_name="text-indigo-600 hover:text-indigo-900 text-xs font-medium",
                ),
                class_name="flex justify-end items-center",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def credential_center_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Credential Center", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.p(
                    "Manage access, reset passwords, and monitor account security.",
                    class_name="text-sm text-gray-500 mt-1",
                ),
                class_name="mb-8",
            ),
            rx.cond(
                SuperAdminState.credential_reset_requests,
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "badge_alert", class_name="w-5 h-5 text-orange-500 mr-2"
                        ),
                        rx.el.h2(
                            "Pending Reset Requests",
                            class_name="text-lg font-bold text-gray-900",
                        ),
                        class_name="flex items-center mb-4",
                    ),
                    rx.el.div(
                        rx.el.table(
                            rx.el.thead(
                                rx.el.tr(
                                    rx.el.th(
                                        "User Details",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "University",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Reason",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Date",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Action",
                                        class_name="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                ),
                                class_name="bg-gray-50",
                            ),
                            rx.el.tbody(
                                rx.foreach(
                                    SuperAdminState.credential_reset_requests,
                                    request_row,
                                ),
                                class_name="bg-white divide-y divide-gray-200",
                            ),
                            class_name="min-w-full divide-y divide-gray-200",
                        ),
                        class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden mb-10",
                    ),
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("users", class_name="w-5 h-5 text-gray-500 mr-2"),
                    rx.el.h2(
                        "Account Management",
                        class_name="text-lg font-bold text-gray-900",
                    ),
                    class_name="flex items-center mb-4",
                ),
                rx.el.div(
                    rx.el.table(
                        rx.el.thead(
                            rx.el.tr(
                                rx.el.th(
                                    "Administrator",
                                    class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Username",
                                    class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Status",
                                    class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                                rx.el.th(
                                    "Security Actions",
                                    class_name="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider",
                                ),
                            ),
                            class_name="bg-gray-50",
                        ),
                        rx.el.tbody(
                            rx.foreach(SuperAdminState.hostel_admins, account_row),
                            class_name="bg-white divide-y divide-gray-200",
                        ),
                        class_name="min-w-full divide-y divide-gray-200",
                    ),
                    class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
                ),
            ),
        )
    )