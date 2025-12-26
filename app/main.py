from fastapi import FastAPI, HTTPException
from app.cache import get_from_cache, save_to_cache
from app.llm_client import call_llm
from app.cost_tracker import log_usage
from app.limiter import check_limit

app = FastAPI()

@app.post("/ask")
def ask_llm(user: str, prompt: str):
    try:
        # 1. Rate / Token limit
        check_limit(user)

        # 2. Cache check
        cached = get_from_cache(prompt)
        if cached:
            return {"response": cached, "cached": True}

        # 3. Call LLM
        response, tokens = call_llm(prompt)

        # 4. Log cost
        cost = log_usage(user, tokens)

        # 5. Save cache
        save_to_cache(prompt, response)

        return {
            "response": response,
            "tokens_used": tokens,
            "cost": cost
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
