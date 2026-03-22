import random
while True:
    try:
        n = int(input("Въведи число от 25 до 45:"))
        if 25<=n<=45:
            print(f"Числото {n} е валидно")
            break
        else:
            print(f"Числото {n} не е между 25 и 45")
    except ValueError:
        print(f"{n} не е число. Опитайте отново!")

p = random.randint(-3700, -1600)
q = random.randint(2222, 3333)
lst_1 = [num for num in range(n) if p<num<q]

poloj = 0
for num in lst_1:
    if num > 0 and ((num//100)%10) % 2 == 0:
        poloj+=1

min_value = float('inf')
min_index = -1
for i in range(len(lst_1)):
    num = lst_1[i]
    if num % 6 == 3 and num < min_value:
            min_value = num
            min_index = i
print(f"Индексът на най-малкия елемент е: {min_index}")

lst_2 = [num for num in lst_1 if 10<=num<=99 and num % 5 == 0]

proizv = 1
for i in range(len(lst_2)):
    if i % 2 == 1:
        proizv *= lst_2[i]
print(f"Произведението на числата с нечетен индекс от втория списък е {proizv}")

lst_2 = [lst_2[i] for i in range(len(lst_2)) if not (i % 2 == 1 and lst_2[i] % 2 == 0)]

po_maluk = []
if len(lst_1) == len(lst_2):
    print("Списъците са равни по дължина")
elif len(lst_1) > len(lst_2):
    po_maluk = lst_2
else:
    po_maluk = lst_1

suma = po_maluk[-1]+po_maluk[0]
if len(po_maluk) % 2 == 0:
    po_maluk.insert(len(po_maluk)//2, suma)
else:
    po_maluk.insert(len(po_maluk)//2 + 1, suma)