import reflex as rx
from app.components.layout import layout
from app.states.message_state import MessageState
from datetime import datetime


def message_bubble(message) -> rx.Component:
    is_me = message.sender_id == "hostel"
    return rx.el.div(
        rx.el.div(
            rx.el.p(
                message.content,
                class_name=f"text-sm {rx.cond(is_me, 'text-white', 'text-gray-800')}",
            ),
            rx.el.span(
                message.timestamp.to_string(),
                class_name=f"text-[10px] {rx.cond(is_me, 'text-indigo-200', 'text-gray-400')} mt-1 block text-right",
            ),
            class_name=rx.cond(
                is_me,
                "bg-indigo-600 rounded-l-xl rounded-tr-xl p-3 max-w-xs ml-auto",
                "bg-gray-100 rounded-r-xl rounded-tl-xl p-3 max-w-xs mr-auto",
            ),
        ),
        class_name="mb-4 w-full",
    )


def conversation_item(name: str, last_msg: str, active: bool) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                name[0],
                class_name="w-10 h-10 rounded-full bg-gray-200 text-gray-600 flex items-center justify-center font-bold mr-3",
            ),
            rx.el.div(
                rx.el.h4(name, class_name="text-sm font-semibold text-gray-900"),
                rx.el.p(last_msg, class_name="text-xs text-gray-500 truncate w-40"),
            ),
        ),
        class_name=rx.cond(
            active,
            "flex items-center p-3 rounded-lg bg-indigo-50 cursor-pointer border border-indigo-100",
            "flex items-center p-3 rounded-lg hover:bg-gray-50 cursor-pointer border border-transparent",
        ),
    )


def messages_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.h1("Messages", class_name="text-2xl font-bold text-gray-900 mb-6"),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.input(
                            placeholder="Search students...",
                            class_name="w-full px-4 py-2 bg-gray-50 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 mb-4",
                        ),
                        rx.el.div(
                            conversation_item(
                                "John Doe", "Great! I'll submit my app...", True
                            ),
                            conversation_item(
                                "Alice Smith", "Is the deposit refundable?", False
                            ),
                            conversation_item(
                                "Mike Johnson", "When is move-in day?", False
                            ),
                            class_name="space-y-2 overflow-y-auto max-h-[500px] pr-2",
                        ),
                        class_name="p-4 border-r border-gray-200 w-full md:w-80 shrink-0",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.el.h3(
                                    "John Doe", class_name="font-bold text-gray-900"
                                ),
                                rx.el.span(
                                    "Online",
                                    class_name="text-xs text-green-500 font-medium",
                                ),
                                class_name="border-b border-gray-200 p-4",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    MessageState.current_conversation, message_bubble
                                ),
                                class_name="flex-1 p-4 overflow-y-auto bg-white",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.el.input(
                                        placeholder="Type a message...",
                                        on_change=MessageState.set_new_message_content,
                                        class_name="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500 mr-2",
                                        default_value=MessageState.new_message_content,
                                    ),
                                    rx.el.button(
                                        rx.icon(
                                            "send", class_name="w-5 h-5 text-white"
                                        ),
                                        on_click=MessageState.send_message,
                                        class_name="p-2 bg-indigo-600 rounded-lg hover:bg-indigo-700 transition-colors",
                                    ),
                                    class_name="flex items-center p-4 border-t border-gray-200",
                                )
                            ),
                            class_name="flex flex-col h-[600px]",
                        ),
                        class_name="flex-1 flex flex-col",
                    ),
                    class_name="flex flex-col md:flex-row bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden",
                )
            ),
        )
    )