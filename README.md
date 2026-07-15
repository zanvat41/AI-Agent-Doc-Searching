# AI Agent 文档检索与流程助手

这是一个基于 FastAPI + LangChain 的企业内部 AI 助手示例项目，用于“制度/说明问答 + 流程办理”。

项目能力包括：
- 使用 Chroma + Ollama Embedding 的本地向量检索
- 基于工具路由的 Agent 决策（文档检索、请假审批、制度型办理、通用流程、计算器）
- 通过 Dify Workflow API 执行外部业务流程

## 环境要求

- Python 3.10 及以上
- 本地已安装并运行 Ollama
- 已拉取嵌入模型：

```powershell
ollama pull nomic-embed-text
```

- DeepSeek API Key（用于 Agent 推理模型）
- Dify API Key（用于 Workflow 调用）

## 环境变量配置

在项目根目录创建 `.env` 文件：

```env
DIFY_API_KEY=your_dify_api_key
DIFY_BASE_URL=https://api.dify.ai/v1
DEEPSEEK_API_KEY=your_deepseek_api_key
```

说明：
- `DIFY_BASE_URL` 在代码中默认是 `https://api.dify.ai/v1`。
- 若缺少 `DIFY_API_KEY` 或 `DEEPSEEK_API_KEY`，服务启动或请求阶段会报错。

## 安装依赖

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## 构建向量库

请先把 Markdown 文档放到 `data/docs`，然后执行：

```powershell
python build_vector_db.py
```

该脚本会：
- 读取 `data/docs` 下的 `*.md` 文档
- 按 chunk 规则切分文本
- 使用 Ollama（`nomic-embed-text`）生成向量
- 持久化到 `data/vector_store`

## 启动服务

```powershell
uvicorn app.main:app --reload
```

默认访问地址：
- API 根路径：`http://127.0.0.1:8000/`
- Swagger 文档：`http://127.0.0.1:8000/docs`

## API 使用方式

### 健康检查

```http
GET /
```

返回示例：

```json
{"msg": "AI Agent Running"}
```

### 对话接口

```http
POST /chat
Content-Type: application/json
```

请求体示例：

```json
{
  "query": "请假流程是什么？",
  "session_id": "default"
}
```

说明：`session_id` 当前在 schema 中保留，但尚未接入多轮会话状态。

curl 示例：

```powershell
curl -X POST "http://127.0.0.1:8000/chat" `
  -H "Content-Type: application/json" `
  -d "{\"query\":\"我想申请下周请假两天\",\"session_id\":\"demo\"}"
```

## 工具路由逻辑（当前实现）

Agent 配置了以下工具：
- `Company_Doc_Search`：从 Chroma 检索企业制度/说明文档
- `Leave_Policy_And_Approval`：先检索请假制度，再调用 Dify 给出审批建议
- `Policy_Based_Workflow`：先检索制度依据，再调用 Dify 处理非请假类申请
- `Business_Process_Workflow`：通用业务流程处理（Dify）
- `Calculator`：数学表达式计算

系统提示词中已约束“涉及规则判断时优先检索，再给结论”。

## 本地检索测试

执行：

```powershell
python test_rag.py
```

用于验证 `data/vector_store` 是否可正常加载并完成相似度检索。
