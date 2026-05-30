# Smart Contact Book

A Python-based Contact Management System with GUI, JSON storage, Trie-based autocomplete, and CSV export support.

---

## Features

* Add Contacts
* Display Contacts
* Search Contacts
* Delete Contacts
* Update Contacts
* JSON Data Persistence
* Trie-based Contact Suggestions / Autocomplete
* CSV Export Support
* Modern GUI using Tkinter
* Sorting Support
* Dark Theme Interface

---

## Technologies Used

* Python
* Tkinter
* JSON
* CSV Module
* Trie Data Structure
* Object Oriented Programming (OOP)

---

## Project Structure

```text
Smart_contact_book/

├── gui.py
├── main.py
├── contact.py
├── contact_book.py
├── storage.py
├── trie.py
├── csv_handler.py
├── contacts.json
└── README.md
```

---

## Data Structures Used

### Dictionary

Used for storing contacts efficiently.

Example:

```python
contacts = {
    "Rahul": {
        "phone": "12345",
        "email": "abc@gmail.com"
    }
}
```

### Trie

Used for autocomplete suggestions.

Example:

```text
Prefix: Pra

Suggestions:

Pratyush
Prakash
Pranav
```

---

## Installation

Clone repository:

```bash
git clone <repository-link>
```

Move into project directory:

```bash
cd Smart_contact_book
```

Run GUI:

```bash
python gui.py
```

Run Terminal Version:

```bash
python main.py
```

---

## CSV Export

Export contacts into:

```text
contacts.csv
```

Useful for:

* Backup
* Excel usage
* Data portability

---

## Future Improvements

* Import CSV
* Undo Delete using Stack
* Better Validation
* Live Suggestions Dropdown
* Contact Categories
* Profile Pictures

---

## Screenshots

Add GUI screenshots here later.

---

## Author

Pratyush Kumar Singh
CS Student 

