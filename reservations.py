import tkinter as tk
from tkinter import ttk, messagebox
from database import get_reservations, delete_reservation
from edit_reservation import EditReservationWindow

class ReservationsWindow:
    def __init__(self, parent):
        self.parent = parent
        self.parent.title("View Reservations")
        self.parent.geometry("800x400")
        self.setup_ui()
        self.load_reservations()

    def setup_ui(self):
        # Treeview for reservations
        columns = ("ID", "Name", "Flight", "Departure", "Arrival", "Date", "Seat")
        self.tree = ttk.Treeview(self.parent, columns=columns, show="headings")

        # Define headings
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)

        # Scrollbar
        scrollbar = ttk.Scrollbar(self.parent, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Pack elements
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Edit button
        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill=tk.X, padx=10, pady=5)
        ttk.Button(btn_frame, text="Edit Selected", command=self.edit_reservation).pack(side=tk.TOP)
        ttk.Button(btn_frame, text="Delete Selected", command=self.delete_reservation).pack(side=tk.TOP, pady=5)
        ttk.Button(btn_frame, text="Refresh", command=self.load_reservations).pack(side=tk.TOP, pady=5)

    def load_reservations(self):
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Load reservations
        reservations = get_reservations()
        for res in reservations:
            self.tree.insert("", tk.END, values=res)

    def edit_reservation(self):
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])
            reservation_data = item['values']
            EditReservationWindow(tk.Toplevel(self.parent), reservation_data, self.load_reservations)

    def delete_reservation(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a reservation to delete!")
            return 
        
        # Confirm Deletion
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this reservation?"):
            try: 
                item = self.tree.item(selected[0])
                reservation_id = item["values"][0]

                delete_reservation(reservation_id)
                messagebox.showinfo("Success", "Reservation deleted successfully!")
                self.load_reservations() # Refresh the view

            except Exception as e:
                messagebox.showerror("Error", f"Delete failed: {str(e)}")