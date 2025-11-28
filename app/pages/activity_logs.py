import reflex as rx
from app.components.layout import layout
from app.states.super_admin_state import SuperAdminState
from app.models import ActivityLog


def log_row(log: ActivityLog) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.span(
                log.action,
                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(log.details, class_name="px-6 py-4 text-sm text-gray-500"),
        rx.el.td(
            rx.el.div(
                rx.el.div(log.user_username, class_name="font-medium text-gray-900"),
                rx.el.div(log.ip_address, class_name="text-xs text-gray-400"),
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            log.timestamp.to_string(),
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def activity_logs_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.h1(
                "System Activity Logs",
                class_name="text-2xl font-bold text-gray-900 mb-6",
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "Action",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Details",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "User",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Timestamp",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                        ),
                        class_name="bg-gray-50",
                    ),
                    rx.el.tbody(
                        rx.foreach(SuperAdminState.activity_logs, log_row),
                        class_name="bg-white divide-y divide-gray-200",
                    ),
                    class_name="min-w-full divide-y divide-gray-200",
                ),
                class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
            ),
        )
    )