import random

secret = random.randint(1, 100)
tries = 0

while True:
    text = input("خمن رقم من 1 لـ 100: ")
    if not text.isdecimal():
        print("اكتب رقم صحيح")
        continue

    guess = int(text)
    tries += 1

    if guess < secret:
        print("أكبر")
    elif guess > secret:
        print("أصغر")
    else:
        print(f"صح! من {tries} محاولات")
        break
