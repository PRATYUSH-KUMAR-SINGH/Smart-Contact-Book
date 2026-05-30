import tkinter as tk
from tkinter import messagebox, END

from contact_book import ContactBook

book = ContactBook()

# ---------------- WINDOW ---------------- #

root = tk.Tk()

root.title("Smart Contact Book")

root.state("zoomed")

root.configure(bg="#1E1E1E")

root.minsize(1100, 700)

FONT = ("Segoe UI", 11)
TITLE_FONT = ("Segoe UI", 24, "bold")

# ---------------- FUNCTIONS ---------------- #

def clear_fields():

    name_entry.delete(0, END)
    phone_entry.delete(0, END)
    email_entry.delete(0, END)


def add_contact():

    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not phone or not email:

        messagebox.showwarning(
            "Warning",
            "Fill all fields"
        )

        return

    book.add_contact(
        name,
        phone,
        email
    )

    messagebox.showinfo(
        "Success",
        "Contact Added"
    )

    clear_fields()

    show_contacts()


def show_contacts():

    output.delete(
        "1.0",
        END
    )

    if not book.contacts:

        output.insert(
            END,
            "No Contacts Found"
        )

        return

    for name, details in book.contacts.items():

        output.insert(

            END,

            f"Name : {name}\n"
            f"Phone : {details['phone']}\n"
            f"Email : {details['email']}\n"
            "-----------------------------\n"
        )


def search_contact():

    name = search_entry.get().strip()

    output.delete(
        "1.0",
        END
    )

    if name in book.contacts:

        d = book.contacts[name]

        output.insert(

            END,

            f"Name : {name}\n"
            f"Phone : {d['phone']}\n"
            f"Email : {d['email']}"
        )

    else:

        output.insert(
            END,
            "Contact Not Found"
        )


def suggestions():

    prefix = search_entry.get().strip()

    result = book.trie.search_prefix(
        prefix
    )

    output.delete(
        "1.0",
        END
    )

    if result:

        output.insert(
            END,
            "Suggestions\n\n"
        )

        for item in result:

            output.insert(
                END,
                item + "\n"
            )

    else:

        output.insert(
            END,
            "No Suggestions"
        )


def export_contacts():

    book.export_contacts()

    messagebox.showinfo(
        "Export",
        "CSV Exported Successfully"
    )


def delete_contact():

    name = search_entry.get().strip()

    if name in book.contacts:

        del book.contacts[name]

        from storage import save_contacts

        save_contacts(
            book.contacts
        )

        messagebox.showinfo(
            "Deleted",
            "Contact Deleted"
        )

        show_contacts()

    else:

        messagebox.showerror(
            "Error",
            "Contact Not Found"
        )


# ---------------- BUTTON EFFECTS ---------------- #

def on_enter(event):

    event.widget.config(
        bg="#4A90E2"
    )


def on_leave(event):

    event.widget.config(
        bg="#2D2D2D"
    )


# ---------------- TITLE ---------------- #

title = tk.Label(

    root,

    text="SMART CONTACT BOOK",

    font=TITLE_FONT,

    fg="white",

    bg="#1E1E1E"
)

title.pack(
    pady=20
)

# ---------------- MAIN FRAME ---------------- #

main_frame = tk.Frame(

    root,

    bg="#1E1E1E"
)

main_frame.pack(

    fill="both",

    expand=True,

    padx=40,

    pady=10
)

# ---------------- ENTRY CREATOR ---------------- #

def create_entry(
    row,
    label_text
):

    label = tk.Label(

        main_frame,

        text=label_text,

        font=FONT,

        fg="white",

        bg="#1E1E1E"
    )

    label.grid(

        row=row,

        column=0,

        sticky="w",

        padx=20,

        pady=12
    )

    entry = tk.Entry(

        main_frame,

        font=FONT,

        width=45,

        bg="#2D2D2D",

        fg="white",

        relief="flat",

        insertbackground="white"
    )

    entry.grid(

        row=row,

        column=1,

        sticky="ew",

        padx=20,

        pady=12,

        ipadx=10,

        ipady=8
    )

    return entry


name_entry = create_entry(
    0,
    "Name:"
)

phone_entry = create_entry(
    1,
    "Phone:"
)

email_entry = create_entry(
    2,
    "Email:"
)

search_entry = create_entry(
    3,
    "Search / Prefix:"
)

# ---------------- BUTTON FRAME ---------------- #

button_frame = tk.Frame(

    main_frame,

    bg="#1E1E1E"
)

button_frame.grid(

    row=4,

    column=0,

    columnspan=2,

    pady=25
)


def create_button(
    text,
    command
):

    btn = tk.Button(

        button_frame,

        text=text,

        command=command,

        font=FONT,

        bg="#2D2D2D",

        fg="white",

        relief="flat",

        activebackground="#4A90E2",

        cursor="hand2",

        width=16,

        pady=8
    )

    btn.pack(

        side="left",

        padx=6
    )

    btn.bind(
        "<Enter>",
        on_enter
    )

    btn.bind(
        "<Leave>",
        on_leave
    )

    return btn


create_button(
    "Add",
    add_contact
)

create_button(
    "Display",
    show_contacts
)

create_button(
    "Search",
    search_contact
)

create_button(
    "Delete",
    delete_contact
)

create_button(
    "Suggestions",
    suggestions
)

create_button(
    "Export CSV",
    export_contacts
)

# ---------------- OUTPUT AREA ---------------- #

output = tk.Text(

    main_frame,

    bg="#2D2D2D",

    fg="white",

    relief="flat",

    font=("Consolas", 11),

    insertbackground="white"
)

output.grid(

    row=5,

    column=0,

    columnspan=2,

    sticky="nsew",

    padx=20,

    pady=20
)

main_frame.grid_columnconfigure(
    1,
    weight=1
)

main_frame.grid_rowconfigure(
    5,
    weight=1
)

root.mainloop()
