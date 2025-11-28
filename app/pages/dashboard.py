import reflex as rx
from app.components.layout import layout
from app.states.auth_state import AuthState
from app.states.super_admin_state import SuperAdminState


def stat_card(title: str, value: str, icon: str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"w-6 h-6 text-{color}-600"),
            class_name=f"p-3 bg-{color}-100 rounded-xl w-fit mb-4",
        ),
        rx.el.h3(title, class_name="text-gray-600 text-sm font-medium"),
        rx.el.p(value, class_name="text-2xl font-bold text-gray-900 mt-1"),
        class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow",
    )


def super_admin_dashboard() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Platform Overview", class_name="text-xl font-bold text-gray-800 mb-6"
        ),
        rx.el.div(
            stat_card("Total Universities", "12", "graduation-cap", "blue"),
            stat_card("Active Hostels", "48", "building", "purple"),
            stat_card("Total Students", "2,450", "users", "green"),
            stat_card("Revenue (YTD)", "$145k", "dollar-sign", "indigo"),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6",
        ),
        rx.el.div(
            rx.el.h3(
                "Booking Trends & Traffic",
                class_name="text-lg font-bold text-gray-800 mb-4",
            ),
            rx.el.div(
                rx.recharts.area_chart(
                    rx.recharts.cartesian_grid(stroke_dasharray="3 3", vertical=False),
                    rx.recharts.x_axis(
                        data_key="name",
                        axis_line=False,
                        tick_line=False,
                        tick={"fontSize": 12, "fill": "#6B7280"},
                        dy=10,
                    ),
                    rx.recharts.y_axis(
                        axis_line=False,
                        tick_line=False,
                        tick={"fontSize": 12, "fill": "#6B7280"},
                    ),
                    rx.recharts.tooltip(
                        content_style={
                            "borderRadius": "8px",
                            "border": "none",
                            "boxShadow": "0 4px 6px -1px rgba(0, 0, 0, 0.1)",
                        }
                    ),
                    rx.recharts.area(
                        type_="monotone",
                        data_key="bookings",
                        stroke="#4F46E5",
                        fill="#E0E7FF",
                        stroke_width=2,
                    ),
                    data=SuperAdminState.booking_trends_data,
                    height=300,
                    width="100%",
                ),
                class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-100",
            ),
            class_name="mt-8",
        ),
        rx.el.div(
            rx.el.h3(
                "Priority Alerts", class_name="text-lg font-bold text-gray-800 mb-4"
            ),
            rx.el.div(
                rx.cond(
                    SuperAdminState.credential_reset_requests,
                    rx.el.a(
                        rx.el.div(
                            rx.el.div(
                                rx.icon(
                                    "key", class_name="w-5 h-5 text-orange-600 mr-3"
                                ),
                                rx.el.span(
                                    f"{SuperAdminState.credential_reset_requests.length()} Credential reset requests pending",
                                    class_name="font-medium text-gray-800",
                                ),
                                class_name="flex items-center",
                            ),
                            rx.el.span(
                                "Review",
                                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-white text-orange-600 border border-orange-200",
                            ),
                            class_name="flex items-center justify-between p-4 bg-orange-50 border-l-4 border-orange-400 hover:bg-orange-100 transition-colors cursor-pointer",
                        ),
                        href="/credential-center",
                        class_name="block mb-3 last:mb-0",
                    ),
                ),
                rx.cond(
                    SuperAdminState.pending_hostels,
                    rx.el.a(
                        rx.el.div(
                            rx.el.div(
                                rx.icon(
                                    "building", class_name="w-5 h-5 text-blue-600 mr-3"
                                ),
                                rx.el.span(
                                    f"{SuperAdminState.pending_hostels.length()} Hostels awaiting moderation",
                                    class_name="font-medium text-gray-800",
                                ),
                                class_name="flex items-center",
                            ),
                            rx.el.span(
                                "Moderate",
                                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-white text-blue-600 border border-blue-200",
                            ),
                            class_name="flex items-center justify-between p-4 bg-blue-50 border-l-4 border-blue-400 hover:bg-blue-100 transition-colors cursor-pointer",
                        ),
                        href="/hostel-moderation",
                        class_name="block mb-3 last:mb-0",
                    ),
                ),
                rx.foreach(
                    SuperAdminState.fraud_alerts,
                    lambda alert: rx.cond(
                        alert.status == "active",
                        rx.el.a(
                            rx.el.div(
                                rx.el.div(
                                    rx.icon(
                                        "shield-alert",
                                        class_name="w-5 h-5 text-red-600 mr-3",
                                    ),
                                    rx.el.span(
                                        f"Fraud Alert: {alert.entity_name} - {alert.severity.upper()}",
                                        class_name="font-medium text-gray-800",
                                    ),
                                    class_name="flex items-center",
                                ),
                                rx.el.span(
                                    "Investigate",
                                    class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-white text-red-600 border border-red-200",
                                ),
                                class_name="flex items-center justify-between p-4 bg-red-50 border-l-4 border-red-400 hover:bg-red-100 transition-colors cursor-pointer",
                            ),
                            href="/fraud-monitoring",
                            class_name="block mb-3 last:mb-0",
                        ),
                    ),
                ),
                rx.cond(
                    (SuperAdminState.credential_reset_requests.length() == 0)
                    & (SuperAdminState.pending_hostels.length() == 0)
                    & (SuperAdminState.fraud_alerts.length() == 0),
                    rx.el.div(
                        rx.icon(
                            "check_check", class_name="w-8 h-8 text-green-500 mb-2"
                        ),
                        rx.el.p(
                            "No priority alerts. System is running smoothly.",
                            class_name="text-gray-500",
                        ),
                        class_name="flex flex-col items-center justify-center p-8 text-center",
                    ),
                ),
                class_name="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden",
            ),
            class_name="mt-8",
        ),
        rx.el.div(
            rx.el.h3(
                "Recent Activities", class_name="text-lg font-bold text-gray-800 mb-4"
            ),
            rx.el.div(
                rx.foreach(
                    SuperAdminState.activity_logs,
                    lambda log: rx.el.div(
                        rx.el.div(
                            rx.el.span(
                                log.action,
                                class_name="text-xs font-bold uppercase text-indigo-600 w-20",
                            ),
                            rx.el.span(
                                log.details, class_name="text-sm text-gray-700 flex-1"
                            ),
                            class_name="flex items-center",
                        ),
                        class_name="p-4 border-b border-gray-100 last:border-0",
                    ),
                ),
                class_name="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden max-h-80 overflow-y-auto",
            ),
            class_name="mt-8",
        ),
    )


