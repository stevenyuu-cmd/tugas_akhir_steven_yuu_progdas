
import customtkinter as ctk


class SettingsPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.create_header()
        self.create_settings_card()

    def create_header(self):
        ctk.CTkLabel(
            self,
            text="Settings",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="Customize your Voyage experience.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(anchor="w", padx=20, pady=(0, 20))

    def create_settings_card(self):
        settings_card = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )
        settings_card.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            settings_card,
            text="About Voyage",
            font=("Arial", 20, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(25, 10))

        ctk.CTkLabel(
            settings_card,
            text="Voyage - Your Personal Travel Planner",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(anchor="w", padx=20, pady=(0, 10))

        ctk.CTkLabel(
            settings_card,
            text="Plan your trips, explore destinations, and manage your travel budget.",
            font=("Arial", 13),
            text_color="#34536F",
            wraplength=500
        ).pack(anchor="w", padx=20, pady=(0, 25))
