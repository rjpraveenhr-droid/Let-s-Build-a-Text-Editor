
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

window = Tk()
window.title("My Letter Writing App")
window.geometry("800x500")

window.rowconfigure(0, minsize=500, weight=1)
window.columnconfigure(1, minsize=500, weight=1)

def open_letter():
    """Open an existing letter"""

    filepath = askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )

    if not filepath:
        return

    txt_edit.delete(1.0, END)

    with open(filepath, "r") as input_file:
        text = input_file.read()
        txt_edit.insert(END, text)

    window.title(f"My Letter Writing App - {filepath}")


def save_letter():
    """Save the letter with a new name"""

    filepath = asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )

    if not filepath:
        return

    with open(filepath, "w") as output_file:
        text = txt_edit.get(1.0, END)
        output_file.write(text)

    window.title(f"My Letter Writing App - {filepath}")


txt_edit = Text(window, font=("Arial", 12), wrap="word")

fr_buttons = Frame(window, relief=RAISED, bd=5)

btn_open = Button(
    fr_buttons,
    text="Open Letter",
    command=open_letter
)

btn_save = Button(
    fr_buttons,
    text="Save Letter As",
    command=save_letter
)

btn_open.grid(row=0, column=0, sticky="ew", pady=5)
btn_save.grid(row=1, column=0, sticky="ew", pady=5)

fr_buttons.grid(row=0, column=0, sticky="ns")
txt_edit.grid(row=0, column=1, sticky="nsew")

window.mainloop()
