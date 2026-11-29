
import customtkinter as ctk
import json
from pathlib import Path
from tkinter import messagebox


class BudgetPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.data_file = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "trips.json"
        )

        self.trips = []

        self.load_trips()

        self.create_header()
        self.create_budget_form()
        self.create_summary()

        self.load_selected_trip()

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
                f"Failed to save budget:\n{error}"
            )

            return False

    # =====================================
    # HEADER
    # =====================================

    def create_header(self):

        ctk.CTkLabel(
            self,
            text="Budget Planner",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 5)
        )

        ctk.CTkLabel(
            self,
            text="Manage your travel expenses.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

    # =====================================
    # BUDGET FORM
    # =====================================

    def create_budget_form(self):

        self.budget_card = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )

        self.budget_card.pack(
            fill="x",
            padx=20,
            pady=10
        )

        ctk.CTkLabel(
            self.budget_card,
            text="Select Your Trip",
            font=("Arial", 16, "bold"),
            text_color="#356B99"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 8)
        )

        trip_names = [
            trip["trip_name"]
            for trip in self.trips
        ]

        if not trip_names:
            trip_names = ["No trips available"]

        self.trip_menu = ctk.CTkOptionMenu(
            self.budget_card,
            values=trip_names,
            height=40,
            command=self.load_selected_trip
        )

        self.trip_menu.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

        self.budget_label = ctk.CTkLabel(
            self.budget_card,
            text="Total Budget: Rp 0",
            font=("Arial", 16, "bold"),
            text_color="#356B99"
        )

        self.budget_label.pack(
            anchor="w",
            padx=20,
            pady=(0, 15)
        )

        self.transport = self.create_input(
            "Transportation (Rp)"
        )

        self.accommodation = self.create_input(
            "Accommodation (Rp)"
        )

        self.food = self.create_input(
            "Food (Rp)"
        )

        self.tickets = self.create_input(
            "Tickets (Rp)"
        )

        ctk.CTkButton(
            self.budget_card,
            text="Calculate Budget",
            height=42,
            command=self.calculate_budget
        ).pack(
            fill="x",
            padx=20,
            pady=(10, 8)
        )

        ctk.CTkButton(
            self.budget_card,
            text="Save Expenses",
            height=42,
            fg_color="#5B9BD5",
            hover_color="#397CB5",
            command=self.save_expenses
        ).pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

    # =====================================
    # INPUT FIELD
    # =====================================

    def create_input(self, placeholder):

        entry = ctk.CTkEntry(
            self.budget_card,
            placeholder_text=placeholder,
            height=40,
            corner_radius=10
        )

        entry.pack(
            fill="x",
            padx=20,
            pady=7
        )

        return entry

    # =====================================
    # SUMMARY
    # =====================================

    def create_summary(self):

        self.summary_card = ctk.CTkFrame(
            self,
            fg_color="#DCEEFF",
            corner_radius=20
        )

        self.summary_card.pack(
            fill="x",
            padx=20,
            pady=10
        )

        ctk.CTkLabel(
            self.summary_card,
            text="Budget Summary",
            font=("Arial", 19, "bold"),
            text_color="#356B99"
        ).pack(
            anchor="w",
            padx=20,
            pady=(20, 10)
        )

        self.expense_label = ctk.CTkLabel(
            self.summary_card,
            text="Total Expenses: Rp 0",
            font=("Arial", 15),
            text_color="#34536F"
        )

        self.expense_label.pack(
            anchor="w",
            padx=20,
            pady=5
        )

        self.remaining_label = ctk.CTkLabel(
            self.summary_card,
            text="Remaining Budget: Rp 0",
            font=("Arial", 15, "bold"),
            text_color="#356B99"
        )

        self.remaining_label.pack(
            anchor="w",
            padx=20,
            pady=5
        )

        self.status_label = ctk.CTkLabel(
            self.summary_card,
            text="Enter your expenses to calculate.",
            font=("Arial", 14),
            text_color="#34536F"
        )

        self.status_label.pack(
            anchor="w",
            padx=20,
            pady=(5, 20)
        )

    # =====================================
    # GET SELECTED TRIP
    # =====================================

    def get_selected_trip(self):

        selected_name = self.trip_menu.get()

        for trip in self.trips:

            if trip.get("trip_name") == selected_name:
                return trip

        return None

    # =====================================
    # LOAD SELECTED TRIP
    # =====================================

    def load_selected_trip(self, choice=None):

        self.load_trips()

        trip_names = [
            trip["trip_name"]
            for trip in self.trips
        ]

        if not trip_names:

            self.trip_menu.configure(
                values=["No trips available"]
            )

            self.trip_menu.set("No trips available")

            self.clear_inputs()
            self.budget_label.configure(
                text="Total Budget: Rp 0"
            )

            self.update_summary(0, 0)
            return

        current_choice = self.trip_menu.get()

        if current_choice not in trip_names:
            current_choice = trip_names[0]

        self.trip_menu.configure(values=trip_names)
        self.trip_menu.set(current_choice)

        trip = self.get_selected_trip()

        if not trip:
            return

        self.budget_label.configure(
            text=f'Total Budget: Rp {trip.get("total_budget", 0):,}'
        )

        expenses = trip.get("expenses", {})

        self.set_input(self.transport, expenses.get("transport", 0))
        self.set_input(self.accommodation, expenses.get("accommodation", 0))
        self.set_input(self.food, expenses.get("food", 0))
        self.set_input(self.tickets, expenses.get("tickets", 0))

        self.calculate_budget()

    # =====================================
    # SET INPUT
    # =====================================

    def set_input(self, entry, value):

        entry.delete(0, "end")
        entry.insert(0, str(value))

    # =====================================
    # CLEAR INPUTS
    # =====================================

    def clear_inputs(self):

        for entry in [
            self.transport,
            self.accommodation,
            self.food,
            self.tickets
        ]:

            entry.delete(0, "end")

    # =====================================
    # READ EXPENSES
    # =====================================

    def get_expenses(self):

        entries = {
            "transport": self.transport,
            "accommodation": self.accommodation,
            "food": self.food,
            "tickets": self.tickets
        }

        expenses = {}

        for category, entry in entries.items():

            value = entry.get().strip()

            if value == "":
                value = "0"

            try:

                amount = int(value)

                if amount < 0:
                    raise ValueError

                expenses[category] = amount

            except ValueError:

                messagebox.showerror(
                    "Invalid Expense",
                    "Please enter non-negative numbers only."
                )

                return None

        return expenses

    # =====================================
    # CALCULATE BUDGET
    # =====================================

    def calculate_budget(self):

        trip = self.get_selected_trip()

        if not trip:
            return

        expenses = self.get_expenses()

        if expenses is None:
            return

        total_expenses = sum(expenses.values())

        total_budget = trip.get("total_budget", 0)

        remaining = total_budget - total_expenses

        self.update_summary(
            total_expenses,
            remaining
        )

    # =====================================
    # UPDATE SUMMARY
    # =====================================

    def update_summary(self, total_expenses, remaining):

        self.expense_label.configure(
            text=f"Total Expenses: Rp {total_expenses:,}"
        )

        self.remaining_label.configure(
            text=f"Remaining Budget: Rp {remaining:,}"
        )

        if remaining < 0:

            self.status_label.configure(
                text="Warning! You are over budget.",
                text_color="#D9534F"
            )

        elif remaining == 0:

            self.status_label.configure(
                text="You have used your entire budget.",
                text_color="#D99A35"
            )

        else:

            self.status_label.configure(
                text="Your budget is still available.",
                text_color="#27845A"
            )

    # =====================================
    # SAVE EXPENSES
    # =====================================

    def save_expenses(self):

        trip = self.get_selected_trip()

        if not trip:

            messagebox.showwarning(
                "No Trip",
                "Please create a trip in My Itinerary first."
            )

            return

        expenses = self.get_expenses()

        if expenses is None:
            return

        trip["expenses"] = expenses

        if self.save_trips():

            self.calculate_budget()

            messagebox.showinfo(
                "Success",
                "Your expenses have been saved successfully!"
            )
