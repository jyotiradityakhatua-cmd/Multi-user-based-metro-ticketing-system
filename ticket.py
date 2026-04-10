from models import (
    get_balance,
    update_balance,
    get_fare,
    get_station_distance,
    add_ticket
)


def book_ticket(user_id, source, destination):
    src_distance = get_station_distance(source)
    dest_distance = get_station_distance(destination)

    if src_distance is None or dest_distance is None:
        return " Invalid station name"

    if source == destination:
        return " Source and destination cannot be the same"


    distance = abs(dest_distance - src_distance)


    fare = get_fare(distance)
    if fare is None:
        return " Fare not found"


    balance = get_balance(user_id)
    if balance is None:
        return " User not found"

    if balance < fare:
        return f" Insufficient balance! Fare: ₹{fare}, Balance: ₹{balance}"

   
    new_balance = balance - fare
    update_balance(user_id, new_balance)


    add_ticket(user_id, source, destination, distance, fare)


    return (
        "\n Ticket Booked Successfully!\n"
        f" From: {source}\n"
        f" To: {destination}\n"
        f" Distance: {distance} km\n"
        f" Fare: ₹{fare}\n"
        f" Remaining Balance: ₹{new_balance}"
    )


