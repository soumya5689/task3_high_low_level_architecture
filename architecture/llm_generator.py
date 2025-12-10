# architecture/llm_generator.py

from transformers import T5Tokenizer, T5ForConditionalGeneration

tokenizer = T5Tokenizer.from_pretrained("google/flan-t5-base")
model = T5ForConditionalGeneration.from_pretrained("google/flan-t5-base")


def generate_llm_output(prompt: str, max_tokens=350):
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True)

    output = model.generate(
        **inputs,
        max_length=max_tokens,
        num_beams=5,                
        length_penalty=1.0,
        repetition_penalty=1.2,    
        early_stopping=True
    )

    return tokenizer.decode(output[0], skip_special_tokens=True)
