import random

def get_numbers_ticket(min_num, max_num, quantity):
      # Базові валідації
    if not isinstance(min_num, int) or not isinstance(max_num, int) or not isinstance(quantity, int):
        return []
    if min_num < 1 or max_num > 1000:
        return []
    if min_num > max_num:
        return []
    if quantity < 1 or quantity > (max_num - min_num + 1):
        return []

    return sorted(random.sample(range(min_num, max_num + 1), quantity)) #вибір унікальних чисел

#Тестування функції
min_num = 7
max_num = 40
quantity = 3

lottery_numbers = get_numbers_ticket(min_num, max_num, quantity)
print("Ваші лотерейні числа:", lottery_numbers)
