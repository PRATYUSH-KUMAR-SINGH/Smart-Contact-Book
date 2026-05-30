from contact import Contact
from storage import save_contacts, load_contacts
from trie import Trie
from csv_handler import export_csv

class ContactBook:
    def __init__(self):
        self.contacts = load_contacts()

        self.trie = Trie()

        for name in self.contacts:
            self.trie.insert(name)

    def add_contact(self,name,phone,email):

        if name in self.contacts:
            print("Contact Already Exists")
            return
        contact = Contact(name, phone, email)

        self.contacts[name] = contact.to_dict()

        self.trie.insert(name)

        save_contacts(self.contacts)

        print("Contact Added")

        
    def display_contacts(self):
        if not self.contacts:
            print ("No Contacts")
            return
        for name,details in self.contacts.items():

             print("\nName",name)
             print("Phone: ",details["phone"])
             print("Email: ",details["email"])

    def search_contact(self, name):
        if name in self.contacts:
            details  = self.contacts[name]

            print("\n Contact Found")
            print("Name: ",name)
            print("Phone: ",details["phone"])
            print("Email:  ",details["email"])
        else:
            print("Contact Not Found")

    def delete_contact(self,name):
        if name in self.contacts:
            
            del self.contacts[name]

            save_contacts(self.contacts)

            print("Contact Deleted")

        else:
            print("Contact Not Found")

    def update_contact(self,name):
        if name in self.contacts:

            phone = input("Enter new phone: ")
            email = input("Enter new email: ")

            self.contacts[name]["phone"] = phone
            self.contacts[name]["email"]  = email

            save_contacts(self.contacts)
            print("Upated Successfully")

        else:

            print("Contact Not Found")

    def sort_contacts(self, reverse=False):

        if not self.contacts:
            print("No Contacts")
            return

        sorted_contacts = sorted(
            self.contacts.items(),
            key=lambda item: item[0],
            reverse=reverse
        )

        for name, details in sorted_contacts:

            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])

    def suggest_contacts(self,prefix):
        suggestions = self.trie.search_prefix(prefix)

        if suggestions:
            print("\nSuggestions: ")
            for name in suggestions:
                print(name)

        else:
            print("No Matches")

    def export_contact(self):
        export_csv(self.contacts)
