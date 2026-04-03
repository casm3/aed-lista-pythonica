def add_guests(
    guests: list[str],
    new_guests: list[str]
) -> list[str]:
    for guest in new_guests:
        if guest not in guests:
            guests.append(guest)
    
    return guests