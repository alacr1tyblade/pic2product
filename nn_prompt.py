from load_model import load_model

tokenizer, model = load_model()

def get_prompt(query):

    prompt = f"Преобразуй запрос пользователя в короткую поисковую фразу для поиска товара на маркетплейсах. Сохрани указанные бренд, модель, характеристики и назначение. Убери лишние слова и исправь очевидные опечатки. Не добавляй характеристики, которых нет в запросе. Верни только одну поисковую фразу. Запрос: «{query}»"

    return prompt

def search(query):

    prompt = get_prompt(query)
    messages = [
        {"role": "user", "content": prompt}
    ]
    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
        enable_thinking=False 
    )
    model_inputs = tokenizer([text], return_tensors="pt").to(model.device)

    generated_ids = model.generate(
        **model_inputs,
        max_new_tokens=64
    )
    output_ids = generated_ids[0][model_inputs.input_ids.shape[1]:]
    content = tokenizer.decode(output_ids, skip_special_tokens=True).strip()
    
    return content