import os
from openai import OpenAI

_client = None


def _get_client():
    global _client
    if _client is None:
        _client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    return _client


def handle_product_query(user_input):
    """呼叫 OpenAI（含網路搜尋）回答 3C 產品問題：規格、價格、比較等"""
    try:
        response = _get_client().chat.completions.create(
            model="gpt-4o-mini-search-preview",
            web_search_options={},
            messages=[
                {"role": "system", "content": "你是一個專業的3C產品推薦助手，請用繁體中文簡潔回答。"},
                {"role": "user", "content": user_input},
            ],
            max_tokens=800,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"查詢發生錯誤: {e}"
