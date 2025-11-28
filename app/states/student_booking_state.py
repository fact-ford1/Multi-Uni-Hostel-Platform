import reflex as rx
from typing import Optional, Any
from app.models import Hostel, Booking, RoomType, University
from app.states.university_state import UniversityState
import random


class Review(rx.Base):
    id: int
    student_name: str
    rating: int
    comment: str
    date: str


class StudentBookingState(rx.State):
    """State for student portal: browsing, bookings, favorites."""

    selected_uni_id: str = ""
    search_query: str = ""
    price_min: float = 0.0
    price_max: float = 5000.0
    filter_room_types: dict[str, bool] = {
        "Single": False,
        "Double": False,
        "Executive": False,
        "Shared": False,
    }
    filter_amenities: dict[str, bool] = {
        "WiFi": False,
        "AC": False,
        "Kitchen": False,
        "Laundry": False,
        "Security": False,
        "Gym": False,
    }
    all_hostels: list[Hostel] = []
    current_hostel: Optional[Hostel] = None
    current_hostel_rooms: list[RoomType] = []
    current_hostel_reviews: list[Review] = []
    my_bookings: list[Booking] = []
    favorites: list[str] = []
    booking_tab: str = "all"

    @rx.event
    def ensure_mock_data(self):
        if not self.all_hostels:
            base_hostels = [
                Hostel(
                    name="Sunset Villa",
                    university_id=1,
                    address="123 College Road",
                    description="Luxury student accommodation with modern amenities and great social spaces.",
                    capacity=150,
                    rating=4.5,
                    reviews_count=120,
                    distance_from_campus="0.5 km",
                    amenities=["WiFi", "AC", "Gym", "Study Room", "Security"],
                    image_urls=["/placeholder.svg"],
                    min_price=1200,
                    max_price=2200,
                ),
                Hostel(
                    name="Green Wood Hostel",
                    university_id=1,
                    address="45 Park Avenue",
                    description="Eco-friendly hostel surrounded by nature, perfect for quiet study.",
                    capacity=80,
                    rating=4.2,
                    reviews_count=85,
                    distance_from_campus="1.2 km",
                    amenities=["WiFi", "Garden", "Bicycle Parking", "Kitchen"],
                    image_urls=["/placeholder.svg"],
                    min_price=500,
                    max_price=900,
                ),
                Hostel(
                    name="City View Residence",
                    university_id=2,
                    address="88 Downtown Blvd",
                    description="High-rise building with amazing city views and rooftop terrace.",
                    capacity=300,
                    rating=4.8,
                    reviews_count=210,
                    distance_from_campus="0.2 km",
                    amenities=["WiFi", "AC", "Gym", "Elevator", "Security", "Laundry"],
                    image_urls=["/placeholder.svg"],
                    min_price=1500,
                    max_price=3000,
                ),
                Hostel(
                    name="Budget Scholar Hall",
                    university_id=1,
                    address="12 Back Street",
                    description="Affordable accommodation for focused students.",
                    capacity=50,
                    rating=3.8,
                    reviews_count=40,
                    distance_from_campus="2.5 km",
                    amenities=["WiFi", "Kitchen"],
                    image_urls=["/placeholder.svg"],
                    min_price=300,
                    max_price=600,
                ),
                Hostel(
                    name="Elite Student Living",
                    university_id=2,
                    address="1 Elite Way",
                    description="Premium living experience with concierge service.",
                    capacity=100,
                    rating=4.9,
                    reviews_count=50,
                    distance_from_campus="0.8 km",
                    amenities=[
                        "WiFi",
                        "AC",
                        "Gym",
                        "Pool",
                        "Security",
                        "Laundry",
                        "Kitchen",
                    ],
                    image_urls=["/placeholder.svg"],
                    min_price=2500,
                    max_price=5000,
                ),
                Hostel(
                    name="Campus Edge",
                    university_id=1,
                    address="Campus Boundary Rd",
                    description="Located right at the edge of campus, literally steps away from lectures.",
                    capacity=200,
                    rating=4.4,
                    reviews_count=150,
                    distance_from_campus="0.1 km",
                    amenities=["WiFi", "Study Room", "Security"],
                    image_urls=["/placeholder.svg"],
                    min_price=800,
                    max_price=1500,
                ),
            ]
            self.all_hostels = base_hostels
            self.my_bookings = [
                Booking(
                    id=101,
                    user_id=1,
                    student_name="Current User",
                    hostel_id=1,
                    room_type="Single Deluxe",
                    status="approved",
                    check_in_date="2023-09-01",
                    check_out_date="2024-05-30",
                    total_amount=2200.0,
                ),
                Booking(
                    id=105,
                    user_id=1,
                    student_name="Current User",
                    hostel_id=2,
                    room_type="Shared Dorm",
                    status="pending",
                    check_in_date="2024-09-01",
                    check_out_date="2025-05-30",
                    total_amount=900.0,
                ),
                Booking(
                    id=99,
                    user_id=1,
                    student_name="Current User",
                    hostel_id=1,
                    room_type="Double Standard",
                    status="completed",
                    check_in_date="2022-09-01",
                    check_out_date="2023-05-30",
                    total_amount=1500.0,
                ),
            ]

    @rx.var
    def filtered_hostels(self) -> list[Hostel]:
        self.ensure_mock_data()
        filtered = self.all_hostels
        if self.selected_uni_id and self.selected_uni_id != "all":
            filtered = [
                h for h in filtered if str(h.university_id) == self.selected_uni_id
            ]
        if self.search_query:
            query = self.search_query.lower()
            filtered = [
                h
                for h in filtered
                if query in h.name.lower() or query in h.address.lower()
            ]
        active_amenities = [k for k, v in self.filter_amenities.items() if v]
        if active_amenities:
            filtered = [
                h for h in filtered if any((a in h.amenities for a in active_amenities))
            ]
        filtered = [
            h
            for h in filtered
            if h.max_price >= self.price_min and h.min_price <= self.price_max
        ]
        return filtered

    @rx.var
    def filtered_bookings(self) -> list[Booking]:
        if self.booking_tab == "all":
            return self.my_bookings
        return [b for b in self.my_bookings if b.status == self.booking_tab]

    @rx.var
    def favorite_hostels(self) -> list[Hostel]:
        self.ensure_mock_data()
        return [h for h in self.all_hostels if h.name in self.favorites]

    @rx.event
    def set_university_filter(self, val: str):
        self.selected_uni_id = val

    @rx.event
    def set_search_query(self, val: str):
        self.search_query = val

    @rx.event
    def toggle_room_type(self, room_type: str, checked: bool):
        self.filter_room_types[room_type] = checked

    @rx.event
    def toggle_amenity(self, amenity: str, checked: bool):
        self.filter_amenities[amenity] = checked

    @rx.event
    def set_price_range(self, val: float):
        self.price_max = float(val)

    @rx.event
    def toggle_favorite(self, hostel_name: str):
        if hostel_name in self.favorites:
            self.favorites.remove(hostel_name)
        else:
            self.favorites.append(hostel_name)

    @rx.event
    def load_hostel_details(self):
        """Load details for the dynamic page."""
        self.ensure_mock_data()
        hostel_id_param = self.router.page.params.get("id", "")
        found = False
        for h in self.all_hostels:
            if h.name.replace(" ", "-").lower() == str(hostel_id_param).lower() or str(
                hostel_id_param
            ) == str(h.university_id):
                self.current_hostel = h
                found = True
                break
        if not found and self.all_hostels:
            self.current_hostel = self.all_hostels[0]
        if self.current_hostel:
            self.current_hostel_rooms = [
                RoomType(
                    hostel_id=1,
                    name="Single Deluxe",
                    description="Private room, ensuite",
                    price_per_semester=1200,
                    price_per_year=2200,
                    total_slots=10,
                    occupied_slots=2,
                ),
                RoomType(
                    hostel_id=1,
                    name="Double Standard",
                    description="Shared, spacious",
                    price_per_semester=800,
                    price_per_year=1500,
                    total_slots=20,
                    occupied_slots=15,
                ),
                RoomType(
                    hostel_id=1,
                    name="Economy Shared",
                    description="4-person bunk",
                    price_per_semester=500,
                    price_per_year=900,
                    total_slots=40,
                    occupied_slots=38,
                ),
            ]
            self.current_hostel_reviews = [
                Review(
                    id=1,
                    student_name="John D.",
                    rating=5,
                    comment="Amazing place!",
                    date="2023-10-12",
                ),
                Review(
                    id=2,
                    student_name="Sarah M.",
                    rating=4,
                    comment="Good, but WiFi is spotty.",
                    date="2023-09-20",
                ),
                Review(
                    id=3,
                    student_name="Mike R.",
                    rating=5,
                    comment="Best value for money.",
                    date="2023-08-15",
                ),
            ]

    @rx.event
    def set_booking_tab(self, tab: str):
        self.booking_tab = tab

    @rx.event
    def cancel_booking(self, booking_id: int):
        self.my_bookings = [b for b in self.my_bookings if b.id != booking_id]