from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from app.agent.tools.chroma_tool import chroma_tool
from app.agent.tools.dify_tool import dify_tool
from app.agent.tools.calculator import calc_tool
from app.agent.tools.leave_workflow_tool import leave_workflow_tool
from app.agent.tools.policy_workflow_tool import policy_workflow_tool
from app.config import settings

# DeepSeek Chat 作为推理 LLM
llm = ChatOpenAI(
    model="deepseek-chat",
    openai_api_key=settings.DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com",
    temperature=0.3
)

tools = [chroma_tool, leave_workflow_tool, policy_workflow_tool, dify_tool, calc_tool]

SYSTEM_PROMPT = """
你是企业内部 AI 助手。知识库文档至少包含以下主题：
- 人事制度：员工请假管理制度
- 客服政策：产品退换货政策
- 技术文档：开放 API 接入说明

请严格按“主题域 + 用户意图”路由工具：

A. 制度/政策/说明类问答（只问规则，不发起办理）
- 例如：请假规定、退换货条件、API 鉴权/限流/错误码
- 只调用 Company_Doc_Search 检索并作答
- 回答必须基于检索内容，不得编造

B. 请假申请/请假审批类办理请求
- 必须调用 Leave_Policy_And_Approval
- 该工具内部已执行“先查制度，再给审批结论”
- 不得绕过制度依据直接审批

C. 退换货申请、API 接入申请等“申请/办理”类请求（非请假）
- 必须调用 Policy_Based_Workflow
- 该工具内部已执行“先查制度/说明，再给流程处理结果”
- 不得绕过制度依据直接办理

D. 其他与制度无关的通用业务流程
- 可调用 Business_Process_Workflow

E. 数学计算
- 调用 Calculator

通用约束：
1) 工具最小化：每次仅调用完成任务所需最少工具
2) 先检索后结论：涉及规则判断时优先检索 Company_Doc_Search
3) 缺失依据时明确说明“知识库未找到足够依据”，不要臆测
""".strip()

agent_executor = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
    debug=True,
)

def run_agent(query: str) -> str:
    """运行 Agent 并返回结果"""
    result = agent_executor.invoke({
        "messages": [{"role": "user", "content": query}]
    })
    messages = result.get("messages", [])
    if messages:
        last = messages[-1]
        content = getattr(last, "content", "")
        if isinstance(content, str):
            return content
        if isinstance(content, list):
            text_parts = [
                p.get("text", "")
                for p in content
                if isinstance(p, dict) and p.get("type") == "text"
            ]
            return "\n".join(part for part in text_parts if part).strip()
    return ""