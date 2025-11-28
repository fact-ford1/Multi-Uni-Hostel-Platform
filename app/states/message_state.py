import reflex as rx
from datetime import datetime
from app.models import Message
from app.states.auth_state import AuthState


class MessageState(rx.State):
    """State for managing student-admin messages."""

    messages: list[Message] = [
        Message(
            id=1,
            sender_id="student",
            receiver_id="hostel",
            content="Hi, is the Deluxe Room available for immediate move-in?",
            timestamp=datetime.now(),
            read=True,
        ),
        Message(
            id=2,
            sender_id="hostel",
            receiver_id="student",
            content="Yes, we have one slot left. You can book it now.",
            timestamp=datetime.now(),
            read=True,
        ),
        Message(
            id=3,
            sender_id="student",
            receiver_id="hostel",
            content="Great! I'll submit my application today.",
            timestamp=datetime.now(),
            read=False,
        ),
    ]
    selected_conversation_id: str = "student"
    new_message_content: str = ""

    @rx.var
    def current_conversation(self) -> list[Message]:
        if not self.selected_conversation_id:
            return []
        current_user_id = (
            "hostel" if self.selected_conversation_id == "student" else "student"
        )
        return [
            m
            for m in self.messages
            if m.sender_id == self.selected_conversation_id
            and m.receiver_id == current_user_id
            or (
                m.sender_id == current_user_id
                and m.receiver_id == self.selected_conversation_id
            )
        ]

    @rx.event
    def select_conversation(self, user_id: str):
        self.selected_conversation_id = user_id

    @rx.event
    def set_new_message_content(self, content: str):
        self.new_message_content = content

    @rx.event
    def send_message(self):
        if not self.new_message_content.strip():
            return
        current_user = "hostel"
        new_msg = Message(
            id=len(self.messages) + 1,
            sender_id=current_user,
            receiver_id=self.selected_conversation_id,
            content=self.new_message_content,
            timestamp=datetime.now(),
            read=False,
        )
        self.messages.append(new_msg)
        self.new_message_content = ""