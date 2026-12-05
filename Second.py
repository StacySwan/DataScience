input("Добро пожаловать в кафе")
culinary_dish = int(input("Введите число от 1 до 7 и узнаете, какое блюдо вам принесут: "))

match culinary_dish:
    case 1:
        print("Пицца")
    case 2:
        print("Паста")
    case 3:
        print("Жаркое")
    case 4:
        print("Фруктовый пирог")
    case 5:
        print("Мороженое")
    case 6:
        print("Лимонад")
    case 7:
        print("Салат")
    case _:
        print("Ошибка: нужно ввести целое число от 1 до 7")