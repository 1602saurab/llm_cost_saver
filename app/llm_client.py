import tiktoken

def call_llm(prompt):
    # MOCK RESPONSE (replace with OpenAI/Gemini later)
    response = f"LLM response for: {prompt}"

    enc = tiktoken.get_encoding("cl100k_base")
    tokens = len(enc.encode(prompt + response))

    return response, tokens
