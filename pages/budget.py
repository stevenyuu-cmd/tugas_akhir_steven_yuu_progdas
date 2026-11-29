
import customtkinter as ctk


class BudgetPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.create_header()
        self.create_budget_form()

    def create_header(self):
        ctk.CTkLabel(
            self,
            text="Budget Planner",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="Manage your travel expenses.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(anchor="w", padx=20, pady=(0, 20))

    def create_budget_form(self):
        budget_card = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )
        budget_card.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            budget_card,
            text="Your Travel Budget",
            font=("Arial", 19, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 10))

        self.total_budget = self.create_input(
            budget_card, "Total budget (Rp)"
        )

        self.transport = self.create_input(
            budget_card, "Transportation (Rp)"
        )

        self.accommodation = self.create_input(
            budget_card, "Accommodation (Rp)"
        )

        self.food = self.create_input(
            budget_card, "Food (Rp)"
        )

        self.tickets = self.create_input(
            budget_card, "Tickets (Rp)"
        )

    def create_input(self, parent, placeholder):
        entry = ctk.CTkEntry(
            parent,
            placeholder_text=placeholder,
            width=300,
            height=40
        )
        entry.pack(anchor="w", padx=20, pady=8)
        return entry
