
import customtkinter as ctk


class HomePage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.create_welcome_section()
        self.create_info_section()

    def create_welcome_section(self):
        welcome_card = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )
        welcome_card.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            welcome_card,
            text="Welcome to Voyage!",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=25, pady=(25, 5))

        ctk.CTkLabel(
            welcome_card,
            text="Plan your next adventure with us.",
            font=("Arial", 15),
            text_color="#34536F"
        ).pack(anchor="w", padx=25, pady=(0, 25))

    def create_info_section(self):
        info_card = ctk.CTkFrame(
            self,
            fg_color="#DCEEFF",
            corner_radius=20
        )
        info_card.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            info_card,
            text="Your next adventure starts here!",
            font=("Arial", 18, "bold"),
            text_color="#356B99"
        ).pack(padx=20, pady=25)
