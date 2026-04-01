def greet_names(names: list[str]) -> list[str]:
    new_list = []
    for name in names:
        new_list.append('Hello, ' + name + '!')
    return new_list