
import customtkinter as ctk


class DestinationsPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.create_header()
        self.create_search_bar()

    def create_header(self):
        ctk.CTkLabel(
            self,
            text="Explore Destinations",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="Find your next favorite place to visit.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(anchor="w", padx=20, pady=(0, 20))

    def create_search_bar(self):
        self.search_entry = ctk.CTkEntry(
            self,
            placeholder_text="Search destinations...",
            width=350,
            height=40,
            corner_radius=12
        )
        self.search_entry.pack(anchor="w", padx=20, pady=10)
