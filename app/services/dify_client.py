import requests
from app.config import settings


def clean_dify_output(text: str) -> str:
    """
    清洗 Dify 返回结果：
    找到最后一个 " </think>" 并取其后面的内容
    """
    if not text:
        return ""

    # 找到最后一个 " response" 出现的位置
    idx = text.lower().rfind("</think>")
    if idx != -1:
        # 取 "</think>" 后面的内容
        text = text[idx + len("</think>"):]

    return text.strip()


def call_dify_workflow(query: str) -> str:
    """调用 Dify Workflow API，返回清洗后的结果"""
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

    try:
        resp = requests.post(url, json=payload, headers=headers, timeout=30)
        resp.raise_for_status()

        data = resp.json()

        # Dify 常见输出字段兼容
        outputs = data.get("data", {}).get("outputs", {})
        raw_result = (
                outputs.get("result")
                or outputs.get("text")
                or outputs.get("answer")
                or str(outputs)
        )

        # 清洗
        cleaned = clean_dify_output(raw_result)
        return cleaned

    except Exception as e:
        return f"调用 Dify 出错: {str(e)}"