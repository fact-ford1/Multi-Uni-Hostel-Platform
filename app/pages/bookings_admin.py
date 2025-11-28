import reflex as rx
from app.components.layout import layout
from app.states.booking_state import BookingState
from app.models import Booking


def status_badge(status: str) -> rx.Component:
    return rx.match(
        status,
        (
            "approved",
            rx.el.span(
                "Approved",
                class_name="bg-green-100 text-green-800 text-xs font-semibold px-2.5 py-0.5 rounded",
            ),
        ),
        (
            "rejected",
            rx.el.span(
                "Rejected",
                class_name="bg-red-100 text-red-800 text-xs font-semibold px-2.5 py-0.5 rounded",
            ),
        ),
        (
            "completed",
            rx.el.span(
                "Completed",
                class_name="bg-gray-100 text-gray-800 text-xs font-semibold px-2.5 py-0.5 rounded",
            ),
        ),
        rx.el.span(
            "Pending",
            class_name="bg-yellow-100 text-yellow-800 text-xs font-semibold px-2.5 py-0.5 rounded",
        ),
    )


def booking_row(booking: Booking) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(booking.student_name, class_name="font-medium text-gray-900"),
                rx.el.div(f"ID: #{booking.id}", class_name="text-xs text-gray-500"),
                class_name="flex flex-col",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.div(booking.room_type, class_name="text-sm text-gray-900"),
                rx.el.div(
                    f"${booking.total_amount:.2f}", class_name="text-xs text-gray-500"
                ),
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.span(
                    f"{booking.check_in_date} to",
                    class_name="block text-xs text-gray-500",
                ),
                rx.el.span(
                    booking.check_out_date, class_name="block text-xs text-gray-500"
                ),
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            status_badge(booking.status), class_name="px-6 py-4 whitespace-nowrap"
        ),
        rx.el.td(
            rx.cond(
                booking.status == "pending",
                rx.el.div(
                    rx.el.button(
                        rx.icon("check", class_name="w-4 h-4"),
                        on_click=lambda: BookingState.approve_booking(booking.id),
                        class_name="text-green-600 hover:text-green-900 mr-3 bg-green-50 p-1.5 rounded-full hover:bg-green-100",
                        title="Approve",
                    ),
                    rx.el.button(
                        rx.icon("x", class_name="w-4 h-4"),
                        on_click=lambda: BookingState.reject_booking(booking.id),
                        class_name="text-red-600 hover:text-red-900 bg-red-50 p-1.5 rounded-full hover:bg-red-100",
                        title="Reject",
                    ),
                    class_name="flex items-center justify-end",
                ),
                rx.el.div(
                    rx.el.button(
                        "Details",
                        class_name="text-gray-400 text-xs hover:text-gray-600",
                    ),
                    class_name="text-right",
                ),
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def bookings_admin_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Booking Requests", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.div(
                    rx.el.select(
                        rx.el.option("All Statuses", value="all"),
                        rx.el.option("Pending", value="pending"),
                        rx.el.option("Approved", value="approved"),
                        rx.el.option("Rejected", value="rejected"),
                        on_change=BookingState.set_filter,
                        class_name="bg-white border border-gray-300 text-gray-700 py-2 px-4 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500",
                    )
                ),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "Student",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Room & Amount",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Duration",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Status",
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
                        rx.foreach(BookingState.filtered_bookings, booking_row),
                        class_name="bg-white divide-y divide-gray-200",
                    ),
                    class_name="min-w-full divide-y divide-gray-200",
                ),
                class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
            ),
        )
    )