import tkinter as tk 
from tkinter import ttk
from booking import BookingWindow
from reservations import ReservationsWindow


class HomeWindow:
    def __init__(self, parent):
        self.parent = parent
        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.parent, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = ttk.Label(main_frame, text="Flight Reservation System",
                                 font=("Arial", 20, "bold"))
        title_label.pack(pady=20)

        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=30)

        ttk.Button(btn_frame, text="Book Flight", command=self.open_booking).pack(pady=10)
        ttk.Button(btn_frame, text="View Reservations", command=self.open_reservations).pack(pady=10)
        ttk.Button(btn_frame, text="Exit", command=self.parent.quit).pack(pady=10)

    def open_booking(self):
        BookingWindow(tk.Toplevel(self.parent))

    def open_reservations(self):
        ReservationsWindow(tk.Toplevel(self.parent))