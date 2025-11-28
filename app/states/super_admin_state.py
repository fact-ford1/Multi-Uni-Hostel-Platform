import reflex as rx
from app.models import User, ActivityLog, FraudAlert
from datetime import datetime
import random
import string


class SuperAdminState(rx.State):
    """State for Super Admin specific tasks."""

    hostel_admins: list[User] = [
        User(
            username="hostel_mgr_1",
            email="mgr1@tech-institute.edu",
            full_name="Sarah Jenkins",
            role="hostel_admin",
            password_hash="hash1",
            university_id=1,
            status="active",
        ),
        User(
            username="hostel_mgr_2",
            email="mgr2@state-university.edu",
            full_name="Mike Ross",
            role="hostel_admin",
            password_hash="hash2",
            university_id=2,
            status="active",
        ),
        User(
            username="hostel_mgr_3",
            email="mgr3@poly-tech.edu",
            full_name="David Chen",
            role="hostel_admin",
            password_hash="hash3",
            university_id=3,
            status="disabled",
        ),
    ]
    admin_modal_open: bool = False
    new_admin_username: str = ""
    new_admin_email: str = ""
    new_admin_fullname: str = ""
    new_admin_uni_id: int = 0
    activity_logs: list[ActivityLog] = [
        ActivityLog(
            action="Login", details="Super Admin logged in", user_username="admin"
        ),
        ActivityLog(
            action="Update",
            details="Updated University: Tech Institute",
            user_username="admin",
        ),
        ActivityLog(
            action="Create",
            details="New Hostel Admin created: mgr1",
            user_username="admin",
        ),
        ActivityLog(
            action="Alert",
            details="Fraud alert resolved for Sunset Villa",
            user_username="admin",
        ),
    ]
    fraud_alerts: list[FraudAlert] = [
        FraudAlert(
            entity_type="hostel",
            entity_name="Sunset Villa",
            reason="Multiple rapid price changes detected (5x in 1 hour)",
            severity="medium",
            status="active",
        ),
        FraudAlert(
            entity_type="user",
            entity_name="student_99",
            reason="Suspicious login pattern (5 failed attempts from different IPs)",
            severity="high",
            status="active",
        ),
    ]
    generated_credentials: dict = {}
    credential_modal_open: bool = False
    credential_reset_requests: list[dict] = [
        {
            "id": 1,
            "username": "hostel_mgr_1",
            "full_name": "Sarah Jenkins",
            "university": "Tech Institute",
            "request_date": "2023-10-25",
            "reason": "Forgot Password",
            "status": "pending",
        },
        {
            "id": 2,
            "username": "student_55",
            "full_name": "James Wilson",
            "university": "State University",
            "request_date": "2023-10-26",
            "reason": "Account Locked due to attempts",
            "status": "pending",
        },
    ]
    pending_hostels: list[dict] = [
        {
            "id": 101,
            "name": "New Horizon Hall",
            "university": "Tech Institute",
            "capacity": 200,
            "address": "15 Campus Drive",
            "submitted_by": "mgr1@tech-institute.edu",
            "date": "2023-10-27",
            "status": "pending",
            "price_range": "$1200 - $1500",
            "image_proof": "/placeholder.svg",
        },
        {
            "id": 102,
            "name": "River Side Dorms",
            "university": "State University",
            "capacity": 150,
            "address": "88 River Road",
            "submitted_by": "mgr2@state-university.edu",
            "date": "2023-10-28",
            "status": "pending",
            "price_range": "$800 - $1100",
            "image_proof": "/placeholder.svg",
        },
    ]
    is_proof_modal_open: bool = False
    current_proof_image: str = ""
    current_proof_title: str = ""
    booking_trends_data: list[dict] = [
        {"name": "Jan", "bookings": 45},
        {"name": "Feb", "bookings": 52},
        {"name": "Mar", "bookings": 38},
        {"name": "Apr", "bookings": 65},
        {"name": "May", "bookings": 90},
        {"name": "Jun", "bookings": 120},
    ]

    @rx.event
    def open_admin_modal(self):
        self.admin_modal_open = True

    @rx.event
    def close_admin_modal(self):
        self.admin_modal_open = False

    @rx.event
    def add_hostel_admin(self):
        self.hostel_admins.append(
            User(
                username=self.new_admin_username,
                email=self.new_admin_email,
                full_name=self.new_admin_fullname,
                role="hostel_admin",
                password_hash="default_hash",
                university_id=self.new_admin_uni_id or 1,
                status="active",
            )
        )
        self.admin_modal_open = False
        yield rx.toast("Hostel admin added successfully.")

    @rx.event
    def remove_admin(self, username: str):
        self.hostel_admins = [u for u in self.hostel_admins if u.username != username]
        yield rx.toast(f"Admin {username} removed.")

    @rx.event
    def resolve_alert(self, entity_name: str):
        for alert in self.fraud_alerts:
            if alert.entity_name == entity_name:
                alert.status = "resolved"
        yield rx.toast("Alert resolved.")

    @rx.event
    def dismiss_alert(self, entity_name: str):
        for alert in self.fraud_alerts:
            if alert.entity_name == entity_name:
                alert.status = "dismissed"
        yield rx.toast("Alert dismissed.")

    @rx.event
    def open_credential_modal(self, username: str, password: str, entity: str):
        self.generated_credentials = {
            "username": username,
            "password": password,
            "entity": entity,
            "login_url": "https://unihostel.app/login",
        }
        self.credential_modal_open = True

    @rx.event
    def close_credential_modal(self):
        self.credential_modal_open = False
        self.generated_credentials = {}

    @rx.event
    def add_generated_admin(
        self, username: str, email: str, fullname: str, password: str, uni_id: int
    ):
        """Called by UniversityState to add a newly generated admin."""
        self.hostel_admins.append(
            User(
                username=username,
                email=email,
                full_name=fullname,
                role="hostel_admin",
                password_hash=password,
                university_id=uni_id,
                status="active",
            )
        )
        self.activity_logs.insert(
            0,
            ActivityLog(
                action="Auto-Generate",
                details=f"Generated credentials for {username}",
                user_username="system",
            ),
        )

    @rx.event
    def reset_password(self, username: str):
        """Simulate a password reset."""
        new_pass = "".join(random.choices(string.ascii_letters + string.digits, k=10))
        self.open_credential_modal(username, new_pass, "User Account")
        self.credential_reset_requests = [
            r for r in self.credential_reset_requests if r["username"] != username
        ]
        self.activity_logs.insert(
            0,
            ActivityLog(
                action="Password Reset",
                details=f"Reset password for user {username}",
                user_username="super_admin",
            ),
        )
        yield rx.toast("Password reset successfully. Share the new credentials safely.")

    @rx.event
    def toggle_account_status(self, username: str):
        for u in self.hostel_admins:
            if u.username == username:
                u.status = "disabled" if u.status == "active" else "active"
                yield rx.toast(f"Account {u.status} for {username}")
                self.activity_logs.insert(
                    0,
                    ActivityLog(
                        action="Status Change",
                        details=f"Changed status of {username} to {u.status}",
                        user_username="super_admin",
                    ),
                )
                return

    @rx.event
    def approve_hostel(self, name: str):
        self.pending_hostels = [h for h in self.pending_hostels if h["name"] != name]
        self.activity_logs.insert(
            0,
            ActivityLog(
                action="Hostel Approval",
                details=f"Approved hostel: {name}",
                user_username="super_admin",
            ),
        )
        yield rx.toast(f"Hostel '{name}' approved successfully.")

    @rx.event
    def reject_hostel(self, name: str):
        self.pending_hostels = [h for h in self.pending_hostels if h["name"] != name]
        self.activity_logs.insert(
            0,
            ActivityLog(
                action="Hostel Rejection",
                details=f"Rejected hostel: {name}",
                user_username="super_admin",
            ),
        )
        yield rx.toast(f"Hostel '{name}' rejected.")

    @rx.event
    def open_proof_modal(self, image_url: str, title: str):
        self.current_proof_image = image_url
        self.current_proof_title = title
        self.is_proof_modal_open = True

    @rx.event
    def close_proof_modal(self):
        self.is_proof_modal_open = False