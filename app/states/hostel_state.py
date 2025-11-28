import reflex as rx
from typing import Optional
from app.models import Hostel, RoomType, University
from app.states.university_state import UniversityState
from datetime import datetime


class HostelState(rx.State):
    """State for managing hostels and room types."""

    hostels: list[Hostel] = [
        Hostel(
            name="Sunset Villa",
            university_id=1,
            address="123 College Road",
            description="Luxury student accommodation with modern amenities.",
            capacity=150,
            admin_id=1,
            amenities=["WiFi", "AC", "Gym", "Study Room"],
            image_urls=["/placeholder.svg", "/placeholder.svg"],
        ),
        Hostel(
            name="Green Wood Hostel",
            university_id=1,
            address="45 Park Avenue",
            description="Eco-friendly hostel surrounded by nature.",
            capacity=80,
            admin_id=2,
            amenities=["WiFi", "Garden", "Bicycle Parking"],
            image_urls=["/placeholder.svg"],
        ),
    ]
    room_types: list[RoomType] = [
        RoomType(
            hostel_id=1,
            name="Single Deluxe",
            description="Private room with ensuite bathroom.",
            price_per_semester=1200.0,
            price_per_year=2200.0,
            total_slots=20,
            occupied_slots=18,
        ),
        RoomType(
            hostel_id=1,
            name="Double Standard",
            description="Shared room for two students.",
            price_per_semester=800.0,
            price_per_year=1500.0,
            total_slots=50,
            occupied_slots=25,
        ),
        RoomType(
            hostel_id=2,
            name="Shared Dorm",
            description="Affordable 4-bed dormitory.",
            price_per_semester=500.0,
            price_per_year=900.0,
            total_slots=80,
            occupied_slots=10,
        ),
    ]
    is_hostel_modal_open: bool = False
    editing_hostel_name: str = ""
    form_name: str = ""
    form_uni_id: str = "1"
    form_address: str = ""
    form_description: str = ""
    form_capacity: str = "0"
    form_amenities: str = ""
    form_image_urls: str = ""
    form_lat: float = 51.505
    form_lng: float = -0.09
    form_proof_url: str = ""
    is_room_modal_open: bool = False
    editing_room_name: str = ""
    room_form_name: str = ""
    room_form_desc: str = ""
    room_form_price_sem: str = "0"
    room_form_price_year: str = "0"
    room_form_slots: str = "0"
    room_form_occupied: str = "0"
    notifications: list[dict] = [
        {
            "id": 1,
            "title": "Low Availability",
            "message": "Sunset Villa is at 85% capacity.",
            "type": "warning",
            "read": False,
        },
        {
            "id": 2,
            "title": "New Booking",
            "message": "John Doe requested a Single Deluxe room.",
            "type": "info",
            "read": False,
        },
        {
            "id": 3,
            "title": "Approval Pending",
            "message": "Hostel listing update pending Super Admin approval.",
            "type": "info",
            "read": True,
        },
    ]
    occupancy_data: list[dict] = [
        {"name": "Sunset Villa", "occupied": 135, "total": 150, "fill": "#4F46E5"},
        {"name": "Green Wood", "occupied": 40, "total": 80, "fill": "#10B981"},
    ]
    revenue_data: list[dict] = [
        {"month": "Jan", "revenue": 12000},
        {"month": "Feb", "revenue": 15000},
        {"month": "Mar", "revenue": 18000},
        {"month": "Apr", "revenue": 16000},
        {"month": "May", "revenue": 21000},
        {"month": "Jun", "revenue": 25000},
    ]

    @rx.var
    def unread_notifications_count(self) -> int:
        return len([n for n in self.notifications if not n["read"]])

    @rx.event
    def mark_all_read(self):
        for n in self.notifications:
            n["read"] = True

    @rx.event
    def set_form_location(self, lat: float, lng: float):
        self.form_lat = lat
        self.form_lng = lng

    @rx.event
    def set_form_proof_url(self, url: str):
        self.form_proof_url = url

    @rx.var
    def my_hostel(self) -> Optional[Hostel]:
        """Get the hostel assigned to the current admin (mocked as first hostel for now)."""
        if self.hostels:
            return self.hostels[0]
        return None

    @rx.var
    def my_rooms(self) -> list[RoomType]:
        """Get rooms for my hostel."""
        return [r for r in self.room_types if r.hostel_id == 1]

    @rx.event
    def open_add_hostel_modal(self):
        self.editing_hostel_name = ""
        self.form_name = ""
        self.form_uni_id = "1"
        self.form_address = ""
        self.form_description = ""
        self.form_capacity = "0"
        self.form_amenities = ""
        self.form_image_urls = ""
        self.form_lat = 51.505
        self.form_lng = -0.09
        self.form_proof_url = ""
        self.is_hostel_modal_open = True

    @rx.event
    def open_edit_hostel_modal(self, hostel: Hostel):
        self.editing_hostel_name = hostel.name
        self.form_name = hostel.name
        self.form_uni_id = str(hostel.university_id)
        self.form_address = hostel.address
        self.form_description = hostel.description
        self.form_capacity = str(hostel.capacity)
        self.form_amenities = ", ".join(hostel.amenities)
        self.form_image_urls = """
""".join(hostel.image_urls)
        self.form_lat = hostel.lat if hostel.lat else 51.505
        self.form_lng = hostel.lng if hostel.lng else -0.09
        self.form_proof_url = hostel.verification_proof or ""
        self.is_hostel_modal_open = True

    @rx.event
    def close_hostel_modal(self):
        self.is_hostel_modal_open = False

    @rx.event
    def save_hostel(self):
        amenities_list = [
            a.strip() for a in self.form_amenities.split(",") if a.strip()
        ]
        images_list = [
            i.strip()
            for i in self.form_image_urls.split("""
""")
            if i.strip()
        ]
        new_hostel = Hostel(
            name=self.form_name,
            university_id=int(self.form_uni_id) if self.form_uni_id.isdigit() else 1,
            address=self.form_address,
            description=self.form_description,
            capacity=int(self.form_capacity) if self.form_capacity.isdigit() else 0,
            amenities=amenities_list,
            image_urls=images_list,
            created_at=datetime.now(),
            lat=self.form_lat,
            lng=self.form_lng,
            verification_proof=self.form_proof_url,
            is_verified=True if self.form_proof_url else False,
        )
        if self.editing_hostel_name:
            for i, h in enumerate(self.hostels):
                if h.name == self.editing_hostel_name:
                    new_hostel.admin_id = h.admin_id
                    new_hostel.created_at = h.created_at
                    self.hostels[i] = new_hostel
                    break
        else:
            self.hostels.append(new_hostel)
        self.is_hostel_modal_open = False

    @rx.event
    def delete_hostel(self, name: str):
        self.hostels = [h for h in self.hostels if h.name != name]

    @rx.event
    def open_add_room_modal(self):
        self.editing_room_name = ""
        self.room_form_name = ""
        self.room_form_desc = ""
        self.room_form_price_sem = "0"
        self.room_form_price_year = "0"
        self.room_form_slots = "0"
        self.room_form_occupied = "0"
        self.is_room_modal_open = True

    @rx.event
    def open_edit_room_modal(self, room: RoomType):
        self.editing_room_name = room.name
        self.room_form_name = room.name
        self.room_form_desc = room.description
        self.room_form_price_sem = str(room.price_per_semester)
        self.room_form_price_year = str(room.price_per_year)
        self.room_form_slots = str(room.total_slots)
        self.room_form_occupied = str(room.occupied_slots)
        self.is_room_modal_open = True

    @rx.event
    def close_room_modal(self):
        self.is_room_modal_open = False

    @rx.event
    def save_room(self):
        new_room = RoomType(
            hostel_id=1,
            name=self.room_form_name,
            description=self.room_form_desc,
            price_per_semester=float(self.room_form_price_sem)
            if self.room_form_price_sem
            else 0.0,
            price_per_year=float(self.room_form_price_year)
            if self.room_form_price_year
            else 0.0,
            total_slots=int(self.room_form_slots) if self.room_form_slots else 0,
            occupied_slots=int(self.room_form_occupied)
            if self.room_form_occupied
            else 0,
            created_at=datetime.now(),
        )
        if self.editing_room_name:
            for i, r in enumerate(self.room_types):
                if r.name == self.editing_room_name and r.hostel_id == 1:
                    new_room.created_at = r.created_at
                    self.room_types[i] = new_room
                    break
        else:
            self.room_types.append(new_room)
        self.is_room_modal_open = False

    @rx.event
    def delete_room(self, name: str):
        self.room_types = [
            r for r in self.room_types if not (r.name == name and r.hostel_id == 1)
        ]