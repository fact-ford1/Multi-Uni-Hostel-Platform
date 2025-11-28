import reflex as rx
import reflex_enterprise as rxe
from app.pages.login import login_page
from app.pages.dashboard import dashboard_page
from app.pages.profile import profile_page
from app.states.auth_state import AuthState
from app.pages.universities import universities_page
from app.pages.hostel_admins import hostel_admins_page
from app.pages.activity_logs import activity_logs_page
from app.pages.fraud_monitoring import fraud_monitoring_page
from app.pages.credential_center import credential_center_page
from app.pages.hostel_moderation import hostel_moderation_page

app = rxe.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
        rx.el.link(
            rel="stylesheet",
            href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css",
            integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=",
            cross_origin="",
        ),
    ],
)
app.add_page(login_page, route="/")
app.add_page(dashboard_page, route="/dashboard")
app.add_page(profile_page, route="/profile")
app.add_page(universities_page, route="/universities")
app.add_page(hostel_admins_page, route="/hostel-admins")
app.add_page(activity_logs_page, route="/activity-logs")
app.add_page(fraud_monitoring_page, route="/fraud-monitoring")
app.add_page(credential_center_page, route="/credential-center")
app.add_page(hostel_moderation_page, route="/hostel-moderation")
from app.pages.hostels import hostels_page
from app.pages.my_hostel import my_hostel_page
from app.pages.rooms import rooms_page
from app.pages.bookings_admin import bookings_admin_page

app.add_page(hostels_page, route="/hostels")
app.add_page(my_hostel_page, route="/my-hostel")
app.add_page(rooms_page, route="/rooms")
app.add_page(bookings_admin_page, route="/bookings-admin")
from app.pages.browse import browse_page
from app.pages.hostel_details import hostel_details_page
from app.pages.my_bookings import my_bookings_page
from app.pages.favorites import favorites_page
from app.states.student_booking_state import StudentBookingState

app.add_page(browse_page, route="/browse")
app.add_page(
    hostel_details_page,
    route="/hostel/[id]",
    on_load=StudentBookingState.load_hostel_details,
)
app.add_page(my_bookings_page, route="/my-bookings")
app.add_page(favorites_page, route="/favorites")
from app.pages.setup_profile import setup_profile_page, SetupProfileState
from app.pages.messages import messages_page

app.add_page(
    setup_profile_page, route="/setup-profile", on_load=SetupProfileState.on_load
)
app.add_page(messages_page, route="/messages")