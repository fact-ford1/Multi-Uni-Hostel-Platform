import reflex as rx
from app.components.layout import layout
from app.components.sidebar import sidebar
from app.states.auth_state import AuthState
from app.states.student_booking_state import StudentBookingState
from app.models import RoomType


def room_type_card(room: RoomType) -> rx.Component:
    total = room.total_slots
    occupied = room.occupied_slots
    available = total - occupied
    percent = rx.cond(total > 0, available / total * 100, 0)
    progress_color = rx.cond(
        percent > 50,
        "bg-green-500",
        rx.cond(percent > 20, "bg-yellow-500", "bg-red-500"),
    )
    return rx.el.div(
        rx.el.div(
            rx.el.h4(room.name, class_name="font-bold text-gray-900"),
            rx.el.p(room.description, class_name="text-sm text-gray-500 mt-1"),
            class_name="mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    f"${room.price_per_semester}",
                    class_name="text-xl font-bold text-indigo-600",
                ),
                rx.el.span("/semester", class_name="text-xs text-gray-500 ml-1"),
            ),
            rx.el.div(
                rx.el.span(
                    f"${room.price_per_year}",
                    class_name="text-sm font-medium text-gray-700",
                ),
                rx.el.span("/year", class_name="text-xs text-gray-500 ml-1"),
                class_name="mt-1",
            ),
            class_name="mb-4 bg-gray-50 p-3 rounded-lg",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "Availability", class_name="text-xs font-medium text-gray-700"
                ),
                rx.el.span(
                    f"{available} slots left", class_name="text-xs text-gray-500"
                ),
                class_name="flex justify-between mb-1",
            ),
            rx.el.div(
                rx.el.div(
                    class_name=f"h-2 rounded-full {progress_color}",
                    style={"width": f"{percent}%"},
                ),
                class_name="w-full h-2 bg-gray-200 rounded-full overflow-hidden",
            ),
            class_name="mb-6",
        ),
        rx.el.button(
            "Book Now",
            class_name="w-full py-2.5 bg-gray-900 text-white text-sm font-medium rounded-lg hover:bg-indigo-600 transition-colors shadow-sm",
            disabled=available <= 0,
        ),
        class_name="bg-white border border-gray-200 rounded-xl p-5 shadow-sm hover:border-indigo-300 transition-colors",
    )


def review_item(review) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    review.student_name[0],
                    class_name="w-8 h-8 rounded-full bg-indigo-100 text-indigo-600 flex items-center justify-center font-bold text-xs mr-3",
                ),
                rx.el.div(
                    rx.el.h5(
                        review.student_name,
                        class_name="text-sm font-bold text-gray-900",
                    ),
                    rx.el.span(review.date, class_name="text-xs text-gray-500"),
                ),
                class_name="flex items-center",
            ),
            rx.el.div(
                rx.icon("star", class_name="w-3 h-3 text-yellow-400 fill-current"),
                rx.el.span(
                    f"{review.rating}.0",
                    class_name="text-xs font-bold text-gray-700 ml-1",
                ),
                class_name="flex items-center bg-gray-50 px-2 py-1 rounded-md",
            ),
            class_name="flex justify-between items-start mb-2",
        ),
        rx.el.p(review.comment, class_name="text-sm text-gray-600 leading-relaxed"),
        class_name="border-b border-gray-100 last:border-0 py-4",
    )


