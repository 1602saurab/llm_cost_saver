cache_store = {}

def get_from_cache(prompt):
    return cache_store.get(prompt)

def save_to_cache(prompt, response):
    cache_store[prompt] = response
