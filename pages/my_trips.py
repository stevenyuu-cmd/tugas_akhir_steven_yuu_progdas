
import customtkinter as ctk
import json
from pathlib import Path
from tkinter import messagebox
from datetime import datetime, date


class MyTripsPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        # File location
        self.data_file = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "trips.json"
        )

        self.trips = []

        self.load_trips()

        self.create_header()
        self.create_trip_area()

        self.display_trips()

    # =====================================
    # LOAD TRIPS
    # =====================================

    def load_trips(self):

        try:
            with open(
                self.data_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.trips = json.load(file)

        except FileNotFoundError:
            self.trips = []

        except json.JSONDecodeError:
            messagebox.showerror(
                "Data Error",
                "The trips.json file contains invalid data."
            )
            self.trips = []

    # =====================================
    # SAVE TRIPS
    # =====================================

    def save_trips(self):

        try:
            with open(
                self.data_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.trips,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        except OSError as error:

            messagebox.showerror(
                "Save Error",
                f"Failed to save changes:\n{error}"
            )

            return False

    # =====================================
    # CHECK TRIP STATUS
    # =====================================

    def check_trip_status(self, trip):

        try:
            end_date = datetime.strptime(
                trip.get("end_date", ""),
                "%d-%m-%Y"
            ).date()

        except ValueError:
            return "Invalid Date"

        today = date.today()

        if end_date < today:
            return "Overdue"

        elif trip.get("is_ready", False):
            return "Ready"

        else:
            return "Not Ready"

    # =====================================
    # TOGGLE TRIP READINESS
    # =====================================

    def toggle_trip_ready(self, trip):

        if self.check_trip_status(trip) == "Overdue":
            messagebox.showinfo(
                "Trip Overdue",
                "This trip has already passed its schedule."
            )
            return

        old_status = trip.get("is_ready", False)

        trip["is_ready"] = not old_status

        if self.save_trips():

            messagebox.showinfo(
                "Success",
                "Trip preparation status updated!"
            )

            self.display_trips()

        else:
            trip["is_ready"] = old_status
            self.display_trips()

    # =====================================
    # HEADER
    # =====================================

    def create_header(self):

        ctk.CTkLabel(
            self,
            text="My Trips",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        ctk.CTkLabel(
            self,
            text="View and manage your saved adventures.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

    # =====================================
    # TRIP AREA
    # =====================================

    def create_trip_area(self):

        self.trip_area = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )

        self.trip_area.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

    # =====================================
    # DISPLAY TRIPS
    # =====================================

    def display_trips(self):

        for widget in self.trip_area.winfo_children():
            widget.destroy()

        self.load_trips()

        if not self.trips:

            empty_card = ctk.CTkFrame(
                self.trip_area,
                fg_color="#FFFFFF",
                corner_radius=20
            )

            empty_card.pack(
                fill="x",
                pady=15
            )

            ctk.CTkLabel(
                empty_card,
                text="No trips saved yet!",
                font=("Arial", 20, "bold"),
                text_color="#356B99"
            ).pack(pady=(30, 10))

            ctk.CTkLabel(
                empty_card,
                text="Create your first trip in My Itinerary.",
                font=("Arial", 14),
                text_color="#34536F"
            ).pack(pady=(0, 30))

            return

        # Display every saved trip

        for trip in self.trips:
            self.create_trip_card(trip)

    # =====================================
    # TRIP CARD
    # =====================================

    def create_trip_card(self, trip):

        card = ctk.CTkFrame(
            self.trip_area,
            fg_color="#FFFFFF",
            corner_radius=18,
            border_width=1,
            border_color="#DCEEFF"
        )

        card.pack(
            fill="x",
            pady=8
        )

        info_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        info_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=20,
            pady=18
        )

        ctk.CTkLabel(
            info_frame,
            text=trip.get("trip_name", "Unnamed Trip"),
            font=("Arial", 19, "bold"),
            text_color="#356B99"
        ).pack(anchor="w")

        ctk.CTkLabel(
            info_frame,
            text=f'Destination: {trip.get("destination", "-")}',
            font=("Arial", 13),
            text_color="#34536F"
        ).pack(anchor="w", pady=3)

        ctk.CTkLabel(
            info_frame,
            text=(
                f'{trip.get("start_date", "-")} '
                f'to {trip.get("end_date", "-")}'
            ),
            font=("Arial", 13),
            text_color="#34536F"
        ).pack(anchor="w", pady=3)

        ctk.CTkLabel(
            info_frame,
            text=(
                f'Budget: Rp {trip.get("total_budget", 0):,}'
            ),
            font=("Arial", 13, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", pady=3)

        # Trip Status

        status = self.check_trip_status(trip)

        status_colors = {
            "Ready": "#D5F5E3",
            "Not Ready": "#FFF0CC",
            "Overdue": "#FADBD8",
            "Invalid Date": "#E5E7EB"
        }

        status_text_colors = {
            "Ready": "#218838",
            "Not Ready": "#B7791F",
            "Overdue": "#C0392B",
            "Invalid Date": "#555555"
        }

        ctk.CTkLabel(
            info_frame,
            text=f"Status: {status}",
            font=("Arial", 13, "bold"),
            text_color=status_text_colors[status],
            fg_color=status_colors[status],
            corner_radius=8,
            padx=10,
            pady=5
        ).pack(anchor="w", pady=5)

        # Buttons

        button_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        button_frame.pack(
            side="right",
            padx=15,
            pady=15
        )

        ctk.CTkButton(
            button_frame,
            text="Details",
            width=85,
            command=lambda t=trip: self.show_details(t)
        ).pack(pady=4)

        # Ready / Not Ready Button

        if status != "Overdue" and status != "Invalid Date":

            button_text = (
                "Mark Not Ready"
                if trip.get("is_ready", False)
                else "Mark Ready"
            )

            ctk.CTkButton(
                button_frame,
                text=button_text,
                width=120,
                fg_color="#78B9E8",
                hover_color="#5599CC",
                command=lambda t=trip: self.toggle_trip_ready(t)
            ).pack(pady=4)

        ctk.CTkButton(
            button_frame,
            text="Delete",
            width=85,
            fg_color="#D96C6C",
            hover_color="#B94D4D",
            command=lambda t=trip: self.delete_trip(t)
        ).pack(pady=4)

    # =====================================
    # SHOW TRIP DETAILS
    # =====================================

    def show_details(self, trip):

        status = self.check_trip_status(trip)

        messagebox.showinfo(
            "Trip Details",

            f'Trip Name: {trip.get("trip_name", "-")}\n\n'

            f'Destination: {trip.get("destination", "-")}\n\n'

            f'Start Date: {trip.get("start_date", "-")}\n'

            f'End Date: {trip.get("end_date", "-")}\n\n'

            f'Trip Status: {status}\n\n'

            f'Total Budget: Rp '
            f'{trip.get("total_budget", 0):,}'
        )

    # =====================================
    # DELETE TRIP
    # =====================================

    def delete_trip(self, trip):

        confirm = messagebox.askyesno(
            "Delete Trip",

            f'Are you sure you want to delete '
            f'"{trip.get("trip_name", "this trip")}"?'
        )

        if not confirm:
            return

        original_trips = self.trips.copy()

        self.trips = [
            item for item in self.trips
            if item.get("id") != trip.get("id")
        ]

        if self.save_trips():

            messagebox.showinfo(
                "Success",
                "Trip deleted successfully!"
            )

            self.display_trips()

        else:
            self.trips = original_trips
            self.display_trips()
