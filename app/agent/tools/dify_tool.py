from langchain_core.tools import Tool
from app.services.dify_client import call_dify_workflow

def run_dify_workflow(query: str) -> str:
    """调用 Dify 业务工作流处理复杂流程"""
    print("#################################################DIFY######################################")
    return call_dify_workflow(query)

dify_tool = Tool(
    name="Business_Process_Workflow",
    func=run_dify_workflow,
    description="处理企业业务流程，如请假审批、报销申请、采购流程等。输入：用户需求描述。"
)