def greet_names(names: list[str]) -> list[str]:
    for name in names:
        names[names.index(name)] = f"Hello, {name}!"
    
    return names

print(greet_names(["Alice", "Bob", "Charlie"]))