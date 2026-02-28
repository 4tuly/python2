def create_phone_number(lst: list) -> str:
    """Решение для Задачи 1"""
    return f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"

def duplicate_encode(text: str) -> str:
    """Решение для Задачи 2"""
    lower_text = text.lower()
    count = {}
    for ch in lower_text:
        count[ch] = count.get(ch, 0) + 1
    result = []
    for ch in text:
        if count[ch.lower()] == 1:
            result.append('(')
        else:
            result.append(')')
    return ''.join(result)

def is_valid_walk(walk: list) -> bool:
    """Решение для Задачи 3"""
    if len(walk) != 10:
        return False
    x = y = 0
    for step in walk:
        if step == 'n':
            y += 1
        elif step == 's':
            y -= 1
        elif step == 'e':
            x += 1
        elif step == 'w':
            x -= 1
    return x == 0 and y == 0

def move_zeros(lst: list) -> list:
    """Решение для Задачи 4"""
    not_zeros = [x for x in lst if x != 0]
    zeros = [0] * (len(lst) - len(not_zeros))
    return not_zeros + zeros

def find_uniq(lst: list):
    """Решение для Задачи 5"""
    if lst[0] != lst[1] and lst[0] != lst[2]:
        return lst[0]
    if lst[1] != lst[0] and lst[1] != lst[2]:
        return lst[1]
    common = lst[0]
    for num in lst:
        if num != common:
            return num
    return None
