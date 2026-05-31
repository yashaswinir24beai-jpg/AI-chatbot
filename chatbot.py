from tkinter import *
responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Welcome to the Student Support Chatbot.",
    "course": "We offer AI, CSE, ECE, Mechanical and Civil Engineering courses.",
    "exam": "Exams are conducted at the end of each semester.",
    "placement": "Top companies visit the campus for placements.",
    "fees": "Please contact the accounts section for fee details.",
    "attendance": "Minimum 75% attendance is required.",
    "library": "The library is open from 8 AM to 8 PM.",
    "hostel": "Hostel facilities are available for both boys and girls.",
    "canteen": "The college canteen is open from 8 AM to 5 PM.",
    "admission": "Admissions are based on eligibility criteria and entrance exams.",
    "contact": "You can contact the college office during working hours.",
    "principal": "The principal can be contacted through the administration office.",
    "scholarship": "Scholarships are available for eligible students.",
    "sports": "The college provides indoor and outdoor sports facilities.",
    "holiday": "Please refer to the academic calendar for holiday details.",
    "department": "The college has multiple departments including AI, CSE, ECE and Mechanical.",
    "lab": "Computer and engineering labs are available for practical learning.",
    "wifi": "Free Wi-Fi is available on campus for students.",
    "bus": "College bus transportation is available on selected routes.",
    "thanks": "You're welcome! Have a great day.",
    "bye": "Goodbye! Feel free to chat again."
}

def send_message():
    user_message = entry.get().lower().strip()

    if user_message == "":
        return

    chat_area.insert(END, "You: " + user_message + "\n")

    reply = "Sorry, I don't understand your question."

    for key in responses:
        if key in user_message:
            reply = responses[key]
            break

    chat_area.insert(END, "Bot: " + reply + "\n\n")
    chat_area.see(END)

    entry.delete(0, END)

# Main Window
root = Tk()
root.title("AI-Powered Student Support Chatbot")
root.geometry("600x500")

# Heading
heading = Label(
    root,
    text="AI-Powered Student Support Chatbot",
    font=("Arial", 16, "bold")
)
heading.pack(pady=10)

# Chat Area
chat_area = Text(root, height=20, width=70)
chat_area.pack(pady=10)

# Input Frame
frame = Frame(root)
frame.pack()

entry = Entry(frame, width=50)
entry.pack(side=LEFT, padx=5)

send_btn = Button(frame, text="Send", command=send_message)
send_btn.pack(side=LEFT)

root.mainloop()