import reflex as rx
from app.components.layout import layout
from app.states.hostel_state import HostelState
from app.states.university_state import UniversityState
from app.models import Hostel
from app.components.map_picker import map_picker


def hostel_row(hostel: Hostel) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(hostel.name, class_name="font-medium text-gray-900"),
                rx.el.div(hostel.address, class_name="text-xs text-gray-500"),
                class_name="flex flex-col",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(
                f"Uni ID: {hostel.university_id}",
                class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            hostel.capacity,
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", class_name="w-4 h-4"),
                    on_click=lambda: HostelState.open_edit_hostel_modal(hostel),
                    class_name="text-indigo-600 hover:text-indigo-900 mr-3",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="w-4 h-4"),
                    on_click=lambda: HostelState.delete_hostel(hostel.name),
                    class_name="text-red-600 hover:text-red-900",
                ),
                class_name="flex items-center",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def hostels_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1("All Hostels", class_name="text-2xl font-bold text-gray-900"),
                rx.el.button(
                    rx.icon("plus", class_name="w-5 h-5 mr-2"),
                    "Add Hostel",
                    on_click=HostelState.open_add_hostel_modal,
                    class_name="inline-flex items-center px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium rounded-lg transition-colors shadow-sm",
                ),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "Hostel Name",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "University",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Capacity",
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
                        rx.foreach(HostelState.hostels, hostel_row),
                        class_name="bg-white divide-y divide-gray-200",
                    ),
                    class_name="min-w-full divide-y divide-gray-200",
                ),
                class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
            ),
            rx.cond(
                HostelState.is_hostel_modal_open,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                rx.cond(
                                    HostelState.editing_hostel_name != "",
                                    "Edit Hostel",
                                    "Add Hostel",
                                ),
                                class_name="text-lg font-medium leading-6 text-gray-900 mb-4",
                            ),
                            rx.el.div(
                                rx.el.input(
                                    placeholder="Hostel Name",
                                    on_change=HostelState.set_form_name,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=HostelState.form_name,
                                ),
                                rx.el.select(
                                    rx.foreach(
                                        UniversityState.universities,
                                        lambda u, i: rx.el.option(
                                            u.name, value=(i + 1).to_string()
                                        ),
                                    ),
                                    placeholder="Select University",
                                    on_change=HostelState.set_form_uni_id,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=HostelState.form_uni_id,
                                ),
                                rx.el.input(
                                    placeholder="Address",
                                    on_change=HostelState.set_form_address,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=HostelState.form_address,
                                ),
                                rx.el.input(
                                    placeholder="Total Capacity",
                                    type="number",
                                    on_change=HostelState.set_form_capacity,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md",
                                    default_value=HostelState.form_capacity,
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
                                rx.el.textarea(
                                    placeholder="Image URLs (one per line)",
                                    on_change=HostelState.set_form_image_urls,
                                    class_name="w-full mb-3 px-3 py-2 border border-gray-300 rounded-md font-mono text-sm",
                                    rows="3",
                                    default_value=HostelState.form_image_urls,
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Location",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    map_picker(),
                                    class_name="mb-4",
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Verification Proof (Optional)",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    rx.el.input(
                                        placeholder="URL to ownership document image",
                                        on_change=HostelState.set_form_proof_url,
                                        default_value=HostelState.form_proof_url,
                                        class_name="w-full mb-1 px-3 py-2 border border-gray-300 rounded-md text-sm",
                                    ),
                                    rx.el.p(
                                        "Upload a document proving ownership to get the verified badge.",
                                        class_name="text-xs text-gray-500",
                                    ),
                                    class_name="mb-4 bg-indigo-50 p-3 rounded-md border border-indigo-100",
                                ),
                            ),
                            rx.el.div(
                                rx.el.button(
                                    "Cancel",
                                    on_click=HostelState.close_hostel_modal,
                                    class_name="mr-3 px-4 py-2 text-sm text-gray-700 border rounded-md hover:bg-gray-50",
                                ),
                                rx.el.button(
                                    "Save Hostel",
                                    on_click=HostelState.save_hostel,
                                    class_name="px-4 py-2 text-sm text-white bg-indigo-600 rounded-md hover:bg-indigo-700",
                                ),
                                class_name="flex justify-end mt-4",
                            ),
                            class_name="bg-white p-6 rounded-lg shadow-xl max-w-lg w-full max-h-[90vh] overflow-y-auto",
                        ),
                        class_name="relative bg-white rounded-lg",
                    ),
                    class_name="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-50",
                ),
            ),
        )
    )