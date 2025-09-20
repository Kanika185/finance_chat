import tkinter as tk
from tkinter import scrolledtext
import datetime

# ---------------- Bot Logic ---------------- #
def get_bot_response(user_input):
    user_input = user_input.lower()

    if "save" in user_input:
        return "💰 Saving Tip: Try the 50/30/20 rule! 50% needs, 30% wants, 20% savings."
    elif "tax" in user_input:
        return "🧾 Tax Advice: Make sure to check if you're eligible for deductions like HRA or 80C."
    elif "invest" in user_input:
        return "📈 Investment Idea: Consider diversified mutual funds or ETFs for balanced growth."
    elif "hello" in user_input or "hi" in user_input:
        return "👋 Hey there! I'm your Personal Finance Bot. Ask me about saving, taxes, or investing!"
    elif "bye" in user_input:
        return "👋 Goodbye! Stay financially smart!"
    else:
        return "🤖 I'm not sure about that. Try asking about saving, taxes, or investments."

# ---------------- GUI Setup ---------------- #
def send_message():
    user_input = user_entry.get()
    if user_input.strip() == "":
        return

    chat_log.insert(tk.END, "🧑 You: " + user_input + "\n", "user")
    bot_response = get_bot_response(user_input)
    chat_log.insert(tk.END, "🤖 Bot: " + bot_response + "\n\n", "bot")

    user_entry.delete(0, tk.END)
    chat_log.yview(tk.END)

# Create the main window
root = tk.Tk()
root.title("Personal Finance Chatbot 💸")
root.attributes('-fullscreen', True)
root.configure(bg="#1e1e2f")

# Top Label
title_label = tk.Label(root, text="Personal Finance Chatbot 💸", font=("Helvetica", 24, "bold"), bg="#1e1e2f", fg="#ffffff")
title_label.pack(pady=10)

# Chat log
chat_log = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Courier New", 14), bg="#2a2a40", fg="#ffffff", height=25)
chat_log.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
chat_log.tag_config("user", foreground="#72DDF7")
chat_log.tag_config("bot", foreground="#A3F7BF")

# Entry and Send Button Frame
bottom_frame = tk.Frame(root, bg="#1e1e2f")
bottom_frame.pack(fill=tk.X, padx=20, pady=10)

user_entry = tk.Entry(bottom_frame, font=("Helvetica", 16), bg="#ffffff", fg="#000000")
user_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,10), ipady=10)

send_button = tk.Button(bottom_frame, text="Send 💬", font=("Helvetica", 16, "bold"), bg="#4CAF50", fg="white", command=send_message)
send_button.pack(side=tk.RIGHT)

# ESC key to exit fullscreen
def exit_fullscreen(event=None):
    root.attributes("-fullscreen", False)

root.bind("<Escape>", exit_fullscreen)

# Focus on input at start
user_entry.focus()

# Start with greeting
chat_log.insert(tk.END, "🤖 Bot: Hello! I'm your Personal Finance Assistant. Ask me about saving, taxes, or investing! 💡\n\n", "bot")

# Run the app
root.mainloop()
