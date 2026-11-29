
import customtkinter as ctk
import json
import shutil
import uuid
from pathlib import Path
from tkinter import messagebox, filedialog
from PIL import Image


class DestinationsPage(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent")

        self.project_folder = Path(__file__).resolve().parent.parent

        self.data_file = self.project_folder / "data" / "destinations.json"
        self.image_folder = self.project_folder / "assets" / "images"

        self.destinations = []
        self.image_refs = []

        self.load_destinations()

        self.create_header()
        self.create_controls()
        self.create_destination_area()

        self.display_destinations()

    # =====================================
    # LOAD DATA
    # =====================================

    def load_destinations(self):
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                self.destinations = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            self.destinations = []

    # =====================================
    # SAVE DATA
    # =====================================

    def save_destinations(self):
        try:
            self.data_file.parent.mkdir(parents=True, exist_ok=True)

            with open(self.data_file, "w", encoding="utf-8") as file:
                json.dump(
                    self.destinations,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        except OSError as error:
            messagebox.showerror(
                "Error",
                f"Failed to save data:\n{error}"
            )
            return False

    # =====================================
    # HEADER
    # =====================================

    def create_header(self):

        ctk.CTkLabel(
            self,
            text="Explore Destinations",
            font=("Arial", 26, "bold"),
            text_color="#356B99"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="Find your next favorite place to visit.",
            font=("Arial", 14),
            text_color="#34536F"
        ).pack(anchor="w", padx=20, pady=(0, 15))

    # =====================================
    # SEARCH AND FILTER
    # =====================================

    def create_controls(self):

        control_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        control_frame.pack(fill="x", padx=20, pady=10)

        self.search_entry = ctk.CTkEntry(
            control_frame,
            placeholder_text="Search destination...",
            height=40,
            corner_radius=12
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10)
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.display_destinations()
        )

        self.category_filter = ctk.CTkOptionMenu(
            control_frame,
            values=["All Categories"],
            width=160,
            height=40,
            command=lambda choice: self.display_destinations()
        )
        self.category_filter.pack(side="left")

        self.update_categories()

        ctk.CTkButton(
            self,
            text="+ Add Destination",
            height=40,
            corner_radius=12,
            fg_color="#5B9BD5",
            hover_color="#397CB5",
            command=self.add_destination
        ).pack(anchor="w", padx=20, pady=10)

    # =====================================
    # UPDATE CATEGORY FILTER
    # =====================================

    def update_categories(self):

        categories = sorted({
            destination["category"]
            for destination in self.destinations
            if destination.get("category")
        })

        self.category_filter.configure(
            values=["All Categories"] + categories
        )

        if self.category_filter.get() not in (
            ["All Categories"] + categories
        ):
            self.category_filter.set("All Categories")

    # =====================================
    # DESTINATION AREA
    # =====================================

    def create_destination_area(self):

        self.destination_area = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )

        self.destination_area.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

    # =====================================
    # FIND DESTINATION IMAGE
    # =====================================

    def get_destination_image(self, destination):

        # Use uploaded image first
        custom_image = destination.get("image")

        if custom_image:
            image_path = self.image_folder / custom_image

            if image_path.exists():
                return image_path

        # Use default images if no uploaded image
        name = destination.get("name", "").lower()

        image_mapping = {
            "borobudur": "borobudur.jpeg",
            "kuta": "kuta.jpeg",
            "bromo": "bromo.jpeg",
            "malioboro": "malioboro.jpeg",
            "toba": "toba.jpeg"
        }

        for keyword, filename in image_mapping.items():

            if keyword in name:

                image_path = self.image_folder / filename

                if image_path.exists():
                    return image_path

        return None

    # =====================================
    # DISPLAY DESTINATIONS
    # =====================================

    def display_destinations(self):

        for widget in self.destination_area.winfo_children():
            widget.destroy()

        self.image_refs = []

        search_text = self.search_entry.get().lower().strip()
        selected_category = self.category_filter.get()

        filtered_destinations = []

        for destination in self.destinations:

            name = destination.get("name", "").lower()
            city = destination.get("city", "").lower()
            category = destination.get("category", "")

            matches_search = (
                search_text in name or search_text in city
            )

            matches_category = (
                selected_category == "All Categories"
                or category == selected_category
            )

            if matches_search and matches_category:
                filtered_destinations.append(destination)

        if not filtered_destinations:

            ctk.CTkLabel(
                self.destination_area,
                text="No destinations found.",
                font=("Arial", 16),
                text_color="#34536F"
            ).pack(pady=40)

            return

        for destination in filtered_destinations:
            self.create_destination_card(destination)

    # =====================================
    # DESTINATION CARD
    # =====================================

    def create_destination_card(self, destination):

        card = ctk.CTkFrame(
            self.destination_area,
            fg_color="#FFFFFF",
            corner_radius=18,
            border_width=1,
            border_color="#DCEEFF"
        )

        card.pack(fill="x", pady=8)

        # Destination image

        image_path = self.get_destination_image(destination)

        if image_path:

            try:
                original_image = Image.open(image_path)

                destination_image = ctk.CTkImage(
                    light_image=original_image,
                    dark_image=original_image,
                    size=(190, 125)
                )

                self.image_refs.append(destination_image)

                ctk.CTkLabel(
                    card,
                    text="",
                    image=destination_image
                ).pack(
                    side="left",
                    padx=(15, 5),
                    pady=12
                )

            except Exception:

                ctk.CTkLabel(
                    card,
                    text="Image unavailable",
                    width=190,
                    height=125,
                    fg_color="#DCEEFF",
                    text_color="#356B99",
                    corner_radius=12
                ).pack(side="left", padx=(15, 5), pady=12)

        else:

            ctk.CTkLabel(
                card,
                text="No Image",
                width=190,
                height=125,
                fg_color="#DCEEFF",
                text_color="#356B99",
                corner_radius=12
            ).pack(side="left", padx=(15, 5), pady=12)

        # Destination information

        info_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        info_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        ctk.CTkLabel(
            info_frame,
            text=destination.get("name", "Unknown"),
            font=("Arial", 18, "bold"),
            text_color="#356B99"
        ).pack(anchor="w")

        ctk.CTkLabel(
            info_frame,
            text=(
                f'{destination.get("city", "")} | '
                f'{destination.get("category", "")}'
            ),
            font=("Arial", 13),
            text_color="#34536F"
        ).pack(anchor="w", pady=4)

        ctk.CTkLabel(
            info_frame,
            text=f'Ticket: Rp {destination.get("ticket_price", 0):,}',
            font=("Arial", 13, "bold"),
            text_color="#356B99"
        ).pack(anchor="w")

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
            width=75,
            command=lambda d=destination: self.show_details(d)
        ).pack(pady=3)

        ctk.CTkButton(
            button_frame,
            text="Edit",
            width=75,
            fg_color="#E6B85C",
            hover_color="#C99A3C",
            command=lambda d=destination: self.edit_destination(d)
        ).pack(pady=3)

        ctk.CTkButton(
            button_frame,
            text="Delete",
            width=75,
            fg_color="#D96C6C",
            hover_color="#B94D4D",
            command=lambda d=destination: self.delete_destination(d)
        ).pack(pady=3)

    # =====================================
    # SHOW DETAILS
    # =====================================

    def show_details(self, destination):

        messagebox.showinfo(
            destination["name"],
            f'Name: {destination["name"]}\n'
            f'City: {destination["city"]}\n'
            f'Category: {destination["category"]}\n\n'
            f'Description:\n{destination["description"]}\n\n'
            f'Ticket Price: Rp {destination["ticket_price"]:,}'
        )

    # =====================================
    # ADD DESTINATION
    # =====================================

    def add_destination(self):
        self.open_destination_form("Add Destination")

    # =====================================
    # EDIT DESTINATION
    # =====================================

    def edit_destination(self, destination):

        self.open_destination_form(
            "Edit Destination",
            destination
        )

    # =====================================
    # ADD / EDIT FORM
    # =====================================

    def open_destination_form(self, title, destination=None):

        window = ctk.CTkToplevel(self)
        window.title(title)
        window.geometry("450x650")
        window.resizable(False, False)
        window.transient(self.winfo_toplevel())
        window.grab_set()

        ctk.CTkLabel(
            window,
            text=title,
            font=("Arial", 23, "bold"),
            text_color="#356B99"
        ).pack(pady=20)

        entries = {}

        fields = [
            ("name", "Destination Name"),
            ("city", "City"),
            ("category", "Category"),
            ("description", "Description"),
            ("ticket_price", "Ticket Price (Rp)")
        ]

        for key, placeholder in fields:

            entry = ctk.CTkEntry(
                window,
                placeholder_text=placeholder,
                width=340,
                height=40
            )
            entry.pack(pady=9)

            if destination:
                entry.insert(
                    0,
                    str(destination.get(key, ""))
                )

            entries[key] = entry

        # Image selection

        selected_image = [None]

        current_image_name = (
            destination.get("image", "")
            if destination else ""
        )

        image_label = ctk.CTkLabel(
            window,
            text=(
                f"Current image: {current_image_name}"
                if current_image_name
                else "No image selected"
            ),
            font=("Arial", 12),
            text_color="#7890A5"
        )
        image_label.pack(pady=(12, 5))

        def choose_image():

            file_path = filedialog.askopenfilename(
                parent=window,
                title="Choose Destination Image",
                filetypes=[
                    ("Image Files", "*.png *.jpg *.jpeg"),
                    ("All Files", "*.*")
                ]
            )

            if file_path:

                selected_image[0] = Path(file_path)

                image_label.configure(
                    text=f"Selected: {selected_image[0].name}"
                )

        ctk.CTkButton(
            window,
            text="Choose Image",
            width=180,
            height=38,
            corner_radius=10,
            fg_color="#8AB9E0",
            hover_color="#659BCB",
            command=choose_image
        ).pack(pady=5)

        # Save function

        def save():

            name = entries["name"].get().strip()
            city = entries["city"].get().strip()
            category = entries["category"].get().strip()
            description = entries["description"].get().strip()
            price_text = entries["ticket_price"].get().strip()

            if not all([
                name,
                city,
                category,
                description,
                price_text
            ]):

                messagebox.showwarning(
                    "Incomplete Data",
                    "Please fill in all fields.",
                    parent=window
                )
                return

            try:
                ticket_price = int(price_text)

                if ticket_price < 0:
                    raise ValueError

            except ValueError:

                messagebox.showerror(
                    "Invalid Price",
                    "Ticket price must be a non-negative number.",
                    parent=window
                )
                return

            # Copy selected image into project folder

            image_filename = current_image_name

            if selected_image[0]:

                source_path = selected_image[0]
                allowed_extensions = [".png", ".jpg", ".jpeg"]

                if source_path.suffix.lower() not in allowed_extensions:

                    messagebox.showerror(
                        "Invalid Image",
                        "Please choose a PNG, JPG, or JPEG image.",
                        parent=window
                    )
                    return

                try:
                    self.image_folder.mkdir(
                        parents=True,
                        exist_ok=True
                    )

                    image_filename = (
                        f"{uuid.uuid4().hex}{source_path.suffix.lower()}"
                    )

                    destination_path = self.image_folder / image_filename

                    # Verify that the selected file is a valid image
                    with Image.open(source_path) as image:
                        image.verify()

                    shutil.copy2(source_path, destination_path)

                except Exception as error:

                    messagebox.showerror(
                        "Image Error",
                        f"Could not use this image:\n{error}",
                        parent=window
                    )
                    return

            # Update existing destination

            if destination:

                destination.update({
                    "name": name,
                    "city": city,
                    "category": category,
                    "description": description,
                    "ticket_price": ticket_price
                })

                if image_filename:
                    destination["image"] = image_filename

            # Create new destination

            else:

                new_id = max(
                    [d.get("id", 0) for d in self.destinations],
                    default=0
                ) + 1

                new_destination = {
                    "id": new_id,
                    "name": name,
                    "city": city,
                    "category": category,
                    "description": description,
                    "ticket_price": ticket_price
                }

                if image_filename:
                    new_destination["image"] = image_filename

                self.destinations.append(new_destination)

            if self.save_destinations():

                self.update_categories()
                self.display_destinations()

                window.destroy()

                messagebox.showinfo(
                    "Success",
                    "Destination saved successfully!"
                )

        ctk.CTkButton(
            window,
            text="Save Destination",
            width=200,
            height=42,
            corner_radius=12,
            fg_color="#5B9BD5",
            hover_color="#397CB5",
            command=save
        ).pack(pady=20)

    # =====================================
    # DELETE DESTINATION
    # =====================================

    def delete_destination(self, destination):

        confirm = messagebox.askyesno(
            "Delete Destination",
            f'Are you sure you want to delete '
            f'{destination["name"]}?'
        )

        if confirm:

            self.destinations.remove(destination)

            if self.save_destinations():

                self.update_categories()
                self.display_destinations()

                messagebox.showinfo(
                    "Success",
                    "Destination deleted successfully!"
                )
