
import customtkinter as ctk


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

        # Pengaturan window
        self.title("Voyage - Travel Planner")
        self.geometry("1100x700")
        self.minsize(850, 600)
        self.configure(fg_color=BG_COLOR)

        # Membuat tampilan utama
        self.create_sidebar()
        self.create_main_area()

        # Halaman pertama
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

        # Logo dan nama aplikasi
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

        # Menu navigasi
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

        # Footer sidebar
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
    # 6. HALAMAN DASHBOARD
    # ======================================

    def show_dashboard(self):

        self.clear_main_area()

        # Header
        header = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        header.pack(fill="x", padx=35, pady=(30, 10))

        title = ctk.CTkLabel(
            header,
            text="Hello, Traveler! ☁",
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
        welcome_title.pack(anchor="w", padx=25, pady=(30, 5))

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
        stats_title.pack(anchor="w", padx=35, pady=(15, 10))

        # Statistics cards
        stats_frame = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        stats_frame.pack(fill="x", padx=25)

        self.create_stat_card(
            stats_frame, "✈", "Total Trips", "0"
        )

        self.create_stat_card(
            stats_frame, "♡", "Destinations", "0"
        )

        self.create_stat_card(
            stats_frame, "$", "Total Budget", "Rp 0"
        )

        # Bottom information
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
        info_label.pack(anchor="w", padx=20, pady=(18, 5))

        info_text = ctk.CTkLabel(
            info,
            text="Start by exploring destinations and creating your itinerary.",
            font=("Arial", 12),
            text_color=TEXT_COLOR
        )
        info_text.pack(anchor="w", padx=20, pady=(0, 18))

    # ======================================
    # 7. MEMBUAT KARTU STATISTIK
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

        icon_label = ctk.CTkLabel(
            card,
            text=icon,
            font=("Arial", 25),
            text_color=PRIMARY_COLOR
        )
        icon_label.pack(pady=(18, 5))

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 12),
            text_color=TEXT_COLOR
        )
        title_label.pack()

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 21, "bold"),
            text_color=DARK_BLUE
        )
        value_label.pack(pady=(5, 18))

    # ======================================
    # 8. HALAMAN MENU LAINNYA
    # ======================================

    def show_destinations(self):
        self.show_placeholder(
            "Destinations",
            "Discover beautiful places to visit! ✈"
        )

    def show_itinerary(self):
        self.show_placeholder(
            "Itinerary Planner",
            "Plan your travel schedule here."
        )

    def show_budget(self):
        self.show_placeholder(
            "Budget Planner",
            "Manage your travel expenses here."
        )

    def show_trips(self):
        self.show_placeholder(
            "My Trips",
            "Your saved trips will appear here."
        )

    def show_settings(self):
        self.show_placeholder(
            "Settings",
            "Manage your application settings here."
        )

    # ======================================
    # 9. TAMPILAN SEMENTARA MENU
    # ======================================

    def show_placeholder(self, title, description):

        self.clear_main_area()

        heading = ctk.CTkLabel(
            self.main_area,
            text=title,
            font=("Arial", 28, "bold"),
            text_color=DARK_BLUE
        )
        heading.pack(anchor="w", padx=35, pady=(45, 10))

        message = ctk.CTkLabel(
            self.main_area,
            text=description,
            font=("Arial", 15),
            text_color=TEXT_COLOR
        )
        message.pack(anchor="w", padx=35, pady=5)

        notice = ctk.CTkLabel(
            self.main_area,
            text="Coming Soon! ☁",
            font=("Arial", 20, "bold"),
            text_color=PRIMARY_COLOR
        )
        notice.pack(pady=80)


# ==========================================
# 10. MENJALANKAN APLIKASI
# ==========================================

if __name__ == "__main__":

    app = Voyage()
    app.mainloop()
