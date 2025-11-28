import reflex as rx
from app.components.layout import layout
from app.states.super_admin_state import SuperAdminState
from app.models import User


def admin_row(admin: User) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(admin.full_name, class_name="font-medium text-gray-900"),
                rx.el.div(admin.username, class_name="text-gray-500 text-sm"),
                class_name="px-6 py-4 whitespace-nowrap",
            )
        ),
        rx.el.td(
            admin.email, class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500"
        ),
        rx.el.td(
            rx.el.span(
                f"University ID: {admin.university_id}",
                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.button(
                "Deactivate",
                on_click=lambda: SuperAdminState.remove_admin(admin.username),
                class_name="text-red-600 hover:text-red-900 text-sm font-medium",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def hostel_admins_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Hostel Administrators",
                    class_name="text-2xl font-bold text-gray-900",
                ),
                rx.el.button(
                    rx.icon("plus", class_name="w-5 h-5 mr-2"),
                    "Add Administrator",
                    on_click=SuperAdminState.open_admin_modal,
                    class_name="inline-flex items-center px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium rounded-lg transition-colors shadow-sm",
                ),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "User",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Email",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Assignment",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Actions",
                                class_name="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                        ),
                        class_name="bg-gray-50",
                    ),
                    rx.el.tbody(
                        rx.foreach(SuperAdminState.hostel_admins, admin_row),
                        class_name="bg-white divide-y divide-gray-200",
                    ),
                    class_name="min-w-full divide-y divide-gray-200",
                ),
                class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
            ),
            rx.cond(
                SuperAdminState.admin_modal_open,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                "Add New Hostel Admin",
                                class_name="text-lg font-medium leading-6 text-gray-900 mb-4",
                            ),
                            rx.el.div(
                                rx.el.input(
                                    placeholder="Full Name",
                                    on_change=SuperAdminState.set_new_admin_fullname,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=SuperAdminState.new_admin_fullname,
                                ),
                                rx.el.input(
                                    placeholder="Username",
                                    on_change=SuperAdminState.set_new_admin_username,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=SuperAdminState.new_admin_username,
                                ),
                                rx.el.input(
                                    placeholder="Email",
                                    on_change=SuperAdminState.set_new_admin_email,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=SuperAdminState.new_admin_email,
                                ),
                                rx.el.input(
                                    type="number",
                                    placeholder="University ID (e.g. 1)",
                                    on_change=SuperAdminState.set_new_admin_uni_id,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=SuperAdminState.new_admin_uni_id,
                                ),
                            ),
                            rx.el.div(
                                rx.el.button(
                                    "Cancel",
                                    on_click=SuperAdminState.close_admin_modal,
                                    class_name="mr-3 px-4 py-2 text-sm text-gray-700 border rounded-md hover:bg-gray-50",
                                ),
                                rx.el.button(
                                    "Create Admin",
                                    on_click=SuperAdminState.add_hostel_admin,
                                    class_name="px-4 py-2 text-sm text-white bg-indigo-600 rounded-md hover:bg-indigo-700",
                                ),
                                class_name="flex justify-end mt-4",
                            ),
                            class_name="bg-white p-6 rounded-lg shadow-xl max-w-md w-full",
                        ),
                        class_name="relative bg-white rounded-lg",
                    ),
                    class_name="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-50",
                ),
            ),
        )
    )