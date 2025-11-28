import reflex as rx
from app.components.layout import layout
from app.states.super_admin_state import SuperAdminState
from app.models import FraudAlert


def severity_badge(severity: str) -> rx.Component:
    return rx.match(
        severity,
        (
            "critical",
            rx.el.span(
                "Critical",
                class_name="bg-red-100 text-red-800 text-xs font-semibold px-2.5 py-0.5 rounded dark:bg-red-200 dark:text-red-900",
            ),
        ),
        (
            "high",
            rx.el.span(
                "High",
                class_name="bg-orange-100 text-orange-800 text-xs font-semibold px-2.5 py-0.5 rounded dark:bg-orange-200 dark:text-orange-900",
            ),
        ),
        (
            "medium",
            rx.el.span(
                "Medium",
                class_name="bg-yellow-100 text-yellow-800 text-xs font-semibold px-2.5 py-0.5 rounded dark:bg-yellow-200 dark:text-yellow-900",
            ),
        ),
        rx.el.span(
            "Low",
            class_name="bg-blue-100 text-blue-800 text-xs font-semibold px-2.5 py-0.5 rounded dark:bg-blue-200 dark:text-blue-900",
        ),
    )


def alert_card(alert: FraudAlert) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    f"Alert: {alert.entity_name}",
                    class_name="text-lg font-semibold text-gray-900",
                ),
                rx.el.p(
                    f"Type: {alert.entity_type.upper()}",
                    class_name="text-xs text-gray-500 uppercase tracking-wider mt-1",
                ),
            ),
            severity_badge(alert.severity),
            class_name="flex justify-between items-start",
        ),
        rx.el.p(alert.reason, class_name="mt-3 text-gray-600 text-sm"),
        rx.el.div(
            rx.el.div(
                rx.icon("clock", class_name="w-4 h-4 text-gray-400 mr-1"),
                rx.el.span(
                    alert.timestamp.to_string(), class_name="text-xs text-gray-500"
                ),
                class_name="flex items-center",
            ),
            rx.cond(
                alert.status == "active",
                rx.el.div(
                    rx.el.button(
                        "Resolve",
                        on_click=lambda: SuperAdminState.resolve_alert(
                            alert.entity_name
                        ),
                        class_name="text-xs bg-green-50 text-green-700 hover:bg-green-100 px-3 py-1.5 rounded-md font-medium mr-2 transition-colors",
                    ),
                    rx.el.button(
                        "Dismiss",
                        on_click=lambda: SuperAdminState.dismiss_alert(
                            alert.entity_name
                        ),
                        class_name="text-xs bg-gray-50 text-gray-700 hover:bg-gray-100 px-3 py-1.5 rounded-md font-medium transition-colors",
                    ),
                    class_name="flex",
                ),
                rx.el.span(
                    f"Status: {alert.status}",
                    class_name="text-xs font-medium text-gray-400 uppercase",
                ),
            ),
            class_name="mt-4 flex items-center justify-between",
        ),
        class_name=rx.cond(
            alert.status == "active",
            "bg-white p-6 rounded-xl shadow-sm border border-red-100 border-l-4 border-l-red-500",
            "bg-gray-50 p-6 rounded-xl border border-gray-200 opacity-75",
        ),
    )


def fraud_monitoring_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Fraud Detection & Monitoring",
                    class_name="text-2xl font-bold text-gray-900",
                ),
                rx.el.div(
                    rx.el.span(
                        "Live Monitoring Active",
                        class_name="flex items-center text-sm text-green-600 font-medium bg-green-50 px-3 py-1 rounded-full",
                    ),
                    class_name="flex items-center",
                ),
                class_name="flex justify-between items-center mb-8",
            ),
            rx.el.div(
                rx.foreach(SuperAdminState.fraud_alerts, alert_card),
                class_name="grid gap-6",
            ),
        )
    )