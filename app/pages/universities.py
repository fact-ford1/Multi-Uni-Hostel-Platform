import reflex as rx
from app.components.layout import layout
from app.states.university_state import UniversityState
from app.models import University


def university_row(uni: University) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(
                    rx.cond(
                        uni.logo_url,
                        rx.image(
                            src=uni.logo_url,
                            class_name="h-10 w-10 rounded-full object-cover",
                        ),
                        rx.icon(
                            "graduation-cap",
                            class_name="h-10 w-10 p-2 bg-indigo-100 text-indigo-600 rounded-full",
                        ),
                    ),
                    rx.el.div(
                        rx.el.div(uni.name, class_name="font-medium text-gray-900"),
                        rx.el.div(uni.location, class_name="text-gray-500 text-sm"),
                        class_name="ml-4",
                    ),
                    class_name="flex items-center",
                ),
                class_name="px-6 py-4 whitespace-nowrap",
            )
        ),
        rx.el.td(
            uni.description,
            class_name="px-6 py-4 text-sm text-gray-500 max-w-xs truncate",
        ),
        rx.el.td(
            uni.created_at.to_string(),
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.button(
                    rx.icon("pencil", class_name="w-4 h-4"),
                    on_click=lambda: UniversityState.open_edit_modal(uni),
                    class_name="text-indigo-600 hover:text-indigo-900 mr-3",
                ),
                rx.el.button(
                    rx.icon("trash-2", class_name="w-4 h-4"),
                    on_click=lambda: UniversityState.delete_university(uni.name),
                    class_name="text-red-600 hover:text-red-900",
                ),
                class_name="flex items-center",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right text-sm font-medium",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def universities_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "University Management",
                    class_name="text-2xl font-bold text-gray-900",
                ),
                rx.el.button(
                    rx.icon("plus", class_name="w-5 h-5 mr-2"),
                    "Add University",
                    on_click=UniversityState.open_add_modal,
                    class_name="inline-flex items-center px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium rounded-lg transition-colors shadow-sm",
                ),
                class_name="flex justify-between items-center mb-6",
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "Name & Location",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Description",
                                class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                            ),
                            rx.el.th(
                                "Date Added",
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
                        rx.foreach(UniversityState.universities, university_row),
                        class_name="bg-white divide-y divide-gray-200",
                    ),
                    class_name="min-w-full divide-y divide-gray-200",
                ),
                class_name="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
            ),
            rx.cond(
                UniversityState.is_modal_open,
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.h3(
                                rx.cond(
                                    UniversityState.editing_uni_name != "",
                                    "Edit University",
                                    "Add University",
                                ),
                                class_name="text-lg font-medium leading-6 text-gray-900",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.el.label(
                                        "University Name",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    rx.el.input(
                                        on_change=UniversityState.set_form_name,
                                        class_name="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:ring-indigo-500 focus:border-indigo-500",
                                        default_value=UniversityState.form_name,
                                    ),
                                    class_name="mb-4",
                                ),
                                rx.cond(
                                    UniversityState.editing_uni_name != "",
                                    rx.el.div(
                                        rx.el.label(
                                            "URL Slug",
                                            class_name="block text-sm font-medium text-gray-700 mb-1",
                                        ),
                                        rx.el.div(
                                            rx.el.span(
                                                "unihostel.app/",
                                                class_name="text-gray-500 mr-1",
                                            ),
                                            rx.el.span(
                                                UniversityState.form_slug,
                                                class_name="font-medium text-gray-900",
                                            ),
                                            class_name="px-3 py-2 bg-gray-50 border border-gray-300 rounded-md text-sm flex items-center",
                                        ),
                                        class_name="mb-4",
                                    ),
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Location",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    rx.el.input(
                                        on_change=UniversityState.set_form_location,
                                        class_name="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:ring-indigo-500 focus:border-indigo-500",
                                        default_value=UniversityState.form_location,
                                    ),
                                    class_name="mb-4",
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Logo URL",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    rx.el.input(
                                        on_change=UniversityState.set_form_logo_url,
                                        class_name="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:ring-indigo-500 focus:border-indigo-500",
                                        default_value=UniversityState.form_logo_url,
                                    ),
                                    class_name="mb-4",
                                ),
                                rx.el.div(
                                    rx.el.label(
                                        "Description",
                                        class_name="block text-sm font-medium text-gray-700 mb-1",
                                    ),
                                    rx.el.textarea(
                                        on_change=UniversityState.set_form_description,
                                        class_name="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:ring-indigo-500 focus:border-indigo-500",
                                        rows="3",
                                        default_value=UniversityState.form_description,
                                    ),
                                    class_name="mb-4",
                                ),
                                rx.cond(
                                    UniversityState.editing_uni_name == "",
                                    rx.el.label(
                                        rx.el.input(
                                            type="checkbox",
                                            on_change=UniversityState.set_auto_generate_admin,
                                            default_checked=UniversityState.auto_generate_admin,
                                            class_name="w-4 h-4 text-indigo-600 border-gray-300 rounded focus:ring-indigo-500 mr-2",
                                        ),
                                        rx.el.span(
                                            "Auto-generate university admin credentials",
                                            class_name="text-sm text-gray-700",
                                        ),
                                        class_name="flex items-center mt-2 mb-4 p-3 bg-indigo-50 rounded-md border border-indigo-100",
                                    ),
                                ),
                                class_name="mt-4",
                            ),
                            rx.el.div(
                                rx.el.button(
                                    "Cancel",
                                    on_click=UniversityState.close_modal,
                                    class_name="mr-3 inline-flex justify-center px-4 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md shadow-sm hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500",
                                ),
                                rx.el.button(
                                    "Save",
                                    on_click=UniversityState.save_university,
                                    class_name="inline-flex justify-center px-4 py-2 text-sm font-medium text-white bg-indigo-600 border border-transparent rounded-md shadow-sm hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500",
                                ),
                                class_name="mt-6 flex justify-end",
                            ),
                            class_name="bg-white px-4 pt-5 pb-4 sm:p-6 sm:pb-4",
                        ),
                        class_name="relative inline-block align-bottom bg-white rounded-lg text-left overflow-hidden shadow-xl transform transition-all sm:my-8 sm:align-middle sm:max-w-lg w-full",
                    ),
                    class_name="fixed inset-0 z-50 flex items-center justify-center bg-gray-500 bg-opacity-75 transition-opacity",
                ),
            ),
        )
    )