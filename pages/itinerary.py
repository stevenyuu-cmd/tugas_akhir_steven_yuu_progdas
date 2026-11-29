
import customtkinter as ctk
import json
from pathlib import Path
from datetime import datetime
from tkinter import messagebox


class ItineraryPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.data_folder = (
            Path(__file__).resolve().parent.parent / "data"
        )

        self.trips_file = self.data_folder / "trips.json"
        self.destinations_file = self.data_folder / "destinations.json"

        self.destinations = []
        self.trips = []

        self.load_destinations()
        self.load_trips()

        # Main scrollable area
        self.scroll_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )
        self.scroll_frame.pack(fill="both", expand=True)

        self.create_header()
        self.create_trip_form()
        self.create_daily_itinerary()

    # =====================================
    # LOAD DATA
    # =====================================

    def load_destinations(self):

        try:
            with open(self.destinations_file, "r", encoding="utf-8") as file:
                self.destinations = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            self.destinations = []

    def load_trips(self):

        try:
            with open(self.trips_file, "r", encoding="utf-8") as file:
                self.trips = json.load(file)

        except FileNotFoundError:
            self.trips = []
            self.save_trips()

        except json.JSONDecodeError:
            self.trips = []

    # =====================================
    # SAVE DATA
    # =====================================

    def save_trips(self):

        try:
            self.data_folder.mkdir(parents=True, exist_ok=True)

            with open(self.trips_file, "w", encoding="utf-8") as file:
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
            self.scroll_frame,
            text="My Itinerary",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            self.scroll_frame,
            text="Organize your next travel adventure.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(anchor="w", padx=20, pady=(0, 15))

    # =====================================
    # CREATE TRIP FORM
    # =====================================

    def create_trip_form(self):

        form_card = ctk.CTkFrame(
            self.scroll_frame,
            fg_color="#FFFFFF",
            corner_radius=20
        )
        form_card.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            form_card,
            text="Create Your Trip",
            font=("Arial", 21, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=25, pady=(25, 15))

        # Trip name
        self.create_label(form_card, "Trip Name")

        self.trip_name = ctk.CTkEntry(
            form_card,
            placeholder_text="Example: Bali Holiday",
            height=40,
            corner_radius=10
        )
        self.trip_name.pack(fill="x", padx=25, pady=(5, 15))

        # Destination
        self.create_label(form_card, "Choose Destination")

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
        self.destination_menu.pack(fill="x", padx=25, pady=(5, 15))

        # Start date
        self.create_label(form_card, "Start Date (DD-MM-YYYY)")

        self.start_date = ctk.CTkEntry(
            form_card,
            placeholder_text="Example: 20-12-2026",
            height=40,
            corner_radius=10
        )
        self.start_date.pack(fill="x", padx=25, pady=(5, 15))

        # End date
        self.create_label(form_card, "End Date (DD-MM-YYYY)")

        self.end_date = ctk.CTkEntry(
            form_card,
            placeholder_text="Example: 25-12-2026",
            height=40,
            corner_radius=10
        )
        self.end_date.pack(fill="x", padx=25, pady=(5, 15))

        # Budget
        self.create_label(form_card, "Total Budget (Rp)")

        self.total_budget = ctk.CTkEntry(
            form_card,
            placeholder_text="Example: 2000000",
            height=40,
            corner_radius=10
        )
        self.total_budget.pack(fill="x", padx=25, pady=(5, 20))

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
        ).pack(fill="x", padx=25, pady=(0, 25))

    # =====================================
    # LABEL HELPER
    # =====================================

    def create_label(self, parent, text):

        ctk.CTkLabel(
            parent,
            text=text,
            font=("Arial", 14, "bold"),
            text_color="#34536F"
        ).pack(anchor="w", padx=25)

    # =====================================
    # CREATE TRIP
    # =====================================

    def create_trip(self):

        trip_name = self.trip_name.get().strip()
        destination = self.destination_menu.get()
        start_date = self.start_date.get().strip()
        end_date = self.end_date.get().strip()
        budget_text = self.total_budget.get().strip()

        if not all([trip_name, start_date, end_date, budget_text]):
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

        try:
            start = datetime.strptime(start_date, "%d-%m-%Y")
            end = datetime.strptime(end_date, "%d-%m-%Y")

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

        new_id = max(
            [trip.get("id", 0) for trip in self.trips],
            default=0
        ) + 1

        new_trip = {
            "id": new_id,
            "trip_name": trip_name,
            "destination": destination,
            "start_date": start_date,
            "end_date": end_date,
            "total_budget": total_budget,
            "daily_itinerary": {}
        }

        self.trips.append(new_trip)

        if self.save_trips():

            messagebox.showinfo(
                "Trip Saved!",
                f"Your trip '{trip_name}' has been saved successfully!"
            )

            self.clear_form()
            self.update_trip_menu()

    # =====================================
    # CLEAR FORM
    # =====================================

    def clear_form(self):

        self.trip_name.delete(0, "end")
        self.start_date.delete(0, "end")
        self.end_date.delete(0, "end")
        self.total_budget.delete(0, "end")

        if self.destinations:
            self.destination_menu.set(self.destinations[0]["name"])

    # =====================================
    # DAILY ITINERARY SECTION
    # =====================================

    def create_daily_itinerary(self):

        self.daily_card = ctk.CTkFrame(
            self.scroll_frame,
            fg_color="#FFFFFF",
            corner_radius=20
        )
        self.daily_card.pack(fill="x", padx=20, pady=15)

        ctk.CTkLabel(
            self.daily_card,
            text="Daily Itinerary",
            font=("Arial", 21, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=25, pady=(25, 5))

        ctk.CTkLabel(
            self.daily_card,
            text="Plan your activities for each day of the trip.",
            font=("Arial", 13),
            text_color="#34536F"
        ).pack(anchor="w", padx=25, pady=(0, 15))

        # Select trip
        self.create_label(self.daily_card, "Select Your Trip")

        trip_names = [
            trip["trip_name"]
            for trip in self.trips
        ]

        if not trip_names:
            trip_names = ["No trips available"]

        self.trip_selector = ctk.CTkOptionMenu(
            self.daily_card,
            values=trip_names,
            height=40,
            corner_radius=10,
            fg_color="#5B9BD5",
            button_color="#397CB5",
            button_hover_color="#28699F",
            command=self.on_trip_selected
        )
        self.trip_selector.pack(fill="x", padx=25, pady=(5, 15))

        # Activity date
        self.create_label(self.daily_card, "Activity Date (DD-MM-YYYY)")

        self.activity_date = ctk.CTkEntry(
            self.daily_card,
            placeholder_text="Example: 20-12-2026",
            height=40,
            corner_radius=10
        )
        self.activity_date.pack(fill="x", padx=25, pady=(5, 15))

        # Activity name
        self.create_label(self.daily_card, "Activity Name")

        self.activity_name = ctk.CTkEntry(
            self.daily_card,
            placeholder_text="Example: Visit the beach",
            height=40,
            corner_radius=10
        )
        self.activity_name.pack(fill="x", padx=25, pady=(5, 15))

        # Activity description
        self.create_label(self.daily_card, "Description")

        self.activity_description = ctk.CTkEntry(
            self.daily_card,
            placeholder_text="Example: Enjoy the sunset with friends",
            height=40,
            corner_radius=10
        )
        self.activity_description.pack(fill="x", padx=25, pady=(5, 20))

        # Add activity button
        ctk.CTkButton(
            self.daily_card,
            text="Add Activity",
            height=45,
            corner_radius=12,
            fg_color="#5B9BD5",
            hover_color="#397CB5",
            font=("Arial", 15, "bold"),
            command=self.add_activity
        ).pack(fill="x", padx=25, pady=(0, 20))

        # Activity list title
        ctk.CTkLabel(
            self.daily_card,
            text="Your Planned Activities",
            font=("Arial", 17, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=25, pady=(5, 10))

        self.activity_list = ctk.CTkFrame(
            self.daily_card,
            fg_color="transparent"
        )
        self.activity_list.pack(fill="x", padx=25, pady=(0, 25))

        self.update_activity_list()

    # =====================================
    # UPDATE TRIP MENU
    # =====================================

    def update_trip_menu(self):

        trip_names = [
            trip["trip_name"]
            for trip in self.trips
        ]

        if not trip_names:
            trip_names = ["No trips available"]

        self.trip_selector.configure(values=trip_names)
        self.trip_selector.set(trip_names[0])

        self.update_activity_list()

    # =====================================
    # SELECT TRIP
    # =====================================

    def on_trip_selected(self, selected_trip):

        self.update_activity_list()

    def get_selected_trip(self):

        selected_name = self.trip_selector.get()

        for trip in self.trips:
            if trip["trip_name"] == selected_name:
                return trip

        return None

    # =====================================
    # ADD ACTIVITY
    # =====================================

    def add_activity(self):

        trip = self.get_selected_trip()

        if not trip:
            messagebox.showwarning(
                "No Trip Selected",
                "Please create a trip first."
            )
            return

        date_text = self.activity_date.get().strip()
        name = self.activity_name.get().strip()
        description = self.activity_description.get().strip()

        if not date_text or not name:
            messagebox.showwarning(
                "Incomplete Information",
                "Please enter the activity date and name."
            )
            return

        try:
            activity_date = datetime.strptime(
                date_text,
                "%d-%m-%Y"
            )

            start = datetime.strptime(
                trip["start_date"],
                "%d-%m-%Y"
            )

            end = datetime.strptime(
                trip["end_date"],
                "%d-%m-%Y"
            )

            if not start <= activity_date <= end:
                messagebox.showwarning(
                    "Invalid Activity Date",
                    "Activity date must be within your trip dates."
                )
                return

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Please use DD-MM-YYYY format."
            )
            return

        daily_itinerary = trip.setdefault("daily_itinerary", {})

        if date_text not in daily_itinerary:
            daily_itinerary[date_text] = []

        daily_itinerary[date_text].append({
            "name": name,
            "description": description
        })

        if self.save_trips():

            messagebox.showinfo(
                "Activity Added",
                "Your activity has been added successfully!"
            )

            self.activity_date.delete(0, "end")
            self.activity_name.delete(0, "end")
            self.activity_description.delete(0, "end")

            self.update_activity_list()

    # =====================================
    # DISPLAY ACTIVITIES
    # =====================================

    def update_activity_list(self):

        for widget in self.activity_list.winfo_children():
            widget.destroy()

        trip = self.get_selected_trip()

        if not trip:

            ctk.CTkLabel(
                self.activity_list,
                text="Create a trip to start planning activities.",
                text_color="#7890A5",
                font=("Arial", 13)
            ).pack(anchor="w", pady=10)

            return

        daily_itinerary = trip.get("daily_itinerary", {})

        if not daily_itinerary:

            ctk.CTkLabel(
                self.activity_list,
                text="No activities planned yet.",
                text_color="#7890A5",
                font=("Arial", 13)
            ).pack(anchor="w", pady=10)

            return

        sorted_dates = sorted(
            daily_itinerary.keys(),
            key=lambda date: datetime.strptime(date, "%d-%m-%Y")
        )

        for date in sorted_dates:

            date_card = ctk.CTkFrame(
                self.activity_list,
                fg_color="#EDF6FD",
                corner_radius=12
            )
            date_card.pack(fill="x", pady=7)

            ctk.CTkLabel(
                date_card,
                text=f"📅 {date}",
                font=("Arial", 15, "bold"),
                text_color="#356B99"
            ).pack(anchor="w", padx=15, pady=(12, 5))

            for index, activity in enumerate(daily_itinerary[date]):

                activity_row = ctk.CTkFrame(
                    date_card,
                    fg_color="#FFFFFF",
                    corner_radius=10
                )
                activity_row.pack(fill="x", padx=12, pady=5)

                activity_info = ctk.CTkFrame(
                    activity_row,
                    fg_color="transparent"
                )
                activity_info.pack(
                    side="left",
                    fill="both",
                    expand=True,
                    padx=12,
                    pady=10
                )

                ctk.CTkLabel(
                    activity_info,
                    text=activity["name"],
                    font=("Arial", 14, "bold"),
                    text_color="#34536F",
                    anchor="w"
                ).pack(anchor="w")

                if activity.get("description"):

                    ctk.CTkLabel(
                        activity_info,
                        text=activity["description"],
                        font=("Arial", 12),
                        text_color="#7890A5",
                        anchor="w",
                        wraplength=350,
                        justify="left"
                    ).pack(anchor="w", pady=(3, 0))

                ctk.CTkButton(
                    activity_row,
                    text="Delete",
                    width=65,
                    height=30,
                    corner_radius=8,
                    fg_color="#E88787",
                    hover_color="#D66C6C",
                    command=lambda d=date, i=index: self.delete_activity(d, i)
                ).pack(side="right", padx=10)

            ctk.CTkFrame(
                date_card,
                height=5,
                fg_color="transparent"
            ).pack()

    # =====================================
    # DELETE ACTIVITY
    # =====================================

    def delete_activity(self, date, index):

        trip = self.get_selected_trip()

        if not trip:
            return

        confirm = messagebox.askyesno(
            "Delete Activity",
            "Are you sure you want to delete this activity?"
        )

        if not confirm:
            return

        daily_itinerary = trip.get("daily_itinerary", {})

        if date in daily_itinerary:

            daily_itinerary[date].pop(index)

            if not daily_itinerary[date]:
                del daily_itinerary[date]

        if self.save_trips():
            self.update_activity_list()
