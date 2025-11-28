import reflex as rx
from app.states.super_admin_state import SuperAdminState


def credential_field(label: str, value: str) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="block text-xs font-medium text-gray-500 uppercase tracking-wider mb-1",
        ),
        rx.el.div(
            rx.el.span(value, class_name="font-mono text-sm text-gray-900 select-all"),
            rx.el.button(
                rx.icon("copy", class_name="w-4 h-4 text-gray-400 hover:text-gray-600"),
                on_click=rx.set_clipboard(value),
                class_name="ml-2 p-1 rounded hover:bg-gray-100",
            ),
            class_name="flex items-center justify-between p-3 bg-gray-50 rounded-lg border border-gray-200",
        ),
        class_name="mb-4",
    )


def credential_modal() -> rx.Component:
    return rx.cond(
        SuperAdminState.credential_modal_open,
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "key",
                                class_name="w-12 h-12 text-indigo-600 bg-indigo-100 rounded-full p-3 mb-4 mx-auto",
                            ),
                            class_name="text-center",
                        ),
                        rx.el.h3(
                            "Credentials Generated",
                            class_name="text-xl font-bold text-gray-900 text-center mb-2",
                        ),
                        rx.el.p(
                            f"New credentials for {SuperAdminState.generated_credentials['entity']}",
                            class_name="text-center text-sm text-gray-500 mb-6",
                        ),
                        rx.el.div(
                            credential_field(
                                "Login URL",
                                SuperAdminState.generated_credentials["login_url"],
                            ),
                            credential_field(
                                "Username",
                                SuperAdminState.generated_credentials["username"],
                            ),
                            credential_field(
                                "Password",
                                SuperAdminState.generated_credentials["password"],
                            ),
                            class_name="bg-white p-1 rounded-xl",
                        ),
                        rx.el.div(
                            rx.icon(
                                "flag_triangle_right",
                                class_name="w-5 h-5 text-yellow-500 mr-2",
                            ),
                            rx.el.p(
                                "Copy these now. They will not be shown again.",
                                class_name="text-xs text-yellow-700",
                            ),
                            class_name="flex items-center p-3 bg-yellow-50 border border-yellow-100 rounded-lg mb-6",
                        ),
                        rx.el.div(
                            rx.el.button(
                                rx.icon("download", class_name="w-4 h-4 mr-2"),
                                "Download PDF",
                                class_name="flex-1 flex items-center justify-center px-4 py-2 bg-white border border-gray-300 rounded-lg text-sm font-medium text-gray-700 hover:bg-gray-50",
                            ),
                            rx.el.button(
                                rx.icon("mail", class_name="w-4 h-4 mr-2"),
                                "Email Credentials",
                                class_name="flex-1 flex items-center justify-center px-4 py-2 bg-white border border-gray-300 rounded-lg text-sm font-medium text-gray-700 hover:bg-gray-50",
                            ),
                            class_name="flex gap-3 mb-4",
                        ),
                        rx.el.button(
                            "Done",
                            on_click=SuperAdminState.close_credential_modal,
                            class_name="w-full px-4 py-2 bg-indigo-600 text-white rounded-lg text-sm font-medium hover:bg-indigo-700",
                        ),
                        class_name="p-6",
                    ),
                    class_name="bg-white rounded-2xl shadow-xl max-w-md w-full overflow-hidden",
                ),
                class_name="relative w-full max-w-md px-4",
            ),
            class_name="fixed inset-0 z-[60] flex items-center justify-center bg-black/60 backdrop-blur-sm",
        ),
    )