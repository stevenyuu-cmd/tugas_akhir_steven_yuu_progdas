
import customtkinter as ctk
import json
from pathlib import Path

# Import halaman dari folder pages
from pages.home import HomePage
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
    # 3. MEMBUAT SIDEBAR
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
    # 4. AREA KONTEN UTAMA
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
    # 5. MENGHAPUS KONTEN LAMA
    # ======================================

    def clear_main_area(self):

        for widget in self.main_area.winfo_children():
            widget.destroy()

    # ======================================
    # 6. DASHBOARD HOME
    # ======================================

    def show_dashboard(self):

        self.clear_main_area()

        page = HomePage(
            self.main_area,
            self.trips_file,
            self.destinations_file,
            self.settings_file
        )

        page.pack(
            fill="both",
            expand=True
        )

    # ======================================
    # 7. SISTEM NAVIGASI HALAMAN
    # ======================================

    def show_page(self, page_class):

        self.clear_main_area()

        page = page_class(self.main_area)

        page.pack(
            fill="both",
            expand=True
        )

    # ======================================
    # 8. MENU NAVIGASI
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
# 9. MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":

    app = Voyage()
    app.mainloop()
