import tkinter as tk
from Planets import *


# GUI SETUP
window = tk.Tk()
window.title("Planet Information")
window.geometry("800x500")

# Welcome label
label = tk.Label(window, text="Welcome to the Planet Information App!")
label.pack(pady=10)

# Instruction label for users (with example question)
label1 = tk.Label(
    window,
    text='Enter a question about the planets below e.g "What is the mass of Jupiter?"',
    font=("Arial", 12, "italic")
)
label1.pack(pady=25)

# Input field for user questions
entry = tk.Entry(window, width=50, font=("Arial", 12))
entry.pack(pady=50, ipady=5)

# Default placeholder text
entry.insert(0, "What would you like to know about the planets?")

# Output label (where all answers are displayed in GUI)
answer_label = tk.Label(window, text="")
answer_label.pack(pady=20)



# INTENT DETECTION FUNCTION
def detect_intent(q):
    q = q.lower()

    # Detect mass-related questions
    if any(word in q for word in ["mass", "heavy", "weight", "massive", "big", "small"]):
        return "mass"

    # Detect moon-related questions
    if any(word in q for word in ["moon", "moons", "satellite", "satellites"]):
        return "moons"

    # Detect distance-related questions
    if any(word in q for word in ["distance", "far", "away", "from the sun"]):
        return "distance"

    # Default intent: full information
    return "full"


# MAIN PROGRAM LOGIC
def start_program():

    # Get user input from GUI
    question = entry.get()

    # Handle empty input case
    if question.strip() == "":
        answer_label.config(text="Please enter a question about a planet.")
        return

    # Find matching planet object from input
    p = calling_planet(question)

    # Clean question for better matching
    q = question.lower().replace("?", "").replace(",", "").replace("'s", "")

    if "pluto" in q:
        answer_label.config(text="No, Pluto is not a planet (it is classified as a dwarf planet).")
        return

    # Determine user intent based on keywords in the question
    intent = detect_intent(q)


    # SPECIAL CASE: PLANET CHECK
    if "planet" in q and ("is" in q or "in" in q):
        if p:
            answer_label.config(text=f"Yes, {p.name} is a planet.")
        else:
            answer_label.config(text="That object is not a planet in our solar system.")
        return

   
    # NO PLANET FOUND HANDLING
    if p is None:
        answer_label.config(text="No planet found in that question. Please ask about a specific planet.")
        return

   
    # INTENT-BASED RESPONSES
    if intent == "mass":
        answer_label.config(text=p.get_mass())

    elif intent == "moons":
        answer_label.config(text=p.get_moons())

    elif intent == "distance":
        answer_label.config(text=p.get_distance_from_sun())

    else:
        # Default fallback: full planet information
        answer_label.config(text=str(p))



# BUTTON (EVENT TRIGGER)

# Calls main function when clicked
button_start = tk.Button(window, text='Search', command=start_program)
button_start.pack(pady=0)

button_clear = tk.Button(window, text='Clear', command=lambda: entry.delete(0, tk.END))
button_clear.pack(pady=10)


# Start GUI loop
window.mainloop()