def hostel_details_page() -> rx.Component:
    hostel = StudentBookingState.current_hostel
    return rx.el.div(
        rx.cond(AuthState.is_authenticated, sidebar(), rx.fragment()),
        rx.el.main(
            rx.cond(
                hostel,
                rx.el.div(
                    rx.el.div(
                        rx.image(
                            src=hostel.image_urls[0],
                            class_name="w-full h-64 md:h-96 object-cover rounded-2xl shadow-md mb-6",
                        ),
                        rx.el.div(
                            rx.foreach(
                                hostel.image_urls,
                                lambda url: rx.image(
                                    src=url,
                                    class_name="w-24 h-24 object-cover rounded-lg border-2 border-white shadow-sm hover:border-indigo-500 transition-all cursor-pointer",
                                ),
                            ),
                            class_name="flex gap-4 overflow-x-auto pb-2 -mt-12 px-4",
                        ),
                        class_name="relative mb-8",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.el.div(
                                    rx.el.h1(
                                        hostel.name,
                                        class_name="text-3xl font-bold text-gray-900 mr-3",
                                    ),
                                    rx.cond(
                                        hostel.is_verified,
                                        rx.el.div(
                                            rx.icon(
                                                "badge-check",
                                                class_name="w-6 h-6 text-blue-500 mr-1 fill-blue-50",
                                            ),
                                            rx.el.span(
                                                "Verified",
                                                class_name="text-sm font-medium text-blue-600",
                                            ),
                                            class_name="flex items-center bg-blue-50 px-3 py-1 rounded-full border border-blue-100",
                                        ),
                                    ),
                                    class_name="flex items-center mb-2",
                                ),
                                rx.el.div(
                                    rx.icon(
                                        "map-pin",
                                        class_name="w-5 h-5 text-gray-400 mr-2",
                                    ),
                                    rx.el.span(
                                        hostel.address, class_name="text-gray-600 mr-4"
                                    ),
                                    rx.el.span("•", class_name="text-gray-300 mr-4"),
                                    rx.el.span(
                                        f"{hostel.distance_from_campus} from campus",
                                        class_name="text-indigo-600 font-medium",
                                    ),
                                    class_name="flex items-center mb-6",
                                ),
                                rx.el.div(
                                    rx.el.h3(
                                        "About",
                                        class_name="text-lg font-bold text-gray-900 mb-3",
                                    ),
                                    rx.el.p(
                                        hostel.description,
                                        class_name="text-gray-600 leading-relaxed mb-8",
                                    ),
                                ),
                                rx.el.div(
                                    rx.el.h3(
                                        "Amenities",
                                        class_name="text-lg font-bold text-gray-900 mb-4",
                                    ),
                                    rx.el.div(
                                        rx.foreach(
                                            hostel.amenities,
                                            lambda a: rx.el.div(
                                                rx.icon(
                                                    "check_check",
                                                    class_name="w-4 h-4 text-green-500 mr-2",
                                                ),
                                                rx.el.span(
                                                    a, class_name="text-gray-700"
                                                ),
                                                class_name="flex items-center bg-gray-50 px-4 py-3 rounded-lg",
                                            ),
                                        ),
                                        class_name="grid grid-cols-2 gap-3 mb-8",
                                    ),
                                ),
                                rx.el.div(
                                    rx.el.h3(
                                        f"Reviews ({hostel.reviews_count})",
                                        class_name="text-lg font-bold text-gray-900 mb-4",
                                    ),
                                    rx.el.div(
                                        rx.foreach(
                                            StudentBookingState.current_hostel_reviews,
                                            review_item,
                                        ),
                                        class_name="bg-white border border-gray-200 rounded-xl p-6",
                                    ),
                                ),
                            ),
                            class_name="lg:col-span-2",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.h3(
                                    "Available Rooms",
                                    class_name="text-xl font-bold text-gray-900 mb-6",
                                ),
                                rx.el.div(
                                    rx.foreach(
                                        StudentBookingState.current_hostel_rooms,
                                        room_type_card,
                                    ),
                                    class_name="space-y-4",
                                ),
                                class_name="bg-gray-50 p-6 rounded-2xl sticky top-4",
                            ),
                            class_name="lg:col-span-1",
                        ),
                        class_name="grid grid-cols-1 lg:grid-cols-3 gap-12",
                    ),
                ),
                rx.el.div("Loading...", class_name="p-10 text-center"),
            ),
            class_name=rx.cond(
                AuthState.is_authenticated,
                "flex-1 ml-0 md:ml-64 min-h-screen bg-gray-50 p-4 md:p-8 transition-all duration-300",
                "flex-1 min-h-screen bg-gray-50 p-4 md:p-8 transition-all duration-300",
            ),
        ),
        class_name="flex min-h-screen font-['Inter']",
    )