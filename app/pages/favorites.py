import reflex as rx
from app.components.layout import layout
from app.states.student_booking_state import StudentBookingState
from app.pages.browse import hostel_card


def favorites_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Saved Hostels", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.p(
                    "Hostels you've marked as favorites",
                    class_name="text-gray-500 mt-1",
                ),
                class_name="mb-8",
            ),
            rx.cond(
                StudentBookingState.favorite_hostels,
                rx.el.div(
                    rx.foreach(StudentBookingState.favorite_hostels, hostel_card),
                    class_name="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6",
                ),
                rx.el.div(
                    rx.icon("heart-off", class_name="w-12 h-12 text-gray-300 mb-4"),
                    rx.el.h3(
                        "No favorites yet",
                        class_name="text-lg font-medium text-gray-900",
                    ),
                    rx.el.p(
                        "Save hostels you're interested in to view them here later.",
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