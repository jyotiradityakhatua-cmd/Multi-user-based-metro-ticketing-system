from database import create_tables
from models import (
    create_user, get_user, get_balance,
    recharge_balance, insert_station, insert_fare,
    list_stations
)
from ticket import book_ticket
from models import get_ticket_history


def main():
   
    create_tables()
    insert_station()
    insert_fare()

    print("Welcome to Metro Ticketing System")


    while True:
        try:
            user_id = int(input("Enter User ID (0 to register): "))

            if user_id == 0:
                name = input("Enter your name: ")
                user_id = create_user(name)
                print(f"\n User registered successfully!")
                print(f"Your User ID is: {user_id}")
                break

            else:
                user = get_user(user_id)
                if user:
                    print(f"\n Welcome back, {user[1]}!")
                    break
                else:
                    print(" User not found. Try again.")

        except ValueError:
            print(" Please enter a valid number.")

    
    while True:
        print("\nMetro ticketing system")
        print("1. Book Ticket")
        print("2. Check Balance")
        print("3. Recharge Balance")
        print("4. View Ticket History")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            stations = list_stations()
            print("\nAvailable Stations:")
            for s in stations:
                print(f"- {s}")

            source = input("Enter source station: ")
            destination = input("Enter destination station: ")

            result = book_ticket(user_id, source, destination)
            print(result)

        elif choice == "2":
            balance = get_balance(user_id)
            print(f" Current Balance: ₹{balance}")

        elif choice == "3":
            try:
                amount = int(input("Enter recharge amount: "))
                message = recharge_balance(user_id, amount)
                print(message)
            except ValueError:
                print(" Invalid amount")

        elif choice == "4":
            tickets = get_ticket_history(user_id)

            if not tickets:
                print("No ticket history found.")
            else:
                print("\n Ticket History:")
                for t in tickets:
                    print(f"{t[0]} → {t[1]} | ₹{t[2]} | {t[3]}")

        elif choice == "5":
            print(" Thank you for using Metro Ticketing System!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()