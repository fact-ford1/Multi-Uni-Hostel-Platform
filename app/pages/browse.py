import reflex as rx
from app.components.layout import layout
from app.states.student_booking_state import StudentBookingState
from app.states.university_state import UniversityState
from app.models import Hostel


def rating_stars(rating: float) -> rx.Component:
    return rx.el.div(
        rx.icon("star", class_name="w-4 h-4 text-yellow-400 fill-current"),
        rx.el.span(f"{rating}", class_name="ml-1 text-sm font-medium text-gray-600"),
        class_name="flex items-center",
    )


def availability_indicator(capacity: int) -> rx.Component:
    percentage = rx.cond(capacity > 100, 60, rx.cond(capacity > 50, 30, 10))
    color = rx.cond(
        percentage > 50,
        "bg-green-500",
        rx.cond(percentage > 20, "bg-yellow-500", "bg-red-500"),
    )
    text = rx.cond(
        percentage > 50,
        "Available",
        rx.cond(percentage > 20, "Filling Fast", "Almost Full"),
    )
    return rx.el.div(
        rx.el.div(class_name=f"w-2.5 h-2.5 rounded-full {color} mr-2"),
        rx.el.span(text, class_name="text-xs font-medium text-gray-500"),
        class_name="flex items-center",
    )


def hostel_card(hostel: Hostel) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.image(src=hostel.image_urls[0], class_name="w-full h-48 object-cover"),
            rx.el.button(
                rx.cond(
                    StudentBookingState.favorites.contains(hostel.name),
                    rx.icon("heart", class_name="w-5 h-5 text-red-500 fill-current"),
                    rx.icon("heart", class_name="w-5 h-5 text-white"),
                ),
                on_click=lambda: StudentBookingState.toggle_favorite(hostel.name),
                class_name="absolute top-3 right-3 p-2 rounded-full bg-black/30 hover:bg-black/50 transition-colors backdrop-blur-sm",
            ),
            class_name="relative",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h3(hostel.name, class_name="text-lg font-bold text-gray-900"),
                    rx.cond(
                        hostel.is_verified,
                        rx.icon(
                            "badge-check",
                            class_name="w-5 h-5 text-blue-500 ml-1 fill-blue-50",
                        ),
                    ),
                    class_name="flex items-center mb-1",
                ),
                rx.el.div(
                    rx.icon("map-pin", class_name="w-4 h-4 text-gray-400 mr-1"),
                    rx.el.span(
                        f"{hostel.distance_from_campus} from campus",
                        class_name="text-xs text-gray-500",
                    ),
                    class_name="flex items-center mb-3",
                ),
                class_name="mb-4",
            ),
            rx.el.div(
                rating_stars(hostel.rating),
                availability_indicator(hostel.capacity),
                class_name="flex justify-between items-center mb-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.span("From", class_name="text-xs text-gray-400 block"),
                    rx.el.span(
                        f"${hostel.min_price}",
                        class_name="text-lg font-bold text-indigo-600",
                    ),
                    rx.el.span("/sem", class_name="text-xs text-gray-500"),
                ),
                rx.el.a(
                    "View Details",
                    href=f"/hostel/{hostel.name.lower().replace(' ', '-')}",
                    class_name="px-4 py-2 bg-gray-900 text-white text-sm font-medium rounded-lg hover:bg-gray-800 transition-colors",
                ),
                class_name="flex justify-between items-end pt-4 border-t border-gray-100",
            ),
            class_name="p-5",
        ),
        class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden hover:shadow-md transition-shadow",
    )


