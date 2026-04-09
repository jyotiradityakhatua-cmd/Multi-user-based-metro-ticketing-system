from database import create_tables
from models import create_user, insert_station, insert_fare, get_balance, list_stations
from ticket import book_ticket

def main():
    create_tables()
    create_user()
    insert_station()
    insert_fare()

    while True:
        print("\n Metro Ticketing System")
        print("1. Check Balanace")
        print("2. Show Stations")
        print("3. Book Ticket")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print(f"Balance: ₹{get_balance()}")

        elif choice == "2":
            stations = list_stations()
            print("Available Stations:")
            for s in stations:
                print(f"- {s}")
        
        elif choice == "3":
            source = input("Enter source station:")
            destination = input("Enter destination station:")
            print(book_ticket(source, destination))
        
        elif choice == "4":
            print("Exit")
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()

