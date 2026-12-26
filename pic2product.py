from interface import get_user_input, get_photo_path, get_product_name
from nn_prompt import search
from image_handler import search_by_image

if __name__ == "__main__":
    while True:
        mode = get_user_input()

        if mode == '1':
            try:
                print(search_by_image(get_photo_path()))
            except Exception as e:
                print("Возникла ошибка. Пожалуйста начните заново")

        elif mode == '2':
            query = get_product_name()
            print(search(query))

        elif mode == '3':
            break
