#1
first_list = []
print("Въведете 20 цели числа:")
for i in range(20):
    num = int(input(f"{i+1}:"))
    first_list.append(num)
    
sum1 = min(first_list) + max(first_list)
print(f"Сборът на най-малкият и най-големият член е {sum1}")

count = 0
# for i in range(len(first_list)):
#     if first_list[i] % 2 == 1:
#         count+=1
# print(f"Броят на нечетните елементи от списъка е {count}")
for num in first_list:
    if num % 2 == 1:
        count+=1
print(f"Броят на нечетните елементи от списъка е {count}")

second_list = [num for num in first_list if num % 5 == 0]
# for num in first_list:
#     if num % 5 == 0:
#         second_list.append(num)
print(f"Вторият списък е: {second_list}")

avg = sum(second_list) / len(second_list)
razl = max(second_list) - avg
print(f"Разликата на най-големия елемент и средноаритметичната стойност на елементите е {razl}")

sum2 = second_list[0] + second_list[-1]
second_list.append(sum2)

#2
class FoodDelivery:
    def __init__(self, order_number, destination, price, delivery_term, order_status):
        self.order_number = order_number
        self.destination = destination
        self.price = price
        self.delivery_term = delivery_term
        self.order_status = order_status

    def order_info(self):
        print(f"Номер на поръчка: {self.order_number}\nМясто на получаване: {self.destination}\nЦена: {self.price}\nСрок на доставка: {self.delivery_term}\nСтатус на поръчка: {self.order_status}")

    def change_term(self):
        # new_delivery_term = input("Въведете ново време за доставка: ")
        # self.delivery_term = new_delivery_term
        self.delivery_term = input("Въведете ново време за доставка: ")

order_list = []
n = int(input("Въведете брой поръчки:"))
for i  in range(n):
    new_order = FoodDelivery(int(input("Номер на поръчка: ")), input("Място на получаване: "), float(input("Цена: ")), input("Срок на доставка: "), input("Статус на поръчка: "))
    order_list.append(new_order)

num = int(input("Въведете номер на поръчка: "))
def status_info(order_list, num):
    for new_order in order_list:
        if num ==  new_order.order_number:
            print("Found")
            print(f"Статус на поръчката:{new_order.order_status}")
            break
    else:
        print("Not Found")

def add_order(order_list, new_order):
    order_list.append(new_order)

# add_order(order_list, new_order)
# new_order.order_info()
# new_order.change_term()
# status_info(order_list, 7)
