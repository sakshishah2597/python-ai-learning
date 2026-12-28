def dice():
    import random
    return random.randint(1, 6)

def password_generator(length):
    import random
    import string
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

def birthday_countdown(birthday):
    from datetime import datetime
    today = datetime.now()
    birthday_date = datetime.strptime(birthday, "%Y-%m-%d")
    next_birthday = birthday_date.replace(year=today.year)
    if next_birthday < today:
        next_birthday = next_birthday.replace(year=today.year + 1)
    countdown = (next_birthday - today).days
    return countdown