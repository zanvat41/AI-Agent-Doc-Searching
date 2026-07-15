from langchain_core.tools import Tool

from app.agent.tools.chroma_tool import search_docs
from app.services.dify_client import call_dify_workflow


def policy_then_workflow(query: str) -> str:
    """先检索制度/说明，再结合依据调用 Dify 处理申请类请求。"""
    policy = search_docs(query)

    if not policy or policy.strip() == "未找到相关信息":
        return "未在知识库中找到足够制度依据，暂无法执行可靠的申请处理。"

    workflow_input = (
        "你是企业流程助手。请严格基于给定制度依据处理用户申请。"
        "输出：结论、依据、需补充材料（如有）、后续步骤。\n\n"
        f"【用户申请】\n{query}\n\n"
        f"【制度/说明依据】\n{policy}\n"
    )

    result = call_dify_workflow(workflow_input)

    return (
        "【匹配制度】\n"
        f"{policy}\n\n"
        "【流程结果】\n"
        f"{result}"
    )


policy_workflow_tool = Tool(
    name="Policy_Based_Workflow",
    func=policy_then_workflow,
    description=(
        "处理依赖公司制度的申请/办理请求。"
        "会先检索知识库制度，再基于依据调用流程工作流。"
        "适用于退换货申请、API 接入申请、规则依赖型审批。"
    ),
)
