def get_user_input():
    print("=======pic2product=======")
    print("1. Поиск по фотографии")
    print("2. Поиск по названию")

    choice = input("Выберите опцию (1 или 2): ")

    while choice not in ("1", "2"):
        print("Пожалуйста, укажите корректную опцию ")
        print("1. Поиск по фотографии")
        print("2. Поиск по названию")
        choice = input("Выберите опцию (1 или 2): ")

    return choice

def get_photo_path():
    photo_path = input("Введите путь к фотографии: ")
    return photo_path

def get_product_name():
    product_name = input("Введите название продукта: ")
    return product_name

if __name__ == "__main__":
    get_user_input()