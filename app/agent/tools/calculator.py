from langchain_core.tools import Tool

def calculate(expression: str) -> str:
    """执行数学计算"""
    print("=================Calculator==================")
    try:
        return str(eval(expression))
    except:
        return "计算错误"

calc_tool = Tool(
    name="Calculator",
    func=calculate,
    description="执行数学计算，输入数学表达式，如 '365 * 24'"
)