<div align="center">

# Quick FastAPI Small

**轻量级 FastAPI 项目模板 | FastAPI Starter Template & Boilerplate**

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-D71F00?logo=sqlalchemy&logoColor=white)](https://www.sqlalchemy.org/)
[![uv](https://img.shields.io/badge/uv-Package%20Manager-DE5FE9?logo=uv&logoColor=white)](https://docs.astral.sh/uv/)
[![Ruff](https://img.shields.io/badge/Ruff-Linter-D7FF64?logo=ruff&logoColor=black)](https://docs.astral.sh/ruff/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

一个面向小型项目的 FastAPI 示例仓库，使用 `uv` 管理依赖与命令执行，提供清晰的目录结构、最小可运行接口、数据库初始化脚本和基础测试。

[快速开始](#-快速开始) · [项目结构](#-项目结构) · [开发命令](#-开发命令) · [扩展指南](#-适合如何扩展)

</div>

---

## 🎯 适用场景

| 场景 | 说明 |
|------|------|
| 🧪 MVP / PoC 后端 | 快速搭建 RESTful API 原型，验证产品想法 |
| 🔧 内部工具 API | 为管理后台、运营工具提供轻量后端服务 |
| 📚 FastAPI 学习项目 | 工程化分层结构（Router → Service → CRUD），开箱即用 |
| 👤 用户管理微服务 | 内置用户模型与 CRUD，预留认证路由，可快速扩展为完整用户系统 |
| 🏗️ 项目脚手架 | 作为 Python Web 项目模板，fork 后直接开发业务逻辑 |

## ✨ 特性

- ⚡ **极速依赖管理** — 使用 `uv` 管理依赖、虚拟环境和锁文件
- 🚀 **最小可运行 API** — 基于 FastAPI，开箱即用
- 🗄️ **数据库就绪** — SQLAlchemy ORM + SQLite 本地快速启动
- 📐 **清晰分层** — 预留 `routers / services / crud / utils` 结构
- 🧪 **内置测试** — `pytest` 测试框架已配置
- 🔍 **代码质量** — `ruff` 静态检查，保持代码整洁

## 🛠️ 技术栈

| 类别 | 技术 |
|------|------|
| 语言 | Python 3.12 |
| Web 框架 | FastAPI |
| ORM | SQLAlchemy 2.0 |
| 配置管理 | Pydantic Settings |
| 数据库迁移 | Alembic |
| 测试 | Pytest |
| 代码检查 | Ruff |
| 包管理 | uv |

## 🚀 快速开始

```bash
# 1. 克隆项目
git clone <your-repo-url>
cd quick-fastapi-small

# 2. 安装依赖
uv sync

# 3. 初始化数据库
uv run python scripts/init_db.py

# 4. 启动开发服务
uv run uvicorn app.main:app --reload
```

启动成功后，访问以下地址：

| 服务 | 地址 |
|------|------|
| 应用首页 | http://127.0.0.1:8000 |
| Swagger 文档 | http://127.0.0.1:8000/docs |
| ReDoc 文档 | http://127.0.0.1:8000/redoc |

## 📡 示例接口

<details>
<summary><b>GET /</b> — 健康检查</summary>

```json
{
  "message": "FastAPI 小型项目已启动"
}
```
</details>

<details>
<summary><b>POST /api/users</b> — 创建用户</summary>

```json
// 请求体
{
  "email": "demo@example.com",
  "full_name": "Demo User"
}
```
</details>

<details>
<summary><b>GET /api/users</b> — 查询用户列表</summary>

返回用户数组。
</details>

## 📁 项目结构

```text
quick-fastapi-small/
├── app/
│   ├── main.py          # 应用入口
│   ├── config.py         # 配置管理
│   ├── database.py       # 数据库连接与会话
│   ├── models.py         # SQLAlchemy 模型
│   ├── schemas.py        # 请求与响应模型
│   ├── dependencies.py   # 依赖注入
│   ├── routers/          # 路由层
│   ├── services/         # 业务逻辑层
│   ├── crud/             # 数据访问层
│   └── utils/            # 工具函数
├── scripts/
│   └── init_db.py        # 数据库初始化脚本
├── tests/
│   └── test_routers/     # 路由测试
├── .env.example
├── pyproject.toml
├── uv.lock
└── README.md
```

## 💻 开发命令

```bash
uv sync                        # 同步依赖
uv run uvicorn app.main:app --reload  # 启动服务
uv run pytest                  # 运行测试
uv run ruff check .            # 静态检查
```

## 🔧 环境变量

复制 `.env.example` 创建 `.env` 文件：

```bash
cp .env.example .env
```

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `APP_NAME` | Quick FastAPI Small | 应用名称 |
| `APP_ENV` | development | 运行环境 |
| `DATABASE_URL` | sqlite:///./app.db | 数据库连接地址 |

## 📈 适合如何扩展

当项目继续增长时，可以按需加入：

- 🔐 JWT 认证
- 🗃️ Alembic 迁移目录
- 📦 按业务域拆分 `models/` 与 `schemas/`
- 🔀 `api/v1/` 版本路由
- ⚡ Redis 缓存或异步任务

> 💡 **何时升级？** 当业务域超过 3 个、路由文件明显增多、模型数量超过 5 个或多人并行协作时，建议从”小型结构”升级为”中型结构”。

## ✅ 测试状态

| 检查项 | 状态 |
|--------|------|
| `ruff check` | ✅ 通过 |
| `pytest` | ✅ 通过 |
| `init_db.py` | ✅ 可执行 |
| `uvicorn` 启动 | ✅ 正常 |

## 🤝 贡献

欢迎基于这个仓库继续扩展。如果你准备把它作为模板仓库使用，建议补充：

- CI/CD 配置（GitHub Actions）
- Issue / PR 模板
- Changelog
- 发布说明

欢迎提交 Issue 和 Pull Request！

## 📄 License

本项目采用 [MIT License](LICENSE) 开源。

你可以自由使用、修改、分发和商用，但需保留原始版权声明与许可证文本。

---

<div align="center">

如果这个项目对你有帮助，欢迎点个 ⭐ Star 支持一下！

**Quick FastAPI Small** — 小项目，大起步。

</div>
