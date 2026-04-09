from models import get_balance, update_balance, get_fare, get_station_distance


def book_ticket(source, destination):
    src_distance = get_station_distance(source)
    dest_distance= get_station_distance(destination)

    if src_distance is None or dest_distance is None:
        return "invalid station"
    if source == destination:
        return "source and destination cannot be same"

    distance = abs(dest_distance -  src_distance)
    fare = get_fare(distance)

    if fare is None:
        return "Fare not found"

    balance= get_balance()
    
    if balance == 0:
        return "No balance left"

    if balance < fare:
        return f"Insufficient balance! Fare:  ₹{fare}, Balance: ₹{balance}"

    update_balance(balance - fare)

    return(
        f"Ticket Booked\n"
        f"From : {source} - {distance}\n"
        f"Distance : {distance} km\n"
        f"Fare : ₹{fare}\n"
        f"Remaining Balance: ₹{balance - fare}"
    )