def filters_sidebar() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3("Filters", class_name="font-bold text-gray-900 mb-4"),
            rx.el.div(
                rx.el.label(
                    "Max Price / Semester",
                    class_name="text-sm font-medium text-gray-700 mb-2 block",
                ),
                rx.el.input(
                    type="range",
                    min="0",
                    max="5000",
                    step="100",
                    key="price-filter-range",
                    default_value=StudentBookingState.price_max,
                    on_change=StudentBookingState.set_price_range.throttle(300),
                    class_name="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer accent-indigo-600",
                ),
                rx.el.div(
                    rx.el.span("$0", class_name="text-xs text-gray-500"),
                    rx.el.span(
                        f"${StudentBookingState.price_max}",
                        class_name="text-xs text-gray-900 font-medium",
                    ),
                    class_name="flex justify-between mt-1",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.el.h4(
                    "Room Type", class_name="text-sm font-medium text-gray-900 mb-3"
                ),
                rx.el.div(
                    rx.foreach(
                        StudentBookingState.filter_room_types,
                        lambda item: rx.el.label(
                            rx.el.input(
                                type="checkbox",
                                default_checked=item[1],
                                on_change=lambda c: StudentBookingState.toggle_room_type(
                                    item[0], c
                                ),
                                class_name="w-4 h-4 text-indigo-600 border-gray-300 rounded focus:ring-indigo-500 mr-2",
                            ),
                            rx.el.span(item[0], class_name="text-sm text-gray-600"),
                            class_name="flex items-center mb-2",
                        ),
                    ),
                    class_name="space-y-1",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.el.h4(
                    "Amenities", class_name="text-sm font-medium text-gray-900 mb-3"
                ),
                rx.el.div(
                    rx.foreach(
                        StudentBookingState.filter_amenities,
                        lambda item: rx.el.label(
                            rx.el.input(
                                type="checkbox",
                                default_checked=item[1],
                                on_change=lambda c: StudentBookingState.toggle_amenity(
                                    item[0], c
                                ),
                                class_name="w-4 h-4 text-indigo-600 border-gray-300 rounded focus:ring-indigo-500 mr-2",
                            ),
                            rx.el.span(item[0], class_name="text-sm text-gray-600"),
                            class_name="flex items-center mb-2",
                        ),
                    ),
                    class_name="space-y-1",
                ),
            ),
            class_name="bg-white p-5 rounded-xl shadow-sm border border-gray-200",
        ),
        class_name="hidden lg:block w-64 shrink-0",
    )


def browse_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h1(
                        "Browse Hostels", class_name="text-2xl font-bold text-gray-900"
                    ),
                    rx.el.p(
                        "Find your perfect student accommodation",
                        class_name="text-gray-500 mt-1",
                    ),
                    class_name="mb-4 md:mb-0",
                ),
                rx.el.div(
                    rx.el.select(
                        rx.el.option("All Universities", value="all"),
                        rx.foreach(
                            UniversityState.universities,
                            lambda u, i: rx.el.option(
                                u.name, value=(i + 1).to_string()
                            ),
                        ),
                        on_change=StudentBookingState.set_university_filter,
                        class_name="bg-white border border-gray-300 text-gray-700 py-2 px-4 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 w-full md:w-64",
                    ),
                    class_name="flex-shrink-0",
                ),
                class_name="flex flex-col md:flex-row md:items-center justify-between mb-8",
            ),
            rx.el.div(
                filters_sidebar(),
                rx.el.div(
                    rx.el.div(
                        rx.el.input(
                            type="text",
                            placeholder="Search hostels by name or location...",
                            on_change=StudentBookingState.set_search_query.debounce(
                                300
                            ),
                            class_name="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent shadow-sm",
                        ),
                        rx.icon(
                            "search",
                            class_name="absolute left-3 top-3.5 w-5 h-5 text-gray-400",
                        ),
                        class_name="relative mb-6",
                    ),
                    rx.cond(
                        StudentBookingState.filtered_hostels,
                        rx.el.div(
                            rx.foreach(
                                StudentBookingState.filtered_hostels, hostel_card
                            ),
                            class_name="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6",
                        ),
                        rx.el.div(
                            rx.icon(
                                "search-x", class_name="w-12 h-12 text-gray-300 mb-4"
                            ),
                            rx.el.h3(
                                "No hostels found",
                                class_name="text-lg font-medium text-gray-900",
                            ),
                            rx.el.p(
                                "Try adjusting your filters or search query",
                                class_name="text-gray-500 mt-2",
                            ),
                            class_name="flex flex-col items-center justify-center py-12 bg-white rounded-xl border border-gray-200 border-dashed",
                        ),
                    ),
                    class_name="flex-1",
                ),
                class_name="flex flex-col lg:flex-row gap-8",
            ),
        )
    )