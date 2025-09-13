import myFinals
import utils
import time
import pickle_db



def show_menu():
    print("\n--- Library Menu ---")
    print("1. List library books")
    print("2. Borrow a book")
    print("3. Return a book")
    print("4. View user borrowed books")
    print("5. Search for a book")
    print("6. View database")
    print("7. Add a book to library")
    print("8. Remove a book from library")
    print("9. Add a user to database")
    print("10. Exit and save data")

    print()


def main():
    library = pickle_db.setup_library()
    librarian = myFinals.log_in()

    if librarian is None:
        return

    users = pickle_db.load_users()

    while True:
        time.sleep(0.5)
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
           library.list_books()


        elif choice == "2":
            user_obj = myFinals.verify_user(users)

            if user_obj:
                print('1. Search by title')
                print('2. Search by ISBN')
                user_input = input("Enter your choice (1/2): ").strip()

                if user_input == "1":
                    title = input("Enter the title of the book to borrow: ")
                    utils.borrow_book_by_title(library, user_obj, title)

                elif user_input == "2":
                    isbn = input("Enter the ISBN of the book to borrow: ")
                    myFinals.borrow_book_by_isbn(library, user_obj, isbn)

                else:
                    print("Invalid input. Try again.")
                pickle_db.save_users(users)

        elif choice == "3":
            user_obj = myFinals.verify_user(users)
            if user_obj:
                input_value = input("Enter the title or ISBN of the book to return: ").strip()
                myFinals.return_book_by_either(library, user_obj, input_value)
                pickle_db.save_users(users)
                pickle_db.save_library(library)
            else:
                print("User verification failed.")

        elif choice == "4":
            user_obj = myFinals.verify_user(users)
            if user_obj:
                utils.list_user_borrowed_books(user_obj)
            else:
                print("User verification failed.")

        #Search book by isbn or title
        elif choice == "5":
            keyword = input("Enter title or ISBN of the book: ")
            myFinals.search_book_by_either(library,keyword)

        elif choice == "6":
            myFinals.view_database(users)

        elif choice == "7":
            myFinals.librarian_add_book(library)

        elif choice == "8":
            myFinals.librarian_remove_book(library)

        elif choice == "9":
            print("\n-- Add User --")
            user_name = input("Enter user name: ").strip()
            user_id = input("Enter user ID (4-Digits): ").strip()

            if not user_id.isdigit() or len(user_id) != 4:
                print("Invalid user ID. Must be exactly 4 digits.")
                continue

            user_role = input("Enter user role (Student/Teacher): ").strip().lower()

            if user_role == "student":
                user_grade = input("Enter user grade: ").strip()
                pickle_db.add_user(user_name, user_id, "student", user_grade)

            elif user_role == "teacher":
                user_subject = input("Enter user subject: ").strip()
                pickle_db.add_user(user_name, user_id, "teacher", user_subject)

            else:
                print("Invalid role. Must be 'Student' or 'Teacher'.")
                continue

            print("User added successfully.")
            users = pickle_db.load_users()
            continue

        elif choice == "10":
            pickle_db.save_users(users)
            pickle_db.save_library(library)
            print("Goodbye! data has been saved.")
            break

        else:
            print("Invalid choice. Try again.")



if __name__ == "__main__":
    main()