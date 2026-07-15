from langchain_core.tools import Tool

from app.agent.tools.chroma_tool import search_docs
from app.services.dify_client import call_dify_workflow


def leave_policy_then_approval(query: str) -> str:
    """先查请假制度，再结合制度调用 Dify 给出审批建议。"""
    policy = search_docs(f"请假制度相关：{query}")

    if not policy or policy.strip() == "未找到相关信息":
        return "未在知识库中找到请假制度，无法给出可靠审批结果。"

    workflow_input = (
        "你是企业请假审批助手。请基于以下制度与用户诉求，"
        "给出审批结论（通过/驳回/补充材料）及理由。\n\n"
        f"【用户请假诉求】\n{query}\n\n"
        f"【检索到的请假制度】\n{policy}\n"
    )

    approval = call_dify_workflow(workflow_input)

    return (
        "【匹配制度】\n"
        f"{policy}\n\n"
        "【审批结果】\n"
        f"{approval}"
    )


leave_workflow_tool = Tool(
    name="Leave_Policy_And_Approval",
    func=leave_policy_then_approval,
    description=(
        "处理请假申请类请求。会先查询请假制度，再结合制度进行审批判断。"
        "输入：用户的请假申请描述。"
    ),
)
