
import customtkinter as ctk


class MyTripsPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.create_header()
        self.create_empty_state()

    def create_header(self):
        ctk.CTkLabel(
            self,
            text="My Trips",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="View and manage your saved trips.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(anchor="w", padx=20, pady=(0, 20))

    def create_empty_state(self):
        empty_card = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )
        empty_card.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            empty_card,
            text="No trips saved yet!",
            font=("Arial", 20, "bold"),
            text_color="#356B99"
        ).pack(pady=(30, 10))

        ctk.CTkLabel(
            empty_card,
            text="Your saved adventures will appear here.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(pady=(0, 30))
