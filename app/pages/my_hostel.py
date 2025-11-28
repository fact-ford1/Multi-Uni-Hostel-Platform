import reflex as rx
from app.components.layout import layout
from app.states.hostel_state import HostelState
from app.pages.dashboard import stat_card


def my_hostel_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "My Hostel Dashboard", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.button(
                    rx.icon("pencil", class_name="w-4 h-4 mr-2"),
                    "Edit Details",
                    on_click=lambda: HostelState.open_edit_hostel_modal(
                        HostelState.my_hostel
                    ),
                    class_name="inline-flex items-center px-4 py-2 bg-white border border-gray-300 text-gray-700 text-sm font-medium rounded-lg hover:bg-gray-50 shadow-sm",
                ),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.cond(
                HostelState.my_hostel,
                rx.el.div(
                    rx.el.div(
                        stat_card("Occupancy Rate", "85%", "users", "blue"),
                        stat_card("Pending Bookings", "4", "clock", "orange"),
                        stat_card("Maintenance Issues", "2", "wrench", "red"),
                        stat_card("Monthly Revenue", "$12,450", "dollar-sign", "green"),
                        class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.image(
                                src=HostelState.my_hostel.image_urls[0],
                                class_name="w-full h-64 object-cover rounded-xl shadow-sm mb-6",
                            ),
                            rx.el.div(
                                rx.el.h2(
                                    HostelState.my_hostel.name,
                                    class_name="text-2xl font-bold text-gray-900 mb-2",
                                ),
                                rx.el.div(
                                    rx.icon(
                                        "map-pin",
                                        class_name="w-5 h-5 text-gray-500 mr-2",
                                    ),
                                    rx.el.span(
                                        HostelState.my_hostel.address,
                                        class_name="text-gray-600",
                                    ),
                                    class_name="flex items-center mb-4",
                                ),
                                rx.el.p(
                                    HostelState.my_hostel.description,
                                    class_name="text-gray-700 leading-relaxed mb-6",
                                ),
                                rx.el.div(
                                    rx.el.h3(
                                        "Amenities",
                                        class_name="text-lg font-semibold text-gray-900 mb-3",
                                    ),
                                    rx.el.div(
                                        rx.foreach(
                                            HostelState.my_hostel.amenities,
                                            lambda a: rx.el.span(
                                                a,
                                                class_name="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-indigo-50 text-indigo-700",
                                            ),
                                        ),
                                        class_name="flex flex-wrap gap-2",
                                    ),
                                    class_name="mb-8",
                                ),
                                rx.el.div(
                                    rx.el.h3(
                                        "Gallery",
                                        class_name="text-lg font-semibold text-gray-900 mb-3",
                                    ),
                                    rx.el.div(
                                        rx.foreach(
                                            HostelState.my_hostel.image_urls,
                                            lambda url: rx.image(
                                                src=url,
                                                class_name="h-24 w-32 object-cover rounded-lg shadow-sm border border-gray-100",
                                            ),
                                        ),
                                        class_name="flex gap-4 overflow-x-auto pb-2",
                                    ),
                                ),
                                class_name="bg-white p-8 rounded-xl shadow-sm border border-gray-200",
                            ),
                        )
                    ),
                ),
                rx.el.div(
                    "No hostel assigned to your account.",
                    class_name="text-center text-gray-500 mt-10",
                ),
            ),
            rx.cond(
                HostelState.is_hostel_modal_open,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                "Edit Hostel Details",
                                class_name="text-lg font-medium leading-6 text-gray-900 mb-4",
                            ),
                            rx.el.div(
                                rx.el.input(
                                    placeholder="Hostel Name",
                                    on_change=HostelState.set_form_name,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=HostelState.form_name,
                                ),
                                rx.el.input(
                                    placeholder="Address",
                                    on_change=HostelState.set_form_address,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=HostelState.form_address,
                                ),
                                rx.el.textarea(
                                    placeholder="Description",
                                    on_change=HostelState.set_form_description,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    rows="3",
                                    default_value=HostelState.form_description,
                                ),
                                rx.el.textarea(
                                    placeholder="Amenities (comma separated)",
                                    on_change=HostelState.set_form_amenities,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    rows="2",
                                    default_value=HostelState.form_amenities,
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Image Gallery URLs",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    rx.el.textarea(
                                        placeholder="Image URLs (one per line)",
                                        on_change=HostelState.set_form_image_urls,
                                        class_name="w-full px-3 py-2 border border-gray-300 rounded-md font-mono text-sm",
                                        rows="4",
                                        default_value=HostelState.form_image_urls,
                                    ),
                                    class_name="mt-3",
                                ),
                            ),
                            rx.el.div(
                                rx.el.button(
                                    "Cancel",
                                    on_click=HostelState.close_hostel_modal,
                                    class_name="mr-3 px-4 py-2 text-sm text-gray-700 border rounded-md hover:bg-gray-50",
                                ),
                                rx.el.button(
                                    "Save Changes",
                                    on_click=HostelState.save_hostel,
                                    class_name="px-4 py-2 text-sm text-white bg-indigo-600 rounded-md hover:bg-indigo-700",
                                ),
                                class_name="flex justify-end mt-4",
                            ),
                            class_name="bg-white p-6 rounded-lg shadow-xl max-w-lg w-full",
                        ),
                        class_name="relative bg-white rounded-lg",
                    ),
                    class_name="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-50",
                ),
            ),
        )
    )