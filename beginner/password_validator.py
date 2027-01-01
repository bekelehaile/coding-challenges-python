import re


def password_validator(password: str) -> bool:
    if len(password) < 8 or len(password) > 32:
        return False
    if not re.search(r"[A-Z][a-z]*\d", password):
        return False
    return True


if __name__ == "__main__":
    print(password_validator("Hell World!"))
