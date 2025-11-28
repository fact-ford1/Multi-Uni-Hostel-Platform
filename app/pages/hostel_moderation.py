import reflex as rx
from app.components.layout import layout
from app.states.super_admin_state import SuperAdminState


def pending_hostel_card(hostel: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    hostel["name"], class_name="text-lg font-bold text-gray-900 mb-1"
                ),
                rx.el.div(
                    rx.icon("graduation-cap", class_name="w-4 h-4 text-gray-400 mr-1"),
                    rx.el.span(
                        hostel["university"], class_name="text-sm text-gray-600"
                    ),
                    class_name="flex items-center mb-2",
                ),
                rx.el.div(
                    rx.icon("map-pin", class_name="w-4 h-4 text-gray-400 mr-1"),
                    rx.el.span(hostel["address"], class_name="text-sm text-gray-500"),
                    class_name="flex items-center mb-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            "Capacity:", class_name="text-xs text-gray-500 mr-1"
                        ),
                        rx.el.span(
                            f"{hostel['capacity']} beds",
                            class_name="text-sm font-medium text-gray-900",
                        ),
                        class_name="flex items-baseline",
                    ),
                    rx.el.div(
                        rx.el.span("Price:", class_name="text-xs text-gray-500 mr-1"),
                        rx.el.span(
                            hostel["price_range"],
                            class_name="text-sm font-medium text-indigo-600",
                        ),
                        class_name="flex items-baseline",
                    ),
                    class_name="flex justify-between mb-4 p-3 bg-gray-50 rounded-lg",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            "Submitted by:", class_name="text-xs text-gray-500 block"
                        ),
                        rx.el.span(
                            hostel["submitted_by"], class_name="text-xs text-gray-900"
                        ),
                    ),
                    rx.el.div(
                        rx.el.span(
                            "Date:", class_name="text-xs text-gray-500 block text-right"
                        ),
                        rx.el.span(
                            hostel["date"],
                            class_name="text-xs text-gray-900 text-right",
                        ),
                    ),
                    class_name="flex justify-between items-center border-t border-gray-100 pt-3 mb-4",
                ),
            ),
            rx.el.button(
                rx.icon("image", class_name="w-4 h-4 mr-2"),
                "View Authenticity Proof",
                on_click=lambda: SuperAdminState.open_proof_modal(
                    hostel["image_proof"], hostel["name"]
                ),
                class_name="w-full flex items-center justify-center px-4 py-2 bg-white border border-gray-300 rounded-lg text-sm font-medium text-gray-700 hover:bg-gray-50 mb-4",
            ),
            rx.el.div(
                rx.el.button(
                    "Reject",
                    on_click=lambda: SuperAdminState.reject_hostel(hostel["name"]),
                    class_name="flex-1 px-4 py-2 bg-white border border-red-200 text-red-600 rounded-lg text-sm font-medium hover:bg-red-50 mr-2",
                ),
                rx.el.button(
                    "Approve Listing",
                    on_click=lambda: SuperAdminState.approve_hostel(hostel["name"]),
                    class_name="flex-1 px-4 py-2 bg-green-600 text-white rounded-lg text-sm font-medium hover:bg-green-700 shadow-sm",
                ),
                class_name="flex",
            ),
            class_name="p-5",
        ),
        class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden hover:shadow-md transition-shadow",
    )


def proof_modal() -> rx.Component:
    return rx.cond(
        SuperAdminState.is_proof_modal_open,
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.h3(
                            f"Proof for {SuperAdminState.current_proof_title}",
                            class_name="text-lg font-bold text-gray-900",
                        ),
                        rx.el.button(
                            rx.icon("x", class_name="w-5 h-5"),
                            on_click=SuperAdminState.close_proof_modal,
                            class_name="text-gray-400 hover:text-gray-500",
                        ),
                        class_name="flex justify-between items-center mb-4",
                    ),
                    rx.image(
                        src=SuperAdminState.current_proof_image,
                        class_name="w-full rounded-lg border border-gray-200",
                    ),
                    rx.el.p(
                        "Verify this image matches the submitted hostel location and details.",
                        class_name="text-sm text-gray-500 mt-4 text-center",
                    ),
                    class_name="bg-white p-6 rounded-xl shadow-xl max-w-lg w-full",
                ),
                class_name="relative w-full max-w-lg",
            ),
            class_name="fixed inset-0 z-[70] flex items-center justify-center bg-black/70 backdrop-blur-sm",
        ),
    )


def hostel_moderation_page() -> rx.Component:
    return layout(
        rx.el.div(
            proof_modal(),
            rx.el.div(
                rx.el.h1(
                    "Hostel Moderation", class_name="text-2xl font-bold text-gray-900"
                ),
                rx.el.p(
                    "Review and verify pending hostel submissions from all universities.",
                    class_name="text-sm text-gray-500 mt-1",
                ),
                class_name="mb-8",
            ),
            rx.cond(
                SuperAdminState.pending_hostels,
                rx.el.div(
                    rx.foreach(SuperAdminState.pending_hostels, pending_hostel_card),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
                ),
                rx.el.div(
                    rx.icon("check_check", class_name="w-16 h-16 text-green-500 mb-4"),
                    rx.el.h3(
                        "All caught up!", class_name="text-xl font-bold text-gray-900"
                    ),
                    rx.el.p(
                        "There are no pending hostels to review at this time.",
                        class_name="text-gray-500 mt-2",
                    ),
                    class_name="flex flex-col items-center justify-center py-20 bg-white rounded-xl border border-gray-200 border-dashed",
                ),
            ),
        )
    )