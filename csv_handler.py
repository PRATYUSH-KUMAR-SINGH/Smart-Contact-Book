import csv

def export_csv(contacts):

    with open(
        "contacts.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Name", "Phone", "Email"]
        )

        for name, details in contacts.items():

            writer.writerow([
                name,
                details["phone"],
                details["email"]
            ])

    print("Contacts Exported Successfully")
