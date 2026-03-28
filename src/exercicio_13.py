def shrink_guest_list(guests: list[str]) -> list[str]:
    while len(guests) > 2:
        guests.pop()
    return guests

texto = shrink_guest_list(["Alice", "Bob", "Charlie", "David", "Eve"])
print(texto)