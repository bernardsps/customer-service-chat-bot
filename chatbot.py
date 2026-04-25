import tkinter as tk
from tkinter import scrolledtext
import random

# Contact info
PHONE = "9876543210"
EMAIL = "support@bot.com"

# Responses
responses = {
    "greeting": [
        "Hello! How can I assist you today?",
        "Hi there! Need any help?",
        "Welcome! How may I help you?"
    ],
    "hours": ["We are open from 9 AM to 6 PM, Monday to Saturday."],
    "location": ["We are located in Bangalore, India."],
    "contact": [f"You can contact us at {EMAIL} or call {PHONE}."],
    "refund": ["Refunds are processed within 5-7 working days."],
    "services": ["We offer web development, app development, and IT support services."],
    "payment": ["We accept credit cards, debit cards, UPI, and net banking."],
    "bye": ["Goodbye! Have a great day!", "Thanks for contacting us!"]
}

# NLP function
def get_response(user_input):
    user_input = user_input.lower()

    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return random.choice(responses["greeting"])

    elif any(word in user_input for word in ["time", "hours", "open"]):
        return responses["hours"][0]

    elif any(word in user_input for word in ["location", "where", "address"]):
        return responses["location"][0]

    elif any(word in user_input for word in ["contact", "phone", "email", "call"]):
        return responses["contact"][0]

    elif any(word in user_input for word in ["refund", "return", "money back"]):
        return responses["refund"][0]

    elif any(word in user_input for word in ["service", "offer"]):
        return responses["services"][0]

    elif any(word in user_input for word in ["payment", "pay"]):
        return responses["payment"][0]

    elif "bye" in user_input:
        return random.choice(responses["bye"])

    else:
        return "Sorry, I didn't understand that. Please try again."

# Send message function
def send_message():
    user_text = entry_box.get()
    chat_area.insert(tk.END, "You: " + user_text + "\n")

    response = get_response(user_text)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    entry_box.delete(0, tk.END)
    chat_area.yview(tk.END)

# GUI Window
window = tk.Tk()
window.title("CHAT WITH MY BOT SUPPORT")
window.geometry("500x600")
window.configure(bg="#f0f0f0")

# Chat area
chat_area = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Arial", 12))
chat_area.place(x=10, y=10, width=480, height=450)

# Entry box
entry_box = tk.Entry(window, font=("Arial", 14))
entry_box.place(x=10, y=480, width=350, height=40)

# Send button
send_button = tk.Button(window, text="Send", font=("Arial", 12), bg="#5B4CAF", fg="white", command=send_message)
send_button.place(x=370, y=480, width=120, height=40)

# Run app
window.mainloop()