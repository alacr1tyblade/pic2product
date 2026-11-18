#дописать проверку на некорректные данные в консоли

from interface import get_user_input, get_photo_path, get_product_name

if __name__ == "__main__":

    choice = get_user_input()

    if choice == "1":

        path_to_photo = get_photo_path()
        #write the function for search by photo

    elif choice == "2":

        text = get_product_name()
        #write the function for search by text
