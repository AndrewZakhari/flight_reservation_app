import tkinter as tk
from tkinter import ttk, messagebox
from database import add_reservation

class BookingWindow:
    def __init__(self, parent):
        self.parent = parent
        self.parent.title("Book Flight")
        self.parent.geometry("400x500")
        self.setup_ui()

    def setup_ui(self):
        # Form fields
        form_frame = ttk.Frame(self.parent, padding="20")
        form_frame.pack(fill=tk.BOTH, expand=True)

        # Passenger Name
        ttk.Label(form_frame, text="Passenger Name:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.name_entry = ttk.Entry(form_frame, width=30)
        self.name_entry.grid(row=0, column=1, pady=5)

        # Flight Number
        ttk.Label(form_frame, text="Flight Number:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.flight_entry = ttk.Entry(form_frame, width=30)
        self.flight_entry.grid(row=1, column=1, pady=5)

        # Departure 
        ttk.Label(form_frame, text="Departure:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.departure_entry = ttk.Entry(form_frame, width=30)
        self.departure_entry.grid(row=2, column=1, pady=5)

        # Arrival
        ttk.Label(form_frame, text="Arrival:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.arrival_entry = ttk.Entry(form_frame, width=30)
        self.arrival_entry.grid(row=3, column=1, pady=5)

        # Date
        ttk.Label(form_frame, text="Date (YYYY-MM-DD):").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.data_entry = ttk.Entry(form_frame, width=30)
        self.data_entry.grid(row=4, column=1, pady=5)

        # Seat 
        ttk.Label(form_frame, text="Seat:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.seat_entry = ttk.Entry(form_frame, width=30)
        self.seat_entry.grid(row=5, column=1, pady=5)

        # Buttons
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=20)

        ttk.Button(btn_frame, text="Book", command=self.book_flight).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=self.parent.destroy).pack(side=tk.LEFT, padx=5)

    def book_flight(self):
        try:
            data = (
                self.name_entry.get(),
                self.flight_entry.get(),
                self.departure_entry.get(),
                self.arrival_entry.get(),
                self.data_entry.get(),
                self.seat_entry.get()
            )

            if not all(data):
                messagebox.showerror("Error", "All fields are required!")
                return 
            
            add_reservation(data)
            messagebox.showinfo("Success", "Flight booked successfully!")
            self.parent.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Booking failed: {str(e)}")