import tkinter as tk
from tkinter import filedialog, messagebox
import re
import os

# Email regex pattern
EMAIL_PATTERN = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'

def extract_emails(input_path, output_path):
    if not os.path.exists(input_path):
        messagebox.showerror("Error", f"Input file '{input_path}' not found.")
        return

    with open(input_path, 'r', encoding='utf-8') as file:
        content = file.read()

    emails = re.findall(EMAIL_PATTERN, content)
    unique_emails = sorted(set(emails))

    if unique_emails:
        with open(output_path, 'w', encoding='utf-8') as out_file:
            for email in unique_emails:
                out_file.write(email + '\n')
        messagebox.showinfo("Success", f"Extracted {len(unique_emails)} emails to '{output_path}'")
    else:
        messagebox.showwarning("No Emails Found", "No email addresses were found in the file.")

def browse_file():
    file_path = filedialog.askopenfilename(
        title="Select Input Text File",
        filetypes=[("Text Files", "*.txt")]
    )
    input_entry.delete(0, tk.END)
    input_entry.insert(0, file_path)

def run_extraction():
    input_path = input_entry.get()
    output_name = output_entry.get().strip()

    if not input_path or not output_name:
        messagebox.showerror("Missing Info", "Please provide both input file and output file name.")
        return

    if not output_name.endswith('.txt'):
        output_name += '.txt'

    extract_emails(input_path, output_name)

# GUI Setup
root = tk.Tk()
root.title("Email Extractor")
root.geometry("1000x500")
root.resizable(False, False)

# Input file selection
tk.Label(root, text="Select Input File (.txt):").pack(pady=5)
input_frame = tk.Frame(root)
input_frame.pack()
input_entry = tk.Entry(input_frame, width=40)
input_entry.pack(side=tk.LEFT, padx=5)
browse_button = tk.Button(input_frame, text="Browse", command=browse_file,bg="#D79395", fg="white")
browse_button.pack(side=tk.LEFT)

# Output file name
tk.Label(root, text="Enter Output File Name:").pack(pady=5)
output_entry = tk.Entry(root, width=40)
output_entry.pack(pady=5)

# Run button
run_button = tk.Button(root, text="Extract Emails", command=run_extraction, bg="#F3C05A", fg="black")
run_button.pack(pady=10)

# Start GUI loop
root.mainloop()