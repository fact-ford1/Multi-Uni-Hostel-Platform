import reflex as rx
from typing import Optional
import hashlib
import secrets
from app.models import User


class AuthState(rx.State):
    """State for authentication and user session."""

    user: Optional[User] = None
    is_authenticated: bool = False
    token: str = ""
    login_username: str = ""
    login_password: str = ""
    error_message: str = ""
    signup_username: str = ""
    signup_email: str = ""
    signup_password: str = ""
    signup_confirm_password: str = ""
    signup_full_name: str = ""
    signup_role: str = "student"

    def _hash_password(self, password: str) -> str:
        """Simple hash for demonstration. In prod use bcrypt/argon2."""
        return hashlib.sha256(password.encode()).hexdigest()

    @rx.event
    def handle_login(self):
        """Handle user login."""
        if not self.login_username or not self.login_password:
            self.error_message = "Please fill in all fields."
            return
        mock_users = {
            "admin": {
                "role": "super_admin",
                "name": "Super Admin",
                "pass": "admin123",
                "complete": True,
            },
            "hostel": {
                "role": "hostel_admin",
                "name": "Hostel Manager",
                "pass": "hostel123",
                "complete": True,
            },
            "new_hostel": {
                "role": "hostel_admin",
                "name": "New Hostel Admin",
                "pass": "temp123",
                "complete": False,
            },
            "student": {
                "role": "student",
                "name": "John Doe",
                "pass": "student123",
                "complete": True,
            },
        }
        if self.login_username in mock_users:
            user_data = mock_users[self.login_username]
            if self.login_password == user_data["pass"]:
                self.user = User(
                    username=self.login_username,
                    email=f"{self.login_username}@example.com",
                    full_name=user_data["name"],
                    role=user_data["role"],
                    password_hash=self._hash_password(self.login_password),
                    is_profile_complete=user_data.get("complete", True),
                )
                self.is_authenticated = True
                self.token = secrets.token_urlsafe(32)
                self.error_message = ""
                self.login_username = ""
                self.login_password = ""
                if not self.user.is_profile_complete:
                    return rx.redirect("/setup-profile")
                return rx.redirect("/dashboard")
        self.error_message = "Invalid credentials. Try 'admin'/'admin123', 'hostel'/'hostel123', 'new_hostel'/'temp123' or 'student'/'student123'."

    @rx.event
    def complete_profile(self, username: str, full_name: str, new_password: str):
        """Complete user profile setup."""
        if self.user:
            self.user.username = username
            self.user.full_name = full_name
            self.user.password_hash = self._hash_password(new_password)
            self.user.is_profile_complete = True
            return rx.redirect("/dashboard")

    @rx.event
    def handle_logout(self):
        """Handle user logout."""
        self.user = None
        self.is_authenticated = False
        self.token = ""
        return rx.redirect("/")

    @rx.event
    def handle_signup(self):
        """Handle user registration."""
        if self.signup_password != self.signup_confirm_password:
            self.error_message = "Passwords do not match."
            return
        self.user = User(
            username=self.signup_username,
            email=self.signup_email,
            full_name=self.signup_full_name,
            role=self.signup_role,
            password_hash=self._hash_password(self.signup_password),
        )
        self.is_authenticated = True
        self.token = secrets.token_urlsafe(32)
        return rx.redirect("/dashboard")

    @rx.var
    def is_super_admin(self) -> bool:
        if not self.user:
            return False
        role = self.user.role if hasattr(self.user, "role") else self.user.get("role")
        return role == "super_admin"

    @rx.var
    def is_hostel_admin(self) -> bool:
        if not self.user:
            return False
        role = self.user.role if hasattr(self.user, "role") else self.user.get("role")
        return role == "hostel_admin"

    @rx.var
    def is_student(self) -> bool:
        if not self.user:
            return False
        role = self.user.role if hasattr(self.user, "role") else self.user.get("role")
        return role == "student"