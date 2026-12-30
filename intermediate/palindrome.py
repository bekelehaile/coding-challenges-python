import re


def is_palindrome(txt: str) -> bool:
    obj = re.sub(r"[^a-zA-Z0-9]", '', txt).lower()
    return obj == obj[::-1]


if __name__ == "__main__":
    print(is_palindrome("hello world"))
