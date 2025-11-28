import reflex as rx
from typing import Optional
from datetime import datetime


class User(rx.Base):
    """User model for all roles."""

    username: str
    email: str
    password_hash: str
    full_name: str
    role: str = "student"
    university_id: Optional[int] = None
    created_at: datetime = datetime.now()
    status: str = "active"
    is_profile_complete: bool = True


class University(rx.Base):
    """University model."""

    name: str
    slug: str = ""
    location: str
    logo_url: Optional[str] = None
    description: Optional[str] = None
    created_at: datetime = datetime.now()


class Hostel(rx.Base):
    """Hostel model."""

    name: str
    university_id: int
    address: str
    description: str
    capacity: int
    admin_id: Optional[int] = None
    amenities: list[str] = []
    image_urls: list[str] = []
    created_at: datetime = datetime.now()
    rating: float = 0.0
    reviews_count: int = 0
    distance_from_campus: str = "0.5 km"
    min_price: float = 0.0
    max_price: float = 0.0
    approval_status: str = "approved"
    lat: float = 0.0
    lng: float = 0.0
    is_verified: bool = False
    verification_proof: Optional[str] = None


class RoomType(rx.Base):
    """Room Type model."""

    hostel_id: int
    name: str
    description: str
    price_per_semester: float
    price_per_year: float
    total_slots: int
    occupied_slots: int
    created_at: datetime = datetime.now()


class Booking(rx.Base):
    """Booking model."""

    id: int
    user_id: int
    student_name: str
    hostel_id: int
    room_type: str
    status: str = "pending"
    check_in_date: str
    check_out_date: str
    total_amount: float
    created_at: datetime = datetime.now()


class Message(rx.Base):
    """Message model for student-admin communication."""

    id: int
    sender_id: str
    receiver_id: str
    content: str
    timestamp: datetime = datetime.now()
    read: bool = False


class Notification(rx.Base):
    """Notification model."""

    id: int
    user_id: str
    title: str
    message: str
    type: str = "info"
    read: bool = False
    timestamp: datetime = datetime.now()


class ActivityLog(rx.Base):
    """Model for tracking system activities."""

    action: str
    details: str
    user_username: str
    timestamp: datetime = datetime.now()
    ip_address: str = "127.0.0.1"


class FraudAlert(rx.Base):
    """Model for fraud detection alerts."""

    entity_type: str
    entity_name: str
    reason: str
    severity: str
    status: str = "active"
    timestamp: datetime = datetime.now()