
import customtkinter as ctk


class ItineraryPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.create_header()
        self.create_trip_form()

    def create_header(self):
        ctk.CTkLabel(
            self,
            text="My Itinerary",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="Organize your travel schedule.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(anchor="w", padx=20, pady=(0, 20))

    def create_trip_form(self):
        form_card = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )
        form_card.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            form_card,
            text="Create Your Trip",
            font=("Arial", 19, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 10))

        self.trip_name = ctk.CTkEntry(
            form_card,
            placeholder_text="Enter trip name...",
            width=300,
            height=40
        )
        self.trip_name.pack(anchor="w", padx=20, pady=10)

        self.destination = ctk.CTkEntry(
            form_card,
            placeholder_text="Enter destination...",
            width=300,
            height=40
        )
        self.destination.pack(anchor="w", padx=20, pady=10)

        self.start_date = ctk.CTkEntry(
            form_card,
            placeholder_text="Start date (DD-MM-YYYY)",
            width=300,
            height=40
        )
        self.start_date.pack(anchor="w", padx=20, pady=10)

        self.end_date = ctk.CTkEntry(
            form_card,
            placeholder_text="End date (DD-MM-YYYY)",
            width=300,
            height=40
        )
        self.end_date.pack(anchor="w", padx=20, pady=(10, 20))
