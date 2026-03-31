def greet_names(names: list[str]) -> list[str]:
    new_list = []
    for name in names:
        greeting = 'Hello, ' + name + '!'
        new_list.append(greeting)
    return new_list
