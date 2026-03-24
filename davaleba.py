import math


a = int(input("შეიყვანეთ პირველი კათეტის სიგრძე: "))
b = int(input("შეიყვანეთ მეორე კათეტის სიგრძე: "))

ჰიპოთენუზის გამოთვლა
hypotenuse = math.sqrt(a2 + b2)


area = (a * b) / 2

print(f"ჰიპოთენუზა: {hypotenuse}")
print(f"ფართობი: {area}")




total_seconds = int(input("შეიყვანეთ წამების რაოდენობა: "))


hours = total_seconds // 3600


remaining_seconds = total_seconds % 3600


minutes = remaining_seconds // 60


seconds = remaining_seconds % 60

print(f"{total_seconds} წამი არის: {hours} საათი, {minutes} წუთი, {seconds} წამი")