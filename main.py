"""
Write a function called mask_account_number()
that accepts a bank account number as a string and masks all digits except the last four digits using *.
Example: mask_account_number("123456789012")
Expected output: ********9012
"""

# def mask_account_number(account_number):
#     if not account_number.isdigit():
#         raise ValueError("Invalid account number")
#
#     if len(account_number) < 4:
#         raise ValueError("Account number must contain at least 4 digits")
#
#     last_four_digits = account_number[-4:]
#     masked_digits = "*" * (len(account_number) - 4)
#
#     return masked_digits + last_four_digits
# print(mask_account_number("123456789012"))

"""
mask_email(email)
Keep the first character of the local part and the domain, and mask the rest of the local part.
mask_email("johnsmith@gmail.com") → j********@gmail.com
"""
# def mask_email(email):
#     local, domain = email.split("@")
#     return email[0] + "*" * (len(local) - 1) + "@" + domain
# print(mask_email("johnsmith@gmail.com"))


"""
mask_phone(phone)
Mask all digits except the last four.
mask_phone("0911223344") → ******3344
"""
# def mask_phone(phone):
#     if len(phone) < 4:
#         return phone
#     return "*" * (len(phone) - 4) + phone[-4:]
#
#
# print(mask_phone("0911223344"))

"""
mask_card_number(card)
Mask all digits except the last four, but keep the dashes in place.
mask_card_number("1234-5678-9012-3456") → ****-****-****-3456
"""

# def mask_card_number(card: str) -> str:
#     return "".join(
#         "*" if c.isdigit() and i < len(card) - 4 else c for i, c in enumerate(card)
#     )
#
#
# print(mask_card_number("1234-5678-9012-3456"))

"""
is_valid_account_number(s)
Return True only if the string contains only digits and is 10 to 12 characters long.
is_valid_account_number("123456789012") → True
is_valid_account_number("12345abc90") → False
"""

# def is_valid_account_number(s: str) -> bool:
#     return s.isascii() and s.isdigit() and 10 <= int(s) <= 12
#
#
# print(is_valid_account_number("123456789012"))


"""
format_currency(amount)
Format a number with a dollar sign, thousands separators, and two decimals.
format_currency(1234567.891) → $1,234,567.89
"""
# def format_currency(amount: float) -> str:
#     return f"{amount:,.2f}"
#
#
# print(format_currency(1234567.891))

"""
luhn_check(number)
Validate a card number using the Luhn algorithm.
luhn_check("4539578763621486") → True
"""


# def luhn_check(number: str):
#     digits = [int(n) for n in number]
#     totals = 0
#     for i, digit in enumerate(reversed(digits)):
#         if i % 2 == 1:
#             digit *= 2
#
#             if digit > 9:
#                 digit -= 9
#
#         totals += digit
#
#     return totals % 10 == 0
#
#
# print(luhn_check("4539578763621486"))

"""
mask_name(name)
Keep the first letter of each word and mask the rest.
mask_name("Alice Johnson") → A**** J******
"""

# def mask_name(name: str) -> str:
#     return " ".join(w[0] + "*" * (len(w) - 1) for w in name.split())
#
#
# print(mask_name("Alice Johnson"))

"""
mask_middle(text, start, end)
Keep start characters at the beginning and end at the end, and mask everything between. Return the text unchanged if it’s too short to mask.
mask_middle("1234567890", 2, 3) → 12*****890
"""
#
# def mask_middle(text, start, end) -> str:
#     return text[:start] + "*" * (len(text) - start - end) + text[len(text) - end :]
#
#
# print(mask_middle("1234567890", 2, 3))

"""
most_common_word(text)
Write a function that returns the most frequent word in a sentence.
Rules:
Ignore case, so "The" and "the" count as the same word.
Ignore punctuation (. , ! ?).
If there is a tie, return the word that appears first in the text.
"""

# from collections import Counter
# import re
# def most_common_word(text: str) -> str:
#     words = re.findall(r"\w+", text.lower())
#     counts = Counter(words)
#     best = max(counts.values())
#
#     for word in counts:
#         if counts[word] == best:
#             return word
#     return max(counts, key=counts.get)
#
#
# print(most_common_word("the dog see the cat and  the dog run"))

"""
flatten(items)
Flatten a list that may contain nested lists at any depth.
flatten([1, [2, [3, 4]], 5]) → [1, 2, 3, 4, 5]
"""


