import reflex as rx
from app.models import Booking
from datetime import datetime


class BookingState(rx.State):
    """State for managing bookings."""

    bookings: list[Booking] = [
        Booking(
            id=101,
            user_id=5,
            student_name="Alice Smith",
            hostel_id=1,
            room_type="Single Deluxe",
            status="pending",
            check_in_date="2023-09-01",
            check_out_date="2024-05-30",
            total_amount=2200.0,
        ),
        Booking(
            id=102,
            user_id=6,
            student_name="Bob Jones",
            hostel_id=1,
            room_type="Double Standard",
            status="approved",
            check_in_date="2023-09-01",
            check_out_date="2023-12-20",
            total_amount=800.0,
        ),
        Booking(
            id=103,
            user_id=7,
            student_name="Charlie Day",
            hostel_id=1,
            room_type="Double Standard",
            status="rejected",
            check_in_date="2023-09-01",
            check_out_date="2024-05-30",
            total_amount=1500.0,
        ),
    ]
    filter_status: str = "all"

    @rx.var
    def filtered_bookings(self) -> list[Booking]:
        if self.filter_status == "all":
            return self.bookings
        return [b for b in self.bookings if b.status == self.filter_status]

    @rx.event
    def approve_booking(self, booking_id: int):
        for b in self.bookings:
            if b.id == booking_id:
                b.status = "approved"
                break

    @rx.event
    def reject_booking(self, booking_id: int):
        for b in self.bookings:
            if b.id == booking_id:
                b.status = "rejected"
                break

    @rx.event
    def set_filter(self, status: str):
        self.filter_status = status