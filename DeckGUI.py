import tkinter as tk
import ClashRoyaleDeckGenerator
import os
import sys
from PIL import Image, ImageTk

# Global variable to keep track of current image labels
current_image_labels = []


# Function to get the correct path for assets (works with PyInstaller)
def get_asset_path(filename):
    """Get the correct path for assets, works both in development and when packaged with PyInstaller"""
    if hasattr(sys, '_MEIPASS'):
        # Running in PyInstaller bundle
        return os.path.join(sys._MEIPASS, 'assets', filename)
    else:
        # Running in development
        return os.path.join('assets', filename)


# Function to convert card names to image filenames
def get_card_image_filename(card_name):
    """Converts card name to corresponding PNG filename"""
    return card_name.lower().replace(" ", "_") + ".png"


# Function to load and resize card images
def load_and_resize_image(card_name, size=(100, 120)):
    """Load and resize a card image from the assets folder"""
    try:
        # Get the image filename
        filename = get_card_image_filename(card_name)

        # Get the correct path (works with PyInstaller)
        image_path = get_asset_path(filename)

        # Load and resize the image
        image = Image.open(image_path)
        image = image.resize(size, Image.Resampling.LANCZOS)

        # Convert to PhotoImage for tkinter
        photo = ImageTk.PhotoImage(image)
        return photo
    except Exception as e:
        print(f"Error loading image for {card_name}: {e}")
        print(f"Tried to load from: {get_asset_path(get_card_image_filename(card_name))}")
        # Return None if image can't be loaded
        return None


# Function to load the default jynxzi_bowler image
def load_default_image(size=(100, 120)):
    """Load the default jynxzi_bowler.png image"""
    try:
        image_path = get_asset_path("jynxzi_bowler.png")
        image = Image.open(image_path)
        image = image.resize(size, Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(image)
        return photo
    except Exception as e:
        print(f"Error loading default image: {e}")
        print(f"Tried to load from: {get_asset_path('jynxzi_bowler.png')}")
        return None


# Function to clear previous deck display
def clear_deck_display():
    """Remove all current card image labels"""
    global current_image_labels
    for label in current_image_labels:
        label.destroy()
    current_image_labels = []


# Function to display deck as images in a grid with names underneath each card
def display_deck_images(deck):
    """Display the deck cards as images in a 2x4 grid with names underneath each image"""
    global current_image_labels

    # Clear any previous images
    clear_deck_display()

    # Create images for each card in the deck
    for i, card_name in enumerate(deck):
        # Calculate grid position (2 rows, 4 columns)
        row = (i // 4) * 2  # Multiply by 2 to leave space for names
        col = i % 4

        # Load the card image
        photo = load_and_resize_image(card_name)

        if photo:
            # Create label with image
            img_label = tk.Label(cards_frame, image=photo)
            img_label.image = photo  # Keep a reference to prevent garbage collection
            img_label.grid(row=row, column=col, padx=10, pady=10)
            current_image_labels.append(img_label)
        else:
            # Fallback: create text label if image fails to load
            fallback_label = tk.Label(cards_frame, text=card_name, font=("Arial", 12),
                                      relief="solid", borderwidth=2, width=15, height=6,
                                      bg="lightgray")
            fallback_label.grid(row=row, column=col, padx=10, pady=10)
            current_image_labels.append(fallback_label)

        # Create card name label underneath the image
        name_label = tk.Label(cards_frame, text=card_name, font=("Arial", 10))
        name_label.grid(row=row + 1, column=col, padx=10, pady=5)
        current_image_labels.append(name_label)


# Function to display default jynxzi_bowler images in all 8 positions
def display_default_images():
    """Display jynxzi_bowler.png in all 8 positions with empty names"""
    global current_image_labels

    # Clear any previous images
    clear_deck_display()

    # Load the default image once
    default_photo = load_default_image()

    # Create 8 positions with default image
    for i in range(8):
        # Calculate grid position (2 rows, 4 columns)
        row = (i // 4) * 2  # Multiply by 2 to leave space for names
        col = i % 4

        if default_photo:
            # Create label with default image
            img_label = tk.Label(cards_frame, image=default_photo)
            img_label.image = default_photo  # Keep a reference to prevent garbage collection
            img_label.grid(row=row, column=col, padx=10, pady=10)
            current_image_labels.append(img_label)
        else:
            # Fallback if default image can't be loaded
            fallback_label = tk.Label(cards_frame, text="Default", font=("Arial", 12),
                                      relief="solid", borderwidth=2, width=15, height=6,
                                      bg="lightgray")
            fallback_label.grid(row=row, column=col, padx=10, pady=10)
            current_image_labels.append(fallback_label)

        # Create empty name label underneath the image
        name_label = tk.Label(cards_frame, text="", font=("Arial", 10))
        name_label.grid(row=row + 1, column=col, padx=10, pady=5)
        current_image_labels.append(name_label)


# Updated to use images instead of text
def randomized_deck():
    deck = ClashRoyaleDeckGenerator.get_randomized_deck()
    label.config(text="Here is your randomized deck:")
    # Clear deck name label for randomized decks
    deck_name_label.config(text="")
    display_deck_images(deck)


# Updated to use images instead of text and show deck name
def random_good_deck():
    deck, deck_name = ClashRoyaleDeckGenerator.get_random_good_deck()
    label.config(text="Here is your random good deck:")
    # Display the deck name
    deck_name_label.config(text=f"Deck: {deck_name}")
    display_deck_images(deck)


# Creates the main window
root = tk.Tk()
root.title("Deck Generator GUI")
root.geometry("1600x900")

# Creates the label
label = tk.Label(root, text="Click buttons below for random decks", font=("Arial", 24))
label.pack(pady=20)

# Label to display deck name (for good decks)
deck_name_label = tk.Label(root, text="", font=("Arial", 18), fg="blue")
deck_name_label.pack(pady=10)

# Frame to hold card images in a grid
cards_frame = tk.Frame(root)
cards_frame.pack(pady=20)

# Display default images on startup
display_default_images()

# Creates buttons
button1 = tk.Button(root, text="Click for randomized deck", width=25, height=3, command=randomized_deck,
                    font=("Arial", 16))
button1.pack()

button2 = tk.Button(root, text="Click for a random good deck", width=25, height=3, command=random_good_deck,
                    font=("Arial", 16))
button2.pack(pady=60)

# Starts the main event loop
root.mainloop()