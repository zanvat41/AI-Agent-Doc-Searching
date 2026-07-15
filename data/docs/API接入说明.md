# 开放API接入说明

## 认证方式
使用 Bearer Token 进行鉴权：
Authorization: Bearer YOUR_API_KEY

## 基础地址
https://api.demo-company.com/v1/

## 主要接口
- POST /chat       发起对话请求
- GET  /knowledge  查询知识库片段
- POST /workflow   触发Dify工作流

## 限流规则
- 免费版：每秒5次请求
- 企业版：每秒50次请求

## 错误码
- 401 未授权
- 429 超出限流
- 500 服务端异常