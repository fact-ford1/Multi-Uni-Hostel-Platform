import reflex as rx
from typing import Optional
from app.models import University
from datetime import datetime
import random
import string
from app.states.super_admin_state import SuperAdminState


class UniversityState(rx.State):
    """State for managing universities."""

    universities: list[University] = [
        University(
            name="Tech Institute",
            slug="tech-institute",
            location="Silicon Valley",
            description="Leading technical university.",
            created_at=datetime.now(),
        ),
        University(
            name="State University",
            slug="state-university",
            location="Capital City",
            description="Public research university.",
            created_at=datetime.now(),
        ),
    ]
    is_modal_open: bool = False
    editing_uni_name: str = ""
    form_name: str = ""
    form_slug: str = ""
    form_location: str = ""
    form_description: str = ""
    form_logo_url: str = ""
    auto_generate_admin: bool = False

    @rx.event
    def open_add_modal(self):
        self.editing_uni_name = ""
        self.form_name = ""
        self.form_slug = ""
        self.form_location = ""
        self.form_description = ""
        self.form_logo_url = ""
        self.auto_generate_admin = True
        self.is_modal_open = True

    @rx.event
    def open_edit_modal(self, uni: University):
        self.editing_uni_name = uni.name
        self.form_name = uni.name
        self.form_slug = uni.slug
        self.form_location = uni.location
        self.form_description = uni.description or ""
        self.form_logo_url = uni.logo_url or ""
        self.auto_generate_admin = False
        self.is_modal_open = True

    @rx.event
    def close_modal(self):
        self.is_modal_open = False

    @rx.event
    def set_auto_generate_admin(self, value: bool):
        self.auto_generate_admin = value

    @rx.event
    async def save_university(self):
        slug = (
            self.form_slug
            if self.form_slug
            else self.form_name.lower().replace(" ", "-")
        )
        if self.editing_uni_name:
            for i, uni in enumerate(self.universities):
                if uni.name == self.editing_uni_name:
                    self.universities[i] = University(
                        name=self.form_name,
                        slug=slug,
                        location=self.form_location,
                        description=self.form_description,
                        logo_url=self.form_logo_url,
                        created_at=uni.created_at,
                    )
                    break
        else:
            new_uni = University(
                name=self.form_name,
                slug=slug,
                location=self.form_location,
                description=self.form_description,
                logo_url=self.form_logo_url,
                created_at=datetime.now(),
            )
            self.universities.append(new_uni)
            if self.auto_generate_admin:
                username = f"admin_{slug.replace('-', '_')}"
                password = "".join(
                    random.choices(string.ascii_letters + string.digits, k=10)
                )
                email = f"admin@{slug}.edu"
                super_admin_state = await self.get_state(SuperAdminState)
                super_admin_state.add_generated_admin(
                    username, email, self.form_name, password, len(self.universities)
                )
                super_admin_state.open_credential_modal(
                    username, password, self.form_name
                )
        self.is_modal_open = False

    @rx.event
    def delete_university(self, name: str):
        self.universities = [u for u in self.universities if u.name != name]