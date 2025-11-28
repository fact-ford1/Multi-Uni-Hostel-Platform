import reflex as rx
from app.components.layout import layout
from app.states.student_booking_state import StudentBookingState
from app.models import Booking


def booking_card(booking: Booking) -> rx.Component:
    status_colors = {
        "pending": "bg-yellow-100 text-yellow-800",
        "approved": "bg-green-100 text-green-800",
        "rejected": "bg-red-100 text-red-800",
        "completed": "bg-gray-100 text-gray-800",
    }
    image_url = "/placeholder.svg"
    return rx.el.div(
        rx.image(
            src=image_url,
            class_name="w-24 h-24 sm:w-32 sm:h-32 object-cover rounded-l-xl sm:rounded-none sm:rounded-l-xl",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            f"Booking #{booking.id}",
                            class_name="text-xs text-gray-500 font-mono mb-1 block",
                        ),
                        rx.el.h3(
                            f"Hostel ID {booking.hostel_id}",
                            class_name="text-lg font-bold text-gray-900",
                        ),
                        rx.el.p(booking.room_type, class_name="text-sm text-gray-600"),
                    ),
                    rx.match(
                        booking.status,
                        (
                            "pending",
                            rx.el.span(
                                "Pending",
                                class_name="px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800",
                            ),
                        ),
                        (
                            "approved",
                            rx.el.span(
                                "Approved",
                                class_name="px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800",
                            ),
                        ),
                        (
                            "rejected",
                            rx.el.span(
                                "Rejected",
                                class_name="px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800",
                            ),
                        ),
                        (
                            "completed",
                            rx.el.span(
                                "Completed",
                                class_name="px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800",
                            ),
                        ),
                        rx.el.span(
                            booking.status,
                            class_name="px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800",
                        ),
                    ),
                    class_name="flex justify-between items-start mb-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            "Check-in", class_name="text-xs text-gray-500 block"
                        ),
                        rx.el.span(
                            booking.check_in_date,
                            class_name="text-sm font-medium text-gray-900",
                        ),
                    ),
                    rx.el.div(
                        rx.el.span(
                            "Check-out", class_name="text-xs text-gray-500 block"
                        ),
                        rx.el.span(
                            booking.check_out_date,
                            class_name="text-sm font-medium text-gray-900",
                        ),
                    ),
                    rx.el.div(
                        rx.el.span(
                            "Total Amount", class_name="text-xs text-gray-500 block"
                        ),
                        rx.el.span(
                            f"${booking.total_amount}",
                            class_name="text-sm font-bold text-indigo-600",
                        ),
                    ),
                    class_name="grid grid-cols-3 gap-4 mb-4",
                ),
            ),
            rx.el.div(
                rx.cond(
                    booking.status == "pending",
                    rx.el.button(
                        "Cancel Request",
                        on_click=lambda: StudentBookingState.cancel_booking(booking.id),
                        class_name="text-sm text-red-600 hover:text-red-800 font-medium",
                    ),
                    rx.cond(
                        booking.status == "approved",
                        rx.el.button(
                            "View Receipt",
                            class_name="px-4 py-2 bg-indigo-50 text-indigo-700 text-sm font-medium rounded-lg hover:bg-indigo-100 transition-colors",
                        ),
                    ),
                ),
                class_name="flex justify-end pt-4 border-t border-gray-100",
            ),
            class_name="flex-1 p-5",
        ),
        class_name="flex bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
    )


def my_bookings_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.h1("My Bookings", class_name="text-2xl font-bold text-gray-900 mb-6"),
            rx.el.div(
                rx.el.nav(
                    rx.foreach(
                        ["all", "pending", "approved", "rejected", "completed"],
                        lambda tab: rx.el.button(
                            tab.capitalize(),
                            on_click=lambda: StudentBookingState.set_booking_tab(tab),
                            class_name=rx.cond(
                                StudentBookingState.booking_tab == tab,
                                "border-indigo-500 text-indigo-600 whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm capitalize",
                                "border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 whitespace-nowrap py-4 px-1 border-b-2 font-medium text-sm capitalize",
                            ),
                        ),
                    ),
                    class_name="-mb-px flex space-x-8",
                ),
                class_name="border-b border-gray-200 mb-8",
            ),
            rx.cond(
                StudentBookingState.filtered_bookings,
                rx.el.div(
                    rx.foreach(StudentBookingState.filtered_bookings, booking_card),
                    class_name="space-y-4",
                ),
                rx.el.div(
                    rx.icon("calendar-x", class_name="w-12 h-12 text-gray-300 mb-4"),
                    rx.el.h3(
                        "No bookings found",
                        class_name="text-lg font-medium text-gray-900",
                    ),
                    rx.el.p(
                        "You haven't made any bookings in this category yet.",
                        class_name="text-gray-500 mt-2",
                    ),
                    rx.el.a(
                        "Browse Hostels",
                        href="/browse",
                        class_name="mt-6 inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700",
                    ),
                    class_name="flex flex-col items-center justify-center py-12 bg-white rounded-xl border border-gray-200 border-dashed",
                ),
            ),
        )
    )