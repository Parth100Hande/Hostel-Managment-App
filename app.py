import os
import sys
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# Initialize room availability (by beds)
initial_availability = {
    "Single": 25,   # 25 beds in Single Bed Rooms
    "Dual": 100,    # 50 rooms with 100 beds (2 beds per room)
    "Triple": 150   # 50 rooms with 150 beds (3 beds per room)
}
availability = initial_availability.copy()

# Function to get resource path for images
def resource_path(relative_path):
    """ Get the absolute path to the resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Function to update availability display
def update_availability_display():
    availability_text = f"""Single Bed Rooms: {availability['Single']} beds available
Dual Bed Rooms: {availability['Dual']} beds available
Triple Bed Rooms: {availability['Triple']} beds available"""
    availability_box.config(text=availability_text)

# Function to reset room availability when all beds are booked
def reset_room_availability():
    global availability
    availability = initial_availability.copy()  # Reset to initial values
    update_availability_display()  # Update the display

# Function to handle form submission
def submit_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    phone = phone_entry.get().strip()
    address = address_entry.get().strip()
    room_type = room_type_var.get()

    if not name or not email or not phone or not address or not room_type:
        messagebox.showerror("Error", "All fields are required!")
        return

    if availability[room_type] > 0:
        availability[room_type] -= 1  # Reduce the number of available beds in the selected room type
        update_availability_display()  # Update the availability label

        confirmation_message = f"Application received from {name} for room type {room_type}."
        messagebox.showinfo("Form Submitted", confirmation_message)

        # Check if all beds are booked, and reset if necessary
        if sum(availability.values()) == 0:  # If all beds are booked
            reset_room_availability()  # Reset availability when all beds are booked
    else:
        messagebox.showerror("Error", f"No beds available in {room_type} rooms!")

# Function to display the room image based on the selected room type
def show_temp_image(room_type):
    img_path = ""
    if room_type == "Single":
        img_path = resource_path(r"D:\VU\Second Year\SEM 3\Project Based Learning with Python [PBL]\Project 1\Hostel Managment App\room1.jpg")
    elif room_type == "Dual":
        img_path = resource_path(r"D:\VU\Second Year\SEM 3\Project Based Learning with Python [PBL]\Project 1\Hostel Managment App\room2.jpg")
    elif room_type == "Triple":
        img_path = resource_path(r"D:\VU\Second Year\SEM 3\Project Based Learning with Python [PBL]\Project 1\Hostel Managment App\room3.jpg")

    try:
        img = Image.open(img_path)
        img = img.resize((200, 150), Image.LANCZOS)
        img_tk = ImageTk.PhotoImage(img)
        room_image_label.config(image=img_tk)
        room_image_label.image = img_tk  # Keep a reference to the image to avoid garbage collection
    except FileNotFoundError:
        messagebox.showerror("Error", f"Image not found: {img_path}")

# Create the main application window
root = tk.Tk()
root.title("Hostel Management Application")

# Create a main frame that will contain the canvas and scrollbar
main_frame = tk.Frame(root, bg="#FFA07A")  # Background color for main frame
main_frame.pack(fill="both", expand=True)

# Create a canvas widget for scrolling
canvas = tk.Canvas(main_frame, bg="#FFA07A")
canvas.pack(side="left", fill="both", expand=True)

# Add a scrollbar to the canvas
scrollbar = tk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
scrollbar.pack(side="right", fill="y")

# Configure the canvas to work with the scrollbar
canvas.configure(yscrollcommand=scrollbar.set)

# Create a frame inside the canvas to hold the actual content
content_frame = tk.Frame(canvas, bg="#FFA07A")
canvas.create_window((0, 0), window=content_frame, anchor="nw")  # Top-left anchor for content

# Room image display area
room_image_label = tk.Label(content_frame, bg="#FFA07A")
room_image_label.pack(pady=10)

# Form heading
form_label = tk.Label(content_frame, text="Hostel Booking Form", font=("Arial", 16), bg="#FFA07A")
form_label.pack(pady=10)

# Name input
name_label = tk.Label(content_frame, text="Name:", bg="#FFA07A")
name_label.pack()
name_entry = tk.Entry(content_frame)
name_entry.pack(pady=5)

# Email input
email_label = tk.Label(content_frame, text="Email:", bg="#FFA07A")
email_label.pack()
email_entry = tk.Entry(content_frame)
email_entry.pack(pady=5)

# Phone number input
phone_label = tk.Label(content_frame, text="Phone Number:", bg="#FFA07A")
phone_label.pack()
phone_entry = tk.Entry(content_frame)
phone_entry.pack(pady=5)

# Address input
address_label = tk.Label(content_frame, text="Address:", bg="#FFA07A")
address_label.pack()
address_entry = tk.Entry(content_frame)
address_entry.pack(pady=5)

# Charges label
charges_label = tk.Label(content_frame, text="Room Charges:", font=("Arial", 14), bg="#FFA07A")
charges_label.pack(pady=10)

charges_text = """Single Bed Room: 8000 Rs per bed/month
Dual Bed Rooms: 4000 Rs per bed/month
Triple Bed Rooms: 3000 Rs per bed/month
"""
charges_box = tk.Label(content_frame, text=charges_text, justify="left", bg="#FFA07A")
charges_box.pack()

# Availability of rooms
availability_label = tk.Label(content_frame, text="Room Availability:", font=("Arial", 14), bg="#FFA07A")
availability_label.pack(pady=10)

availability_text = f"""Single Bed Rooms: {availability['Single']} beds available
Dual Bed Rooms: {availability['Dual']} beds available
Triple Bed Rooms: {availability['Triple']} beds available"""
availability_box = tk.Label(content_frame, text=availability_text, justify="left", bg="#FFA07A")
availability_box.pack(pady=5)

# Room Type input (Radio buttons)
room_type_var = tk.StringVar()
room_type_var.set(None)

room_type_label = tk.Label(content_frame, text="Room Type:", bg="#FFA07A")
room_type_label.pack()

room_type_single = tk.Radiobutton(content_frame, text="Single Bed Room", variable=room_type_var, value="Single", bg="#FFA07A", command=lambda: show_temp_image("Single"))
room_type_dual = tk.Radiobutton(content_frame, text="Dual Bed Room", variable=room_type_var, value="Dual", bg="#FFA07A", command=lambda: show_temp_image("Dual"))
room_type_triple = tk.Radiobutton(content_frame, text="Triple Bed Room", variable=room_type_var, value="Triple", bg="#FFA07A", command=lambda: show_temp_image("Triple"))

room_type_single.pack()
room_type_dual.pack()
room_type_triple.pack()

# Submit button
submit_button = tk.Button(content_frame, text="Submit", command=submit_form)
submit_button.pack(pady=20)

# Hostel Policies
policies_label = tk.Label(content_frame, text="Hostel Policies:", font=("Arial", 14), bg="#FFA07A")
policies_label.pack(pady=10)

policies_text = """1. At morning the hostel gates open at 6 AM and close at 10 PM.
2. Respect quiet hours (10 PM - 6 AM).
3. No smoking and drinking inside the hostel premises.
4. Students must keep rooms clean.
5. Pets are not allowed.
6. Everyone should be inside the hostel before 10 PM in the evening.
"""
policies_box = tk.Label(content_frame, text=policies_text, justify="left", bg="#FFA07A")
policies_box.pack(pady=5)

# Update the scroll region
def on_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

content_frame.bind("<Configure>", on_configure)

# Start the Tkinter event loop
root.mainloop()
