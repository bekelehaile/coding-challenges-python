def count_vowels(text: str) -> int:
    vowels = ["a", "e", "i", "o", "u"]
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


if __name__ == "__main__":
    print(count_vowels("Hello World"))
