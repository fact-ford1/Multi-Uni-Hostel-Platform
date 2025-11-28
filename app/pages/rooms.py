import reflex as rx
from app.components.layout import layout
from app.states.hostel_state import HostelState
from app.models import RoomType


def availability_badge(room: RoomType) -> rx.Component:
    available = room.total_slots - room.occupied_slots
    percentage = rx.cond(room.total_slots > 0, available / room.total_slots * 100, 0)
    color_class = rx.cond(
        percentage > 50,
        "bg-green-100 text-green-800",
        rx.cond(
            percentage > 20, "bg-yellow-100 text-yellow-800", "bg-red-100 text-red-800"
        ),
    )
    return rx.el.span(
        f"{available} Available",
        class_name=rx.cond(
            True,
            f"inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium {color_class}",
            "",
        ),
    )


def room_row(room: RoomType) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(room.name, class_name="font-medium text-gray-900"),
                rx.el.div(
                    room.description,
                    class_name="text-xs text-gray-500 max-w-xs truncate",
                ),
                class_name="flex flex-col",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.span(
                    f"${room.price_per_semester}/sem", class_name="block text-sm"
                ),
                rx.el.span(
                    f"${room.price_per_year}/yr",
                    class_name="block text-xs text-gray-500",
                ),
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.div(
                    f"{room.occupied_slots} / {room.total_slots}",
                    class_name="text-sm text-gray-900 font-medium mb-1",
                ),
                rx.el.div(
                    rx.el.div(
                        class_name="bg-indigo-600 h-1.5 rounded-full",
                        style={
                            "width": f"{rx.cond(room.total_slots > 0, room.occupied_slots / room.total_slots * 100, 0)}%"
                        },
                    ),
                    class_name="w-full bg-gray-200 rounded-full h-1.5",
                ),
                class_name="w-32",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(availability_badge(room), class_name="px-6 py-4 whitespace-nowrap"),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", class_name="w-4 h-4"),
                    on_click=lambda: HostelState.open_edit_room_modal(room),
                    class_name="text-indigo-600 hover:text-indigo-900 mr-3",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="w-4 h-4"),
                    on_click=lambda: HostelState.delete_room(room.name),
                    class_name="text-red-600 hover:text-red-900",
                ),
                class_name="flex items-center",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def rooms_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Room Management", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.button(
                    rx.icon("plus", class_name="w-5 h-5 mr-2"),
                    "Add Room Type",
                    on_click=HostelState.open_add_room_modal,
                    class_name="inline-flex items-center px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium rounded-lg transition-colors shadow-sm",
                ),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "Room Type",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Pricing",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Capacity",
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
                        rx.foreach(HostelState.my_rooms, room_row),
                        class_name="bg-white divide-y divide-gray-200",
                    ),
                    class_name="min-w-full divide-y divide-gray-200",
                ),
                class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
            ),
            rx.cond(
                HostelState.is_room_modal_open,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                rx.cond(
                                    HostelState.editing_room_name != "",
                                    "Edit Room Type",
                                    "Add Room Type",
                                ),
                                class_name="text-lg font-medium leading-6 text-gray-900 mb-4",
                            ),
                            rx.el.div(
                                rx.el.input(
                                    placeholder="Room Name (e.g. Single Deluxe)",
                                    on_change=HostelState.set_room_form_name,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=HostelState.room_form_name,
                                ),
                                rx.el.textarea(
                                    placeholder="Description",
                                    on_change=HostelState.set_room_form_desc,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    rows="2",
                                    default_value=HostelState.room_form_desc,
                                ),
                                rx.el.div(
                                    rx.el.div(
                                        rx.el.label(
                                            "Price / Semester",
                                            class_name="text-xs text-gray-500",
                                        ),
                                        rx.el.input(
                                            type="number",
                                            on_change=HostelState.set_room_form_price_sem,
                                            class_name="w-full px-3 py-2 border border-gray-300 rounded-md",
                                            default_value=HostelState.room_form_price_sem,
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.el.label(
                                            "Price / Year",
                                            class_name="text-xs text-gray-500",
                                        ),
                                        rx.el.input(
                                            type="number",
                                            on_change=HostelState.set_room_form_price_year,
                                            class_name="w-full px-3 py-2 border border-gray-300 rounded-md",
                                            default_value=HostelState.room_form_price_year,
                                        ),
                                    ),
                                    class_name="grid grid-cols-2 gap-3 mb-3",
                                ),
                                rx.el.div(
                                    rx.el.div(
                                        rx.el.label(
                                            "Total Slots",
                                            class_name="text-xs text-gray-500",
                                        ),
                                        rx.el.input(
                                            type="number",
                                            on_change=HostelState.set_room_form_slots,
                                            class_name="w-full px-3 py-2 border border-gray-300 rounded-md",
                                            default_value=HostelState.room_form_slots,
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.el.label(
                                            "Occupied",
                                            class_name="text-xs text-gray-500",
                                        ),
                                        rx.el.input(
                                            type="number",
                                            on_change=HostelState.set_room_form_occupied,
                                            class_name="w-full px-3 py-2 border border-gray-300 rounded-md",
                                            default_value=HostelState.room_form_occupied,
                                        ),
                                    ),
                                    class_name="grid grid-cols-2 gap-3",
                                ),
                            ),
                            rx.el.div(
                                rx.el.button(
                                    "Cancel",
                                    on_click=HostelState.close_room_modal,
                                    class_name="mr-3 px-4 py-2 text-sm text-gray-700 border rounded-md hover:bg-gray-50",
                                ),
                                rx.el.button(
                                    "Save Room",
                                    on_click=HostelState.save_room,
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