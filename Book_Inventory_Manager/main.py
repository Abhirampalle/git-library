from inventory_utils import add_book, search_book, delete_book, generate_report
from bulk_utils import bulk_upload, bulk_download

def menu():
    while True:
        print("\n--- Book Inventory Manager ---")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Delete Book")
        print("4. Generate Report")
        print("5. Bulk Upload")
        print("6. Bulk Download")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            book = []
            book.append(input("Enter Title: "))
            book.append(input("Enter Author: "))
            book.append(input("Enter ISBN: "))
            book.append(input("Enter Price: "))
            book.append(input("Enter Status (Available/Unavailable): "))
            add_book(book)
            print("Book added successfully.")

        elif choice == '2':
            keyword = input("Enter title/author/ISBN to search: ")
            results = search_book(keyword)
            if results:
                print("\nSearch Results:")
                for r in results:
                    print(r)
            else:
                print("No matching records found.")

        elif choice == '3':
            isbn = input("Enter ISBN to delete: ")
            delete_book(isbn)
            print("Book deleted if ISBN matched.")

        elif choice == '4':
            report = generate_report()
            print("\n--- Inventory Report ---")
            for line in report:
                print(line.strip())

        elif choice == '5':
            file = input("Enter CSV file name to upload: ")
            bulk_upload(file)
            print("Bulk upload completed.")

        elif choice == '6':
            export_file = input("Enter filename to export data (e.g., report.csv): ")
            bulk_download(export_file=export_file)
            print(f"Data exported to {export_file}")

        elif choice == '7':
            print("Exiting...Thank you for using the Book Inventory Manager.")
            break

        else:
            print("Invalid choice! Try again.")
menu()
