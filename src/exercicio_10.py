def greet_names(names: list[str]) -> list[str]:
    for i in range(len(names)):
        names[i] = f"Hello, {names[i]}!"
    return names
