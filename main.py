
import customtkinter as ctk
import json
from pathlib import Path

# Import halaman dari folder pages
from pages.destinations import DestinationsPage
from pages.itinerary import ItineraryPage
from pages.budget import BudgetPage
from pages.my_trips import MyTripsPage
from pages.settings import SettingsPage


# ==========================================
# 1. KONFIGURASI APLIKASI
# ==========================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# Warna Voyage
BG_COLOR = "#F2F8FF"
SIDEBAR_COLOR = "#FFFFFF"
PRIMARY_COLOR = "#78B9E8"
DARK_BLUE = "#356B99"
CARD_COLOR = "#FFFFFF"
TEXT_COLOR = "#34536F"
LIGHT_BLUE = "#DCEEFF"


# ==========================================
# 2. CLASS UTAMA APLIKASI
# ==========================================

class Voyage(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Voyage - Travel Planner")
        self.geometry("1100x700")
        self.minsize(850, 600)
        self.configure(fg_color=BG_COLOR)

        # Lokasi folder data
        self.data_folder = (
            Path(__file__).resolve().parent / "data"
        )

        self.destinations_file = self.data_folder / "destinations.json"
        self.trips_file = self.data_folder / "trips.json"
        self.settings_file = self.data_folder / "settings.json"

        self.create_sidebar()
        self.create_main_area()

        self.show_dashboard()

    # ======================================
    # 3. MEMBACA DATA JSON
    # ======================================

    def load_json(self, file_path):

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

                return data

        except (FileNotFoundError, json.JSONDecodeError):
            return []

    # ======================================
    # 4. MENGAMBIL NAMA PENGGUNA
    # ======================================

    def get_username(self):

        settings = self.load_json(self.settings_file)

        if isinstance(settings, dict):
            return settings.get("username", "Traveler")

        return "Traveler"

    # ======================================
    # 5. MENGAMBIL STATISTIK
    # ======================================

    def get_dashboard_statistics(self):

        destinations = self.load_json(self.destinations_file)
        trips = self.load_json(self.trips_file)

        total_destinations = len(destinations)
        total_trips = len(trips)

        total_budget = sum(
            trip.get("total_budget", 0)
            for trip in trips
            if isinstance(trip.get("total_budget", 0), (int, float))
            and not isinstance(trip.get("total_budget", 0), bool)
        )

        return total_trips, total_destinations, total_budget

    # ======================================
    # 6. MEMBUAT SIDEBAR
    # ======================================

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0,
            fg_color=SIDEBAR_COLOR
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        logo = ctk.CTkLabel(
            self.sidebar,
            text="✈ Voyage",
            font=("Arial", 25, "bold"),
            text_color=DARK_BLUE
        )

        logo.pack(pady=(35, 5))

        subtitle = ctk.CTkLabel(
            self.sidebar,
            text="Your Personal Travel Planner",
            font=("Arial", 10),
            text_color=PRIMARY_COLOR
        )

        subtitle.pack(pady=(0, 35))

        menu_items = [
            ("⌂  Home", self.show_dashboard),
            ("✈  Destinations", self.show_destinations),
            ("▤  Itinerary", self.show_itinerary),
            ("$  Budget Planner", self.show_budget),
            ("♡  My Trips", self.show_trips),
            ("⚙  Settings", self.show_settings)
        ]

        for name, command in menu_items:

            button = ctk.CTkButton(
                self.sidebar,
                text=name,
                height=45,
                anchor="w",
                corner_radius=12,
                fg_color="transparent",
                hover_color=LIGHT_BLUE,
                text_color=TEXT_COLOR,
                font=("Arial", 14),
                command=command
            )

            button.pack(fill="x", padx=18, pady=5)

        footer = ctk.CTkLabel(
            self.sidebar,
            text="Made with love ♡",
            text_color=PRIMARY_COLOR,
            font=("Arial", 11)
        )

        footer.pack(side="bottom", pady=25)

    # ======================================
    # 7. AREA KONTEN UTAMA
    # ======================================

    def create_main_area(self):

        self.main_area = ctk.CTkFrame(
            self,
            fg_color=BG_COLOR,
            corner_radius=0
        )

        self.main_area.pack(
            side="right",
            fill="both",
            expand=True
        )

    # ======================================
    # 8. MENGHAPUS KONTEN LAMA
    # ======================================

    def clear_main_area(self):

        for widget in self.main_area.winfo_children():
            widget.destroy()

    # ======================================
    # 9. DASHBOARD HOME
    # ======================================

    def show_dashboard(self):

        self.clear_main_area()

        # Mengambil data terbaru
        total_trips, total_destinations, total_budget = (
            self.get_dashboard_statistics()
        )

        username = self.get_username()

        header = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        header.pack(fill="x", padx=35, pady=(30, 10))

        title = ctk.CTkLabel(
            header,
            text=f"Hello, {username}! ☁",
            font=("Arial", 27, "bold"),
            text_color=DARK_BLUE
        )

        title.pack(anchor="w")

        description = ctk.CTkLabel(
            header,
            text="Ready to plan your next adventure?",
            font=("Arial", 14),
            text_color=TEXT_COLOR
        )

        description.pack(anchor="w", pady=5)

        # Welcome card

        welcome = ctk.CTkFrame(
            self.main_area,
            fg_color=PRIMARY_COLOR,
            corner_radius=20,
            height=150
        )

        welcome.pack(fill="x", padx=35, pady=20)
        welcome.pack_propagate(False)

        welcome_title = ctk.CTkLabel(
            welcome,
            text="Let's Explore the World! ✈",
            font=("Arial", 23, "bold"),
            text_color="#FFFFFF"
        )

        welcome_title.pack(
            anchor="w",
            padx=25,
            pady=(30, 5)
        )

        welcome_text = ctk.CTkLabel(
            welcome,
            text="Your next beautiful journey starts here.",
            font=("Arial", 14),
            text_color="#FFFFFF"
        )

        welcome_text.pack(anchor="w", padx=25)

        # Statistics title

        stats_title = ctk.CTkLabel(
            self.main_area,
            text="Your Travel Overview",
            font=("Arial", 20, "bold"),
            text_color=DARK_BLUE
        )

        stats_title.pack(
            anchor="w",
            padx=35,
            pady=(15, 10)
        )

        stats_frame = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        stats_frame.pack(fill="x", padx=25)

        # Dynamic statistics cards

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

        # Information card

        info = ctk.CTkFrame(
            self.main_area,
            fg_color=CARD_COLOR,
            corner_radius=18
        )

        info.pack(fill="x", padx=35, pady=25)

        info_label = ctk.CTkLabel(
            info,
            text="☁  Your next adventure awaits!",
            font=("Arial", 16, "bold"),
            text_color=DARK_BLUE
        )

        info_label.pack(
            anchor="w",
            padx=20,
            pady=(18, 5)
        )

        info_text = ctk.CTkLabel(
            info,
            text="Start by exploring destinations and creating your itinerary.",
            font=("Arial", 12),
            text_color=TEXT_COLOR
        )

        info_text.pack(
            anchor="w",
            padx=20,
            pady=(0, 18)
        )

    # ======================================
    # 10. KARTU STATISTIK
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
    # 11. SISTEM NAVIGASI HALAMAN
    # ======================================

    def show_page(self, page_class):

        self.clear_main_area()

        page = page_class(self.main_area)

        page.pack(
            fill="both",
            expand=True
        )

    # ======================================
    # 12. MENU NAVIGASI
    # ======================================

    def show_destinations(self):
        self.show_page(DestinationsPage)

    def show_itinerary(self):
        self.show_page(ItineraryPage)

    def show_budget(self):
        self.show_page(BudgetPage)

    def show_trips(self):
        self.show_page(MyTripsPage)

    def show_settings(self):
        self.show_page(SettingsPage)


# ==========================================
# 13. MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":

    app = Voyage()
    app.mainloop()