def notification_item(notification: dict) -> rx.Component:
    icon = rx.match(
        notification["type"],
        ("warning", "alert-triangle"),
        ("error", "x-circle"),
        ("success", "check-circle"),
        "info",
    )
    color = rx.match(
        notification["type"],
        ("warning", "text-yellow-500"),
        ("error", "text-red-500"),
        ("success", "text-green-500"),
        "text-blue-500",
    )
    bg = rx.match(
        notification["type"],
        ("warning", "bg-yellow-50"),
        ("error", "bg-red-50"),
        ("success", "bg-green-50"),
        "bg-blue-50",
    )
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"w-5 h-5 {color} mt-0.5"),
            class_name=f"p-2 rounded-lg {bg} mr-3",
        ),
        rx.el.div(
            rx.el.h4(
                notification["title"], class_name="text-sm font-medium text-gray-900"
            ),
            rx.el.p(notification["message"], class_name="text-xs text-gray-500 mt-0.5"),
        ),
        class_name=f"flex items-start p-3 rounded-lg {rx.cond(notification['read'], 'opacity-60', 'bg-white shadow-sm border border-gray-100')}",
    )


def occupancy_legend_item(item: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            class_name="w-3 h-3 rounded-full mr-2",
            style={"backgroundColor": item["fill"]},
        ),
        rx.el.span(item["name"], class_name="text-sm text-gray-600"),
        class_name="flex items-center mr-4 mb-2",
    )


