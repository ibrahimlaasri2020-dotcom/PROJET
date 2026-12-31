from data import bookings
from management import find_booking


def show_booking(b):
    print(f"{b['booking_id']} | {b['customer_name']} | {b['movie_title']} | "
          f"Salle {b['screen']} | {b['tickets']} billet(s) | {b['ticket_price']} DH")


def search_booking(booking_id):
    b = find_booking(booking_id)
    if b is None:
        print("Réservation introuvable.")
    else:
        show_booking(b)


def display_largest_booking():
    if not bookings:
        print("Aucune réservation.")
    else:
        show_booking(max(bookings, key=lambda b: b["tickets"]))


def display_bookings():
    if not bookings:
        print("Aucune réservation.")
    else:
        for b in bookings:
            show_booking(b)


def display_top_movie():
    if not bookings:
        print("Aucune réservation.")
        return
    totals = {}
    for b in bookings:
        title = b["movie_title"]
        totals[title] = totals.get(title, 0) + b["tickets"]
    best = max(totals, key=totals.get)
    print(f"Film le plus demandé : {best} ({totals[best]} billets)")
