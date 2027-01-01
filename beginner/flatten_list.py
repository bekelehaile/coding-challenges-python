def flatten(my_list: list) -> list:
    flat = []
    for item in my_list:
        if isinstance(item, list):
            flat.extend(flatten(item))
        else:
            flat.append(item)
    return flat


if __name__ == "__main__":
    lst = [1, 2, [3, 4, [5, 6]]]
    print(flatten(lst))