def hostel_admin_dashboard() -> rx.Component:
    from app.states.hostel_state import HostelState

    return rx.el.div(
        rx.el.div(
            rx.el.h2("Hostel Overview", class_name="text-xl font-bold text-gray-800"),
            rx.el.button(
                rx.el.div(
                    rx.icon("bell", class_name="w-5 h-5 text-gray-600"),
                    rx.cond(
                        HostelState.unread_notifications_count > 0,
                        rx.el.span(
                            HostelState.unread_notifications_count,
                            class_name="absolute -top-1 -right-1 w-4 h-4 bg-red-500 text-white text-[10px] font-bold rounded-full flex items-center justify-center",
                        ),
                    ),
                    class_name="relative",
                ),
                class_name="p-2 bg-white rounded-full border border-gray-200 shadow-sm hover:bg-gray-50",
            ),
            class_name="flex justify-between items-center mb-6",
        ),
        rx.el.div(
            stat_card("Occupancy Rate", "85%", "users", "blue"),
            stat_card("Pending Requests", "7", "clock", "orange"),
            stat_card("Maintenance Issues", "3", "wrench", "red"),
            stat_card("Monthly Revenue", "$12k", "dollar-sign", "green"),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Revenue Analytics",
                    class_name="text-lg font-bold text-gray-800 mb-4",
                ),
                rx.el.div(
                    rx.recharts.bar_chart(
                        rx.recharts.cartesian_grid(
                            stroke_dasharray="3 3", vertical=False
                        ),
                        rx.recharts.x_axis(
                            data_key="month", axis_line=False, tick_line=False
                        ),
                        rx.recharts.y_axis(axis_line=False, tick_line=False),
                        rx.recharts.bar(
                            data_key="revenue", fill="#4F46E5", radius=[4, 4, 0, 0]
                        ),
                        data=HostelState.revenue_data,
                        height=250,
                        width="100%",
                    ),
                    class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-100",
                ),
                class_name="lg:col-span-2",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "Notifications", class_name="text-lg font-bold text-gray-800"
                    ),
                    rx.el.button(
                        "Mark all read",
                        on_click=HostelState.mark_all_read,
                        class_name="text-xs text-indigo-600 hover:text-indigo-800 font-medium",
                    ),
                    class_name="flex justify-between items-center mb-4",
                ),
                rx.el.div(
                    rx.foreach(HostelState.notifications, notification_item),
                    class_name="space-y-3 max-h-[300px] overflow-y-auto",
                ),
                class_name="bg-gray-50 p-6 rounded-xl border border-gray-200",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-6 mt-8",
        ),
        rx.el.div(
            rx.el.h3(
                "Hostel Occupancy Distribution",
                class_name="text-lg font-bold text-gray-800 mb-4",
            ),
            rx.el.div(
                rx.recharts.pie_chart(
                    rx.recharts.pie(
                        data=HostelState.occupancy_data,
                        data_key="occupied",
                        name_key="name",
                        cx="50%",
                        cy="50%",
                        outer_radius=80,
                        label=True,
                        stroke="#ffffff",
                        stroke_width=2,
                    ),
                    rx.recharts.tooltip(),
                    height=300,
                    width="100%",
                ),
                rx.el.div(
                    rx.foreach(HostelState.occupancy_data, occupancy_legend_item),
                    class_name="flex flex-wrap justify-center mt-4",
                ),
                class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-100 flex flex-col justify-center items-center",
            ),
            class_name="mt-8",
        ),
    )


