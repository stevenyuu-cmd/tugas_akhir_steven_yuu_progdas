
import customtkinter as ctk
import json
from pathlib import Path
from tkinter import messagebox


class SettingsPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="#F4F9FF")

        self.settings_file = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "settings.json"
        )

        self.settings = self.load_settings()

        self.create_widgets()

    def load_settings(self):
        try:
            with open(self.settings_file, "r", encoding="utf-8") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"username": "Traveler"}

    def save_settings(self):
        with open(self.settings_file, "w", encoding="utf-8") as file:
            json.dump(self.settings, file, indent=4)

    def create_widgets(self):
        title = ctk.CTkLabel(
            self,
            text="Settings",
            font=("Arial", 28, "bold"),
            text_color="#173B63"
        )
        title.pack(anchor="w", padx=30, pady=(30, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Customize your Voyage experience.",
            font=("Arial", 14),
            text_color="#6B829B"
        )
        subtitle.pack(anchor="w", padx=30, pady=(0, 25))

        # Profile section
        profile_card = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=18
        )
        profile_card.pack(fill="x", padx=30, pady=10)

        ctk.CTkLabel(
            profile_card,
            text="PROFILE",
            font=("Arial", 16, "bold"),
            text_color="#173B63"
        ).pack(anchor="w", padx=25, pady=(20, 5))

        ctk.CTkLabel(
            profile_card,
            text="Your display name",
            font=("Arial", 13),
            text_color="#6B829B"
        ).pack(anchor="w", padx=25, pady=(10, 5))

        self.username_entry = ctk.CTkEntry(
            profile_card,
            width=300,
            height=40,
            corner_radius=10,
            placeholder_text="Enter your name"
        )
        self.username_entry.pack(anchor="w", padx=25, pady=5)

        self.username_entry.insert(
            0,
            self.settings.get("username", "Traveler")
        )

        ctk.CTkButton(
            profile_card,
            text="Save Changes",
            width=150,
            height=38,
            corner_radius=10,
            fg_color="#4A9FE8",
            hover_color="#3185CC",
            command=self.save_profile
        ).pack(anchor="w", padx=25, pady=(10, 25))

        # About section
        about_card = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=18
        )
        about_card.pack(fill="x", padx=30, pady=15)

        ctk.CTkLabel(
            about_card,
            text="ABOUT VOYAGE",
            font=("Arial", 16, "bold"),
            text_color="#173B63"
        ).pack(anchor="w", padx=25, pady=(20, 10))

        ctk.CTkLabel(
            about_card,
            text="Voyage - Your Personal Travel Planner",
            font=("Arial", 14, "bold"),
            text_color="#315B83"
        ).pack(anchor="w", padx=25, pady=5)

        ctk.CTkLabel(
            about_card,
            text="Plan your trips, explore destinations, and manage your travel budget in one place.",
            font=("Arial", 12),
            text_color="#6B829B",
            wraplength=650,
            justify="left"
        ).pack(anchor="w", padx=25, pady=5)

        ctk.CTkLabel(
            about_card,
            text="Version 1.0.0",
            font=("Arial", 11),
            text_color="#91A5BA"
        ).pack(anchor="w", padx=25, pady=(5, 20))

    def save_profile(self):
        username = self.username_entry.get().strip()

        if not username:
            messagebox.showwarning(
                "Invalid Name",
                "Please enter your name."
            )
            return

        self.settings["username"] = username
        self.save_settings()

        messagebox.showinfo(
            "Success",
            "Your profile has been updated!"
        )
