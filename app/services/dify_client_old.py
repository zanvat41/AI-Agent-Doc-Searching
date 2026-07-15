import requests
from app.config import settings

def call_dify_workflow(query: str) -> str:
    url = f"{settings.DIFY_BASE_URL}/workflows/run"
    payload = {
        "inputs": {"query": query},
        "response_mode": "blocking",
        "user": "demo_user"
    }
    headers = {
        "Authorization": f"Bearer {settings.DIFY_API_KEY}",
        "Content-Type": "application/json"
    }

    resp = requests.post(url, json=payload, headers=headers, timeout=30)
    resp.raise_for_status()
    print(resp.json())
    return resp.json()["data"]["outputs"]["result"]