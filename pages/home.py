
import customtkinter as ctk
import json
from pathlib import Path
from datetime import datetime, date


# ==========================================
# WARNA VOYAGE
# ==========================================

BG_COLOR = "#F2F8FF"
PRIMARY_COLOR = "#78B9E8"
DARK_BLUE = "#356B99"
CARD_COLOR = "#FFFFFF"
TEXT_COLOR = "#34536F"


# ==========================================
# CLASS HOME PAGE
# ==========================================

class HomePage(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        trips_file,
        destinations_file,
        settings_file
    ):

        super().__init__(parent, fg_color="transparent")

        # Lokasi file JSON
        self.trips_file = Path(trips_file)
        self.destinations_file = Path(destinations_file)
        self.settings_file = Path(settings_file)

        # Membuat dashboard
        self.create_dashboard()

    # ======================================
    # LOAD JSON
    # ======================================

    def load_json(self, file_path):

        try:
            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:

                return json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            return []

    # ======================================
    # GET USERNAME
    # ======================================

    def get_username(self):

        settings = self.load_json(self.settings_file)

        if isinstance(settings, dict):
            return settings.get("username", "Traveler")

        return "Traveler"

    # ======================================
    # DASHBOARD STATISTICS
    # ======================================

    def get_dashboard_statistics(self):

        destinations = self.load_json(self.destinations_file)
        trips = self.load_json(self.trips_file)

        if not isinstance(destinations, list):
            destinations = []

        if not isinstance(trips, list):
            trips = []

        total_destinations = len(destinations)
        total_trips = len(trips)

        total_budget = sum(
            trip.get("total_budget", 0)
            for trip in trips
            if isinstance(trip, dict)
            and isinstance(trip.get("total_budget", 0), (int, float))
            and not isinstance(trip.get("total_budget", 0), bool)
        )

        return total_trips, total_destinations, total_budget

    # ======================================
    # GET TRIP STATUS
    # ======================================

    def get_trip_status_statistics(self):

        trips = self.load_json(self.trips_file)

        ready = 0
        not_ready = 0
        overdue = 0

        if not isinstance(trips, list):
            return ready, not_ready, overdue

        today = date.today()

        for trip in trips:

            if not isinstance(trip, dict):
                continue

            try:
                end_date = datetime.strptime(
                    trip.get("end_date", ""),
                    "%d-%m-%Y"
                ).date()

            except (ValueError, TypeError):
                continue

            if end_date < today:
                overdue += 1

            elif trip.get("is_ready", False):
                ready += 1

            else:
                not_ready += 1

        return ready, not_ready, overdue

    # ======================================
    # CREATE DASHBOARD
    # ======================================

    def create_dashboard(self):

        # Mengambil data terbaru
        total_trips, total_destinations, total_budget = (
            self.get_dashboard_statistics()
        )

        ready, not_ready, overdue = (
            self.get_trip_status_statistics()
        )

        username = self.get_username()

        # Header

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=35,
            pady=(30, 10)
        )

        ctk.CTkLabel(
            header,
            text=f"Hello, {username}! ☁",
            font=("Arial", 27, "bold"),
            text_color=DARK_BLUE
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Ready to plan your next adventure?",
            font=("Arial", 14),
            text_color=TEXT_COLOR
        ).pack(anchor="w", pady=5)

        # Welcome Card

        welcome = ctk.CTkFrame(
            self,
            fg_color=PRIMARY_COLOR,
            corner_radius=20,
            height=150
        )

        welcome.pack(
            fill="x",
            padx=35,
            pady=15
        )

        welcome.pack_propagate(False)

        ctk.CTkLabel(
            welcome,
            text="Let's Explore the World! ✈",
            font=("Arial", 23, "bold"),
            text_color="#FFFFFF"
        ).pack(
            anchor="w",
            padx=25,
            pady=(30, 5)
        )

        ctk.CTkLabel(
            welcome,
            text="Your next beautiful journey starts here.",
            font=("Arial", 14),
            text_color="#FFFFFF"
        ).pack(anchor="w", padx=25)

        # Travel Overview

        ctk.CTkLabel(
            self,
            text="Your Travel Overview",
            font=("Arial", 20, "bold"),
            text_color=DARK_BLUE
        ).pack(
            anchor="w",
            padx=35,
            pady=(10, 5)
        )

        stats_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        stats_frame.pack(
            fill="x",
            padx=25
        )

        self.create_stat_card(
            stats_frame,
            "✈",
            "Total Trips",
            str(total_trips)
        )

        self.create_stat_card(
            stats_frame,
            "♡",
            "Destinations",
            str(total_destinations)
        )

        self.create_stat_card(
            stats_frame,
            "$",
            "Total Budget",
            f"Rp {total_budget:,.0f}"
        )

        # Trip Status Overview

        ctk.CTkLabel(
            self,
            text="Trip Status Overview",
            font=("Arial", 20, "bold"),
            text_color=DARK_BLUE
        ).pack(
            anchor="w",
            padx=35,
            pady=(15, 5)
        )

        status_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        status_frame.pack(
            fill="x",
            padx=25
        )

        self.create_status_card(
            status_frame,
            "Ready",
            ready,
            "#D5F5E3",
            "#218838"
        )

        self.create_status_card(
            status_frame,
            "Not Ready",
            not_ready,
            "#FFF0CC",
            "#B7791F"
        )

        self.create_status_card(
            status_frame,
            "Overdue",
            overdue,
            "#FADBD8",
            "#C0392B"
        )

        # Information Card

        info = ctk.CTkFrame(
            self,
            fg_color=CARD_COLOR,
            corner_radius=18
        )

        info.pack(
            fill="x",
            padx=35,
            pady=15
        )

        ctk.CTkLabel(
            info,
            text="☁  Your next adventure awaits!",
            font=("Arial", 16, "bold"),
            text_color=DARK_BLUE
        ).pack(
            anchor="w",
            padx=20,
            pady=(15, 5)
        )

        ctk.CTkLabel(
            info,
            text="Start by exploring destinations and creating your itinerary.",
            font=("Arial", 12),
            text_color=TEXT_COLOR
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

    # ======================================
    # CREATE STATISTICS CARD
    # ======================================

    def create_stat_card(self, parent, icon, title, value):

        card = ctk.CTkFrame(
            parent,
            fg_color=CARD_COLOR,
            corner_radius=18
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

        ctk.CTkLabel(
            card,
            text=icon,
            font=("Arial", 25),
            text_color=PRIMARY_COLOR
        ).pack(pady=(18, 5))

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 12),
            text_color=TEXT_COLOR
        ).pack()

        ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 21, "bold"),
            text_color=DARK_BLUE
        ).pack(pady=(5, 18))

    # ======================================
    # CREATE TRIP STATUS CARD
    # ======================================

    def create_status_card(
        self,
        parent,
        title,
        value,
        bg_color,
        text_color
    ):

        card = ctk.CTkFrame(
            parent,
            fg_color=bg_color,
            corner_radius=18
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

        ctk.CTkLabel(
            card,
            text=str(value),
            font=("Arial", 25, "bold"),
            text_color=text_color
        ).pack(pady=(18, 5))

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 13, "bold"),
            text_color=text_color
        ).pack(pady=(0, 18))
