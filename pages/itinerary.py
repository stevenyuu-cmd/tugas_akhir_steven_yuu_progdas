
import customtkinter as ctk
import json
from pathlib import Path
from datetime import datetime
from tkinter import messagebox


class ItineraryPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        # File locations
        self.data_folder = (
            Path(__file__).resolve().parent.parent / "data"
        )

        self.trips_file = self.data_folder / "trips.json"
        self.destinations_file = self.data_folder / "destinations.json"

        self.destinations = []
        self.trips = []

        self.load_destinations()
        self.load_trips()

        self.create_header()
        self.create_trip_form()

    # =====================================
    # LOAD DESTINATIONS
    # =====================================

    def load_destinations(self):

        try:
            with open(
                self.destinations_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.destinations = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            self.destinations = []

    # =====================================
    # LOAD TRIPS
    # =====================================

    def load_trips(self):

        try:
            with open(
                self.trips_file,
                "r",
                encoding="utf-8"
            ) as file:

                self.trips = json.load(file)

        except FileNotFoundError:
            self.trips = []
            self.save_trips()

        except json.JSONDecodeError:
            self.trips = []

    # =====================================
    # SAVE TRIPS
    # =====================================

    def save_trips(self):

        try:
            self.data_folder.mkdir(
                parents=True,
                exist_ok=True
            )

            with open(
                self.trips_file,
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
                f"Failed to save trip:\n{error}"
            )

            return False

    # =====================================
    # HEADER
    # =====================================

    def create_header(self):

        ctk.CTkLabel(
            self,
            text="My Itinerary",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        ctk.CTkLabel(
            self,
            text="Organize your next travel adventure.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

    # =====================================
    # TRIP FORM
    # =====================================

    def create_trip_form(self):

        form_card = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )

        form_card.pack(
            fill="x",
            padx=20,
            pady=10
        )

        ctk.CTkLabel(
            form_card,
            text="Create Your Trip",
            font=("Arial", 21, "bold"),
            text_color="#356B99"
        ).pack(
            anchor="w",
            padx=25,
            pady=(25, 15)
        )

        # Trip name

        ctk.CTkLabel(
            form_card,
            text="Trip Name",
            font=("Arial", 14, "bold"),
            text_color="#34536F"
        ).pack(anchor="w", padx=25)

        self.trip_name = ctk.CTkEntry(
            form_card,
            placeholder_text="Example: Bali Holiday",
            height=40,
            corner_radius=10
        )

        self.trip_name.pack(
            fill="x",
            padx=25,
            pady=(5, 15)
        )

        # Destination

        ctk.CTkLabel(
            form_card,
            text="Choose Destination",
            font=("Arial", 14, "bold"),
            text_color="#34536F"
        ).pack(anchor="w", padx=25)

        destination_names = [
            destination["name"]
            for destination in self.destinations
        ]

        if not destination_names:
            destination_names = ["No destinations available"]

        self.destination_menu = ctk.CTkOptionMenu(
            form_card,
            values=destination_names,
            height=40,
            corner_radius=10,
            fg_color="#5B9BD5",
            button_color="#397CB5",
            button_hover_color="#28699F"
        )

        self.destination_menu.pack(
            fill="x",
            padx=25,
            pady=(5, 15)
        )

        # Start date

        ctk.CTkLabel(
            form_card,
            text="Start Date (DD-MM-YYYY)",
            font=("Arial", 14, "bold"),
            text_color="#34536F"
        ).pack(anchor="w", padx=25)

        self.start_date = ctk.CTkEntry(
            form_card,
            placeholder_text="Example: 20-12-2026",
            height=40,
            corner_radius=10
        )

        self.start_date.pack(
            fill="x",
            padx=25,
            pady=(5, 15)
        )

        # End date

        ctk.CTkLabel(
            form_card,
            text="End Date (DD-MM-YYYY)",
            font=("Arial", 14, "bold"),
            text_color="#34536F"
        ).pack(anchor="w", padx=25)

        self.end_date = ctk.CTkEntry(
            form_card,
            placeholder_text="Example: 25-12-2026",
            height=40,
            corner_radius=10
        )

        self.end_date.pack(
            fill="x",
            padx=25,
            pady=(5, 15)
        )

        # Total budget

        ctk.CTkLabel(
            form_card,
            text="Total Budget (Rp)",
            font=("Arial", 14, "bold"),
            text_color="#34536F"
        ).pack(anchor="w", padx=25)

        self.total_budget = ctk.CTkEntry(
            form_card,
            placeholder_text="Example: 2000000",
            height=40,
            corner_radius=10
        )

        self.total_budget.pack(
            fill="x",
            padx=25,
            pady=(5, 20)
        )

        # Save button

        ctk.CTkButton(
            form_card,
            text="Save My Trip",
            height=45,
            corner_radius=12,
            fg_color="#5B9BD5",
            hover_color="#397CB5",
            font=("Arial", 15, "bold"),
            command=self.create_trip
        ).pack(
            fill="x",
            padx=25,
            pady=(0, 25)
        )

    # =====================================
    # CREATE AND SAVE TRIP
    # =====================================

    def create_trip(self):

        trip_name = self.trip_name.get().strip()
        destination = self.destination_menu.get()
        start_date = self.start_date.get().strip()
        end_date = self.end_date.get().strip()
        budget_text = self.total_budget.get().strip()

        # Check empty fields

        if not all([
            trip_name,
            start_date,
            end_date,
            budget_text
        ]):

            messagebox.showwarning(
                "Incomplete Information",
                "Please fill in all fields."
            )

            return

        if not self.destinations:

            messagebox.showwarning(
                "No Destinations",
                "Please add a destination first."
            )

            return

        # Validate dates

        try:

            start = datetime.strptime(
                start_date,
                "%d-%m-%Y"
            )

            end = datetime.strptime(
                end_date,
                "%d-%m-%Y"
            )

            if end < start:

                messagebox.showwarning(
                    "Invalid Date",
                    "End date cannot be earlier than start date."
                )

                return

        except ValueError:

            messagebox.showerror(
                "Invalid Date",
                "Please use DD-MM-YYYY format."
            )

            return

        # Validate budget

        try:

            total_budget = int(budget_text)

            if total_budget < 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Budget",
                "Budget must be a non-negative number."
            )

            return

        # Generate trip ID

        new_id = max(
            [
                trip.get("id", 0)
                for trip in self.trips
            ],
            default=0
        ) + 1

        # Create trip data

        new_trip = {
            "id": new_id,
            "trip_name": trip_name,
            "destination": destination,
            "start_date": start_date,
            "end_date": end_date,
            "total_budget": total_budget
        }

        # Save trip

        self.trips.append(new_trip)

        if self.save_trips():

            messagebox.showinfo(
                "Trip Saved!",
                f"Your trip '{trip_name}' has been saved successfully!"
            )

            self.clear_form()

    # =====================================
    # CLEAR FORM
    # =====================================

    def clear_form(self):

        self.trip_name.delete(0, "end")
        self.start_date.delete(0, "end")
        self.end_date.delete(0, "end")
        self.total_budget.delete(0, "end")

        if self.destinations:
            self.destination_menu.set(
                self.destinations[0]["name"]
            )
