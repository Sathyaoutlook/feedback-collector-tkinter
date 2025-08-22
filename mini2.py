import tkinter as tk
from tkinter import messagebox


class FeedbackApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Feedback Collector")
        self.geometry("500x400")
        self.resizable(False, False)

        # Frame for form fields
        self.form_frame = tk.Frame(self, padx=20, pady=20)
        self.form_frame.pack(expand=True)

        # ---------- Form ----------
        # Name
        tk.Label(self.form_frame, text="Name:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = tk.Entry(self.form_frame, width=40, font=("Arial", 11))
        self.name_entry.grid(row=0, column=1, pady=5)

        # Email
        tk.Label(self.form_frame, text="Email:", font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=5)
        self.email_entry = tk.Entry(self.form_frame, width=40, font=("Arial", 11))
        self.email_entry.grid(row=1, column=1, pady=5)

        # Feedback (Text widget + Scrollbar)
        tk.Label(self.form_frame, text="Feedback:", font=("Arial", 11)).grid(row=2, column=0, sticky="nw", pady=5)
        self.feedback_text = tk.Text(self.form_frame, width=40, height=8, font=("Arial", 11), wrap="word")
        self.feedback_text.grid(row=2, column=1, pady=5, sticky="w")

        scrollbar = tk.Scrollbar(self.form_frame, command=self.feedback_text.yview)
        scrollbar.grid(row=2, column=2, sticky="ns")
        self.feedback_text.config(yscrollcommand=scrollbar.set)

        # Buttons
        btn_frame = tk.Frame(self.form_frame)
        btn_frame.grid(row=3, column=1, pady=15)

        submit_btn = tk.Button(btn_frame, text="Submit", width=12, command=self.submit_feedback)
        reset_btn = tk.Button(btn_frame, text="Reset", width=12, command=self.reset_form)
        submit_btn.grid(row=0, column=0, padx=5)
        reset_btn.grid(row=0, column=1, padx=5)

        # Thank-you message label
        self.message_lbl = tk.Label(self.form_frame, text="", fg="green", font=("Arial", 11, "italic"))
        self.message_lbl.grid(row=4, column=0, columnspan=3, pady=10)

    # ---------- Actions ----------
    def submit_feedback(self):
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        feedback = self.feedback_text.get("1.0", tk.END).strip()

        if not name or not email or not feedback:
            messagebox.showwarning("Input Error", "Please fill out all fields before submitting.")
            return

        # Here you could save feedback to file/db, but for now just show message
        self.message_lbl.config(text=f"Thank you, {name}! Your feedback has been received.")
        self.reset_form(clear_msg=False)

    def reset_form(self, clear_msg=True):
        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.feedback_text.delete("1.0", tk.END)
        if clear_msg:
            self.message_lbl.config(text="")


# ---------- Run ----------
if __name__ == "__main__":
    app = FeedbackApp()
    app.mainloop()
