import reflex as rx
import reflex_enterprise as rxe
from app.states.hostel_state import HostelState
from reflex_enterprise.components.map.types import latlng


def map_picker() -> rx.Component:
    """A map component for picking coordinates."""
    start_pos = latlng(lat=HostelState.form_lat, lng=HostelState.form_lng)
    return rx.el.div(
        rxe.map(
            rxe.map.tile_layer(
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
            ),
            rxe.map.marker(position=start_pos, draggable=True),
            id="hostel-location-picker",
            center=start_pos,
            zoom=13.0,
            height="300px",
            width="100%",
            on_click=lambda e: HostelState.set_form_location(
                e["latlng"]["lat"], e["latlng"]["lng"]
            ),
            class_name="rounded-lg border border-gray-300 z-0",
        ),
        rx.el.div(
            rx.el.span(
                "Click on map to set location:", class_name="text-xs text-gray-500 mr-2"
            ),
            rx.el.span(
                f"Lat: {HostelState.form_lat:.4f}, Lng: {HostelState.form_lng:.4f}",
                class_name="text-xs font-mono bg-gray-100 px-2 py-1 rounded",
            ),
            class_name="mt-2 flex items-center",
        ),
        class_name="w-full mb-4",
    )