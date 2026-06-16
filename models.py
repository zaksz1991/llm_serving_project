from transformers import pipeline

generator = pipeline("text-generation", model="TinyLlama/TinyLlama-1.1B-Chat-v1.0")

def get_response(user_input, system_prompt):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ]
    prompt = generator.tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    response = generator(prompt, max_new_tokens=100, do_sample=True, temperature=0.7)
    return response[0]['generated_text'].split("<|assistant|>")[-1].strip()