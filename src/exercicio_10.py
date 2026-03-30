def greet_names(names: list[str]) -> list[str]:
    names_list = []
    for name in names:
        names_list.append(f"Hello, {name}!")
    
    return names_list
