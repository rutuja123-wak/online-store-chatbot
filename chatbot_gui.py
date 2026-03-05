import tkinter as tk
from tkinter import scrolledtext

window = tk.Tk()
window.title("Student Support Chatbot")
window.geometry("600x700")
window.configure(bg="#9da6b9")

# ================= HEADER =================
header = tk.Frame(window, bg="#3d73aa", height=60)
header.pack(fill=tk.X)

title = tk.Label(header, text="🎓 Student Support Chatbot",
                 font=("Segoe UI", 18, "bold"),
                 bg="#082A4D", fg="white")
title.pack(pady=10)

# ================= CHAT AREA =================
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    font=("Segoe UI", 11),
    bg="white",
    fg="black"
)
chat_area.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)
chat_area.config(state=tk.DISABLED)

# ================= INPUT FRAME =================
input_frame = tk.Frame(window, bg="#f2f4f8")
input_frame.pack(fill=tk.X, padx=10, pady=10)

user_input = tk.Entry(input_frame, font=("Segoe UI", 12))
user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,10), ipady=6)

send_button = tk.Button(input_frame, text="Send",
                        font=("Segoe UI", 11, "bold"),
                        bg="#074b77", fg="white",
                        padx=20, pady=5)
send_button.pack(side=tk.RIGHT)

# ================= DATA =================
qa = {
# Greetings
"hello":"Hello! How can I help you?",
"hi":"Hi! Welcome to Student Support System.",
"good morning":"Good morning! How can I assist you?",
"good afternoon":"Good afternoon! What can I help you with?",
"good evening":"Good evening! How may I help you?",
"how are you":"I'm doing great! How can I help you today?",
"what is your name":"I am the Student Support Chatbot.",
"who created you":"I was created to assist students.",
"what can you do":"I can help with admissions, courses, exams, and fees.",
"are you a human":"No, I am a chatbot.",

# Admission
"how do i apply for admission":"You can apply through the college admission portal.",
"what are the eligibility criteria":"Eligibility depends on the course you choose.",
"what documents are required":"Marksheet, ID proof, and application form.",
"is entrance exam required":"Yes, for some courses.",
"when is last date for admission":"Please check the admission notice on website.",
"can i apply online":"Yes, online application is available.",
"how to check admission status":"Login to admission portal to check status.",
"is hostel facility available":"Yes, hostel facility is available.",
"what courses are offered":"We offer Engineering, Science, Arts and Commerce.",
"can i change my course after admission":"Yes, within the first semester.",

# Courses
"what courses are available":"Multiple undergraduate and postgraduate courses are available.",
"how do i register for courses":"Login and select courses from student portal.",
"can i change my subjects":"Yes, before the deadline.",
"what is syllabus":"Syllabus is available on college website.",
"how many subjects per semester":"Usually 5 to 6 subjects.",
"do you offer online classes":"Yes, some courses are available online.",
"what is course duration":"Most courses are 3 or 4 years.",
"are internships available":"Yes, internships are provided.",
"can i take extra courses":"Yes, with permission.",
"who is my course coordinator":"Check details in student dashboard.",

# Exams
"when are exams":"Exams are conducted at the end of each semester.",
"how do i get exam timetable":"Exam timetable is available on notice board and website.",
"how to apply for exam":"Apply through student portal.",
"what is passing marks":"Minimum 40% is required to pass.",
"what if i fail an exam":"You can apply for re-exam.",
"how to check exam results":"Results are published online.",
"can i reappear for exam":"Yes, in the next semester.",
"what is internal assessment":"It includes tests and assignments.",
"how many attempts are allowed":"Maximum three attempts.",
"when will results be declared":"Within one month after exams.",

# Fees
"what is the fee structure":"Fee structure depends on your course.",
"how do i pay fees":"Fees can be paid online.",
"is installment allowed":"Yes, for selected students.",
"what if i miss fee deadline":"Late fee will be charged.",
"is scholarship available":"Yes, scholarships are available.",
"how to apply for scholarship":"Apply through scholarship portal.",
"can i get fee receipt":"Yes, download from portal.",
"is fee refundable":"Only under certain conditions.",
"do you accept online payment":"Yes, we accept online payments.",
"what payment methods are accepted":"UPI, cards and net banking.",

# Attendance
"what is minimum attendance required":"Minimum 75% attendance is required.",
"how to check attendance":"Check attendance in student portal.",
"what if attendance is low":"You may not be allowed to appear for exams.",
"can i get attendance report":"Yes, download from portal.",
"is medical leave allowed":"Yes, with valid proof.",
"how to apply for leave":"Submit leave application online.",
"do holidays count in attendance":"No, holidays are excluded.",
"how often attendance is updated":"Attendance is updated weekly.",
"can parents see attendance":"Yes, through parent login.",
"who manages attendance":"Course teachers manage attendance.",

# Library
"do you have a library":"Yes, we have a central library.",
"how to get library card":"Apply at library office.",
"how many books can i borrow":"You can borrow 3 books at a time.",
"how long can i keep books":"For 14 days.",
"is fine charged for late return":"Yes, late fine is charged.",
"can i renew books":"Yes, if not reserved.",
"are ebooks available":"Yes, digital library is available.",
"what are library timings":"Library is open from 9am to 6pm.",
"can i reserve books":"Yes, online reservation is available.",
"is library open on sunday":"No, library is closed on Sunday.",

# Technical Support
"portal not working":"Please refresh or try again later.",
"login problem":"Try resetting your password.",
"website not loading":"Check your internet connection.",
"app not working":"Update or reinstall the app.",
"password not working":"Use forgot password option.",
"unable to register":"Try again after some time.",
"error in marks":"Contact examination office.",
"fees not updated":"Wait for 24 hours or contact support.",
"attendance not showing":"Refresh your portal.",
"result not visible":"Please check again later.",

# General
"what are college working hours":"College works from 9am to 5pm.",
"do you have online support":"Yes, 24/7 chatbot support.",
"how do i contact admin":"Visit administration office.",
"do you provide counseling":"Yes, student counseling is available.",
"do you have sports facilities":"Yes, sports facilities are provided.",
"do you organize events":"Yes, cultural and technical events.",
"is wifi available":"Yes, campus WiFi is available.",
"do you provide placement support":"Yes, placement cell is available.",
"how to give feedback":"Use feedback form.",
"do you have hostel":"Yes, hostel facility is available.",

# Exit
"bye":"Goodbye! Wish you success in your studies."
}

# ================= FUNCTIONS =================
def send_message():
    user = user_input.get().lower()
    if user == "":
        return

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(tk.END, "You: " + user + "\n", "user")
    
    if user in qa:
        chat_area.insert(tk.END, "Bot: " + qa[user] + "\n\n", "bot")
        if user == "bye":
            window.after(1500, window.destroy)
    else:
        chat_area.insert(tk.END, "Bot: Sorry, I don't understand that question.\n\n", "bot")

    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)
    user_input.delete(0, tk.END)

send_button.config(command=send_message)

# Enter key binding
window.bind("<Return>", lambda event: send_message())

# ================= TEXT COLORS =================
chat_area.tag_config("user", foreground="#072D47", font=("Segoe UI", 11, "bold"))
chat_area.tag_config("bot", foreground="#344351", font=("Segoe UI", 11))

# ================= START MESSAGE =================
chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "Bot: Welcome! Ask me about admissions, courses, exams, or fees.\n\n", "bot")
chat_area.config(state=tk.DISABLED)

window.mainloop()