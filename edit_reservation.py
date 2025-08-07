import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


class EditReservationWindow:
    def __init__(self, parent, reservation_data, refresh_callback):
        self.parent = parent
        self.reservation_data = reservation_data
        self.refresh_callback = refresh_callback
        self.parent.title("Edit Reeservation")
        self.parent.geometry("400x500")
        self.setup_ui()

    def setup_ui(self):
        form_frame = ttk.Frame(self.parent, padding="20")
        form_frame.pack(fill=tk.BOTH, expand=True)

        # Display reservation ID
        ttk.Label(form_frame, text=f"Reservation ID: {self.reservation_data[0]}").grid(row=0, column=0,
                                                                                        columnspan=2, pady=10)
        
        # Form fields (similar to booking.py but pre-filled)
        fields = ["Name", "Flight", "Departure", "Arrival", "Date", "Seat"]
        self.entries = {}

        for i, (field, value) in enumerate(zip(fields, self.reservation_data[1:]), 1):
            ttk.Label(form_frame, text=f"{field}:").grid(row=1, column=0, sticky=tk.W, pady=5)
            entry = ttk.Entry(form_frame, width=30)
            entry.insert(0, value)
            entry.grid(row=i, column=1, pady=5)
            self.entries[field.lower()] = entry

        # Buttons
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=7, column=0, columnspan=2, pady=20)

        ttk.Button(btn_frame, text="Save", command=self.save_changes).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Cancel", command=self.parent.destroy).pack(side=tk.LEFT, padx=5)

    def save_changes(self):
        try:
            # Update database
            conn = sqlite3.connect("flights.db")
            cursor = conn.cursor()

            cursor.execute('''
                    UPDATE reservations SET
                           passenger_name=?, flight_number=?, departure=?, arrival=?, date=?, seat=?
                           WHERE id = ?
                           ''', (
                                self.entries['name'].get(),
                                self.entries['flight'].get(),
                                self.entries['departure'].get(),
                                self.entries['arrival'].get(),
                                self.entries['date'].get(),
                                self.entries['seat'].get(),
                                self.reservation_data[0]
                           ))
            
            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Reservation updated!")
            self.refresh_callback() # Refresh the reservation view
            self.parent.destroy()

        except Exception as e:
            messagebox.showerror("Error", f"Update failed: {str(e)}")