from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import streamlit as st
from config import MODEL_NAME

print("Loading AI Model...")

@st.cache_resource
def load_model():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        torch_dtype="auto",
        low_cpu_mem_usage=True
    )

    model.eval()

    return tokenizer, model


tokenizer, model = load_model()


def ask_ai(question):
    prompt = f"""You are an agriculture assistant.

Question:
{question}

Answer:
"""

    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=120,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    answer = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return answer