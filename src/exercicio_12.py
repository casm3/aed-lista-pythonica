def add_guests(
    guests: list[str],
    new_guests: list[str]
) -> list[str]:
    for i in new_guests:
        guests.append(i)
    return guests
