import tkinter as tk
from home import HomeWindow
from database import init_db


def main():
    init_db()
    root = tk.Tk()
    root.title("Flight Reservation System")
    root.geometry("800x600")
    app = HomeWindow(root)
    root.mainloop()


if __name__ == '__main__':
    main()