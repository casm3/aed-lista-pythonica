def add_guests(
    guests: list[str],
    new_guests: list[str]
) -> list[str]:
    for new_guest in new_guests:
        guests.append(new_guest)
    return guests