def student_dashboard() -> rx.Component:
    return rx.el.div(
        rx.el.h2("My Dashboard", class_name="text-xl font-bold text-gray-800 mb-6"),
        rx.el.div(
            stat_card("Active Booking", "Sunset Villa", "home", "indigo"),
            stat_card("Payment Status", "Paid", "check-check", "green"),
            stat_card("Next Payment", "12 Days", "calendar", "blue"),
            stat_card("Saved Hostels", "5", "heart", "pink"),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6",
        ),
        rx.el.div(
            rx.el.h3(
                "Recommended Hostels", class_name="text-lg font-bold text-gray-800 mb-4"
            ),
            rx.el.div(
                rx.el.div(
                    rx.image(
                        src="/placeholder.svg",
                        class_name="w-full h-32 object-cover rounded-t-xl",
                    ),
                    rx.el.div(
                        rx.el.h4(
                            "Green Wood Hostel",
                            class_name="font-semibold text-gray-900",
                        ),
                        rx.el.p(
                            "500m from campus", class_name="text-xs text-gray-500 mt-1"
                        ),
                        rx.el.div(
                            rx.el.span(
                                "$150/mo",
                                class_name="text-indigo-600 font-bold text-sm",
                            ),
                            rx.el.a(
                                "View",
                                href="/browse",
                                class_name="text-xs bg-gray-100 hover:bg-gray-200 px-3 py-1 rounded-lg transition-colors",
                            ),
                            class_name="flex justify-between items-center mt-3",
                        ),
                        class_name="p-4",
                    ),
                    class_name="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden hover:shadow-md transition-all",
                ),
                rx.el.div(
                    rx.image(
                        src="/placeholder.svg",
                        class_name="w-full h-32 object-cover rounded-t-xl",
                    ),
                    rx.el.div(
                        rx.el.h4(
                            "City View Residence",
                            class_name="font-semibold text-gray-900",
                        ),
                        rx.el.p(
                            "1.2km from campus", class_name="text-xs text-gray-500 mt-1"
                        ),
                        rx.el.div(
                            rx.el.span(
                                "$120/mo",
                                class_name="text-indigo-600 font-bold text-sm",
                            ),
                            rx.el.a(
                                "View",
                                href="/browse",
                                class_name="text-xs bg-gray-100 hover:bg-gray-200 px-3 py-1 rounded-lg transition-colors",
                            ),
                            class_name="flex justify-between items-center mt-3",
                        ),
                        class_name="p-4",
                    ),
                    class_name="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden hover:shadow-md transition-all",
                ),
                rx.el.div(
                    rx.image(
                        src="/placeholder.svg",
                        class_name="w-full h-32 object-cover rounded-t-xl",
                    ),
                    rx.el.div(
                        rx.el.h4(
                            "Sunrise Apartments",
                            class_name="font-semibold text-gray-900",
                        ),
                        rx.el.p(
                            "200m from campus", class_name="text-xs text-gray-500 mt-1"
                        ),
                        rx.el.div(
                            rx.el.span(
                                "$180/mo",
                                class_name="text-indigo-600 font-bold text-sm",
                            ),
                            rx.el.a(
                                "View",
                                href="/browse",
                                class_name="text-xs bg-gray-100 hover:bg-gray-200 px-3 py-1 rounded-lg transition-colors",
                            ),
                            class_name="flex justify-between items-center mt-3",
                        ),
                        class_name="p-4",
                    ),
                    class_name="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden hover:shadow-md transition-all",
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-6",
            ),
            class_name="mt-8",
        ),
    )


def dashboard_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.h1(
                f"Welcome, {AuthState.user.full_name}",
                class_name="text-2xl font-bold text-gray-900 mb-2",
            ),
            rx.el.p("Here's what's happening today.", class_name="text-gray-500 mb-8"),
            rx.cond(
                AuthState.is_super_admin,
                super_admin_dashboard(),
                rx.cond(
                    AuthState.is_hostel_admin,
                    hostel_admin_dashboard(),
                    student_dashboard(),
                ),
            ),
        )
    )