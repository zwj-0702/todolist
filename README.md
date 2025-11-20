# 📝 简易 TodoList Web 应用

本项目是一个基于 **FastAPI（后端） + 原生 HTML/JS（前端）** 的 Todo List Web 应用，用于展示基础 Web 全栈开发流程。

---

## ✨ 功能特性

-  添加待办事项（标题 + 可选描述）
- 删除待办事项
- 标记任务完成 / 未完成
- 查看待办事项列表（自动刷新）
- 💾 **JSON 文件持久化**（数据不会丢失）


## 📂 项目结构
Todolist/
│
├── backend/
│ ├── main.py # FastAPI 后端入口
│ ├── todos.json # 数据存储文件（自动生成）
│
├── frontend/
│ ├── index.html # 前端界面
│
└── README.md # 项目说明文档
