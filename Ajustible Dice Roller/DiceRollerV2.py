import tkinter as tk
import random

# Function to run when label is clicked
def roll_dice(event):
    label.config(text=str(random.randint(1, 6)))

# Create window
root = tk.Tk()
root.title("Adjustable Dice Roller")

# Create label and bind click event
label = tk.Label(root, text="Click to roll!", font=("Arial", 16), cursor="hand2")
label.pack(pady=20)
label.bind("<Button-1>", roll_dice)

# Run app
root.mainloop()
# Code heavily used from online sources