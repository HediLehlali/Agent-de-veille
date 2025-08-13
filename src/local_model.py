# src/local_model.py
from llama_cpp import Llama

# Charger le modèle local (chemin à adapter)
MODEL_PATH = "models/mistral-7b-instruct-v0.2.Q4_K_M.gguf"

# Initialisation
llm = Llama(model_path=MODEL_PATH, n_ctx=2048, n_threads=8)

def local_generate(prompt, max_tokens=200, temperature=0.3):
    """Génère un texte avec le modèle local"""
    output = llm(
        prompt,
        max_tokens=max_tokens,
        temperature=temperature,
        stop=["</s>", "###"]
    )
    return output["choices"][0]["text"].strip()
