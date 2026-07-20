import tkinter as tk
from tkinter import scrolledtext

def chatbot_reply(user_input):
    user_input = user_input.lower().strip()

    if user_input == "hello":
        return "Hi! 👋"

    elif user_input == "hi":
        return "Hello! 😊"

    elif user_input == "how are you":
        return "I'm fine, thanks! 😄"

    elif user_input == "what is your name":
        return "I'm a Basic Python Chatbot 🤖"

    elif user_input == "thank you":
        return "You're welcome! 😊"

    elif user_input == "bye":
        return "Goodbye! 👋"

    else:
        return "Sorry, I don't understand."

def send_message(event=None):
    user_message = entry.get().strip()

    if user_message == "":
        return

    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, "You: " + user_message + "\n")

    reply = chatbot_reply(user_message)
    chat_box.insert(tk.END, "Bot: " + reply + "\n\n")

    chat_box.config(state=tk.DISABLED)
    chat_box.yview(tk.END)

    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Basic Chatbot")
root.geometry("500x550")
root.configure(bg="#DDEEFF")

title = tk.Label(
    root,
    text="🤖 Basic Rule-Based Chatbot",
    font=("Arial", 16, "bold"),
    bg="#DDEEFF"
)
title.pack(pady=10)

chat_box = scrolledtext.ScrolledText(
    root,
    width=55,
    height=22,
    font=("Arial", 11),
    state=tk.DISABLED
)
chat_box.pack(padx=10, pady=10)

frame = tk.Frame(root, bg="#DDEEFF")
frame.pack(fill=tk.X, padx=10, pady=10)

entry = tk.Entry(frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))

entry.bind("<Return>", send_message)

send_button = tk.Button(
    frame,
    text="Send",
    command=send_message,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold")
)
send_button.pack(side=tk.RIGHT)

chat_box.config(state=tk.NORMAL)
chat_box.insert(
    tk.END,
    "Bot: Welcome! 😊\n"
    "Type: hello, hi, how are you, what is your name, thank you, bye.\n\n"
)
chat_box.config(state=tk.DISABLED)

root.mainloop()