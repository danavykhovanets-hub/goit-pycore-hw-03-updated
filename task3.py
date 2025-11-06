import re

def normalize_phone(phone_number: str) -> str | None:
    if not isinstance(phone_number, str):
        return None

    # прибираємо всі нецифрові символи
    digits = re.sub(r"\D", "", phone_number)

    # якщо нічого не лишилось → помилка
    if not digits:
        return None

    # загальна перевірка довжини: реальні номери зазвичай 10–15 цифр
    if len(digits) < 10 or len(digits) > 15:
        return None

    # 1) формат через '00' → міжнародний код
    if digits.startswith("00") and len(digits) > 4:
        return "+" + digits[2:]

    # 2) локальний номер (починається з 0) → додаємо +38
    if digits.startswith("0"):
        return "+38" + digits  # +380...

    # 3) решта — вважаємо, що вже з міжнародним кодом (380, 1, 44 тощо)
    return "+" + digits

# Тести
raw_numbers = [
    "0503451234",          # локальний UA → +380503451234
    "(050) 888 99 00",     # локальний UA → +380508889900
    "+380501112233",       # вже з кодом → +380501112233
    "380671234567",        # без '+' але з кодом → +380671234567
    "+1 (415) 555-0133",   # US → +14155550133
    "0044 20 7946 0958",   # UK через '00' → +442079460958
    "   ",                 # порожньо → None
]
print([normalize_phone(n) for n in raw_numbers])