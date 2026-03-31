def add_guests(
    guests: list[str],
    new_guests: list[str]
) -> list[str]:
    for name in new_guests:
        guests.append(name)
    return guests
