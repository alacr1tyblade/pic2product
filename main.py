from interface import get_user_input, get_photo_path, get_product_name
from load_model import load_model
from nn_prompt import search

if __name__ == "__main__":

    text = get_product_name()

    request = search(text)

    print(request)