# def flatten(items: list) -> list:
#     result = []
#
#     for item in items:
#         if isinstance(item, list):
#             result.extend(flatten(item))
#         else:
#             result.append(item)
#     return result
#
#
# print(flatten([1, 2, [3, [4, [5, 6]]]]))

"""
is_palindrome(s)
Return True if the string reads the same forwards and backwards, ignoring case, spaces, and punctuation.
is_palindrome("A man, a plan, a canal: Panama") → True
is_palindrome("hello") → False
"""

#
# def is_palindrome(s):
#     words = [w.lower() for w in s if w.isalnum()]
#     print(words)
#     return words == words[::-1]
#
#
# print(is_palindrome("A man, a plan, a canal: Panama"))
# print(is_palindrome("hello world"))


"""
group_anagrams(words)
Group words that are anagrams of each other.
group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]) → [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
"""
# from collections import defaultdict
#
#
# def group_anagrams(words: list) -> list:
#     group_words = defaultdict(list)
#     for w in words:
#         group_words["".join(sorted(w.lower()))].append(w)
#     return list(group_words.values())
#
#
# print(group_anagrams(["eat", "tea", "tan", "ate", "nat"]))

"""
two_sum(nums, target)
Return the indices of the two numbers that add up to target. Return [] if there is no pair.
two_sum([2, 7, 11, 15], 9) → [0, 1]
"""

# def two_sum(nums: list, target: int) -> list:
#     seen = {}
#     for i, num in enumerate(nums):
#         if target - num in seen:
#             return [seen[target - num], i]
#         else:
#             seen[num] = i
#     return []
#
#
# print(two_sum([2, 7, 11, 15], 9))

"""
merge_intervals(intervals)
Merge all overlapping intervals.
merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) → [[1, 6], [8, 10], [15, 18]]
"""


# def merge_intervals(intervals):
#     merged = []
#     for start, end in intervals:
#         if merged and merged[-1][1] <= start:
#             merged[-1][1] = max(merged[-1][1], end)
#         else:
#             merged.append([start, end])
#     return merged


"""
valid_brackets(s)
Return True if every (), [], {} is opened and closed in the correct order.
valid_brackets("{[()]}") → True
valid_brackets("([)]") → False
"""
# def valid_brackets(s: str) -> bool:
#     pairs = {")": "(", "]": "[", "}": "{"}
#     stack = []
#     for c in s:
#         if c in pairs.values():
#             stack.append(c)
#         elif c in pairs:
#             if not stack or stack.pop() != pairs[c]:
#                 return False
#     return not stack
#
#
# print(valid_brackets("{[()]}"))
# print(valid_brackets("([)]"))

"""
compress(s)
Compress a string using run-length encoding.
compress("aaabbc") → "a3b2c1"
"""

# from itertools import groupby
#
#
# def compress(s):
#     return "".join(f"{ch}{len(list(group))}" for ch, group in groupby(s))
#
#
# print(compress("aaabbc"))

"""
second_largest(nums)
Return the second largest distinct number in a list. Return None if there isn't one.
second_largest([4, 9, 1, 9, 7]) → 7
second_largest([5, 5]) → None
"""


# def second_largest(nums):
#
#     unique = sorted(set(nums), reverse=True)
#     return unique[1] if len(unique) > 1 else None
#
#
# print(second_largest([4, 9, 1, 9, 7]))
# print(second_largest([5, 5]))

"""
rotate_list(items, k)
Rotate a list to the right by k steps. k can be larger than the list length.
rotate_list([1, 2, 3, 4, 5], 2) → [4, 5, 1, 2, 3]
"""
# def rotate_list(items: list, k: int) -> list:
#     if not items:
#         return items
#     k %= len(items)
#     k %= len(items)
#     return items[-k:] + items[:-k] if k else items[:]
#
#
# print(rotate_list([1, 2, 3, 4, 5], 2))

"""
Valid Palindrome: Ignore case and non-alphanumerics.
"""


# def valid_palindrome(s):
#     s = [c.lower() for c in s if c.isalnum()]
#     return s == s[::-1]

# """
# FizzBuzz: Print 1 to n, using "Fizz" for multiples of 3, "Buzz" for 5, and "FizzBuzz" for both.
# """
#
#
# def fizzbuzz(n):
#     for i in range(1, n + 1):
#         print("Fuzz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0) or "Fuzz" * i)
#
#
# print(fizzbuzz(10))
