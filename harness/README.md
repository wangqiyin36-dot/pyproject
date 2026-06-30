# Harness - Python 版本工具框架

这是一个基于 go-tiny-claw 结构设计的 Python 工具框架。

## 目录结构

```
harness/
├── cmd/
│   └── claw/
│       └── main.py          # 程序入口
├── internal/
│   ├── engine/              # MainLoop 核心实现
│   ├── provider/            # 大模型接口抽象与具体厂商 SDK 实现
│   ├── context/             # Token 监控、Prompt 动态组装
│   ├── tools/               # 工具注册表、Middleware、基础极简工具(bash/edit等)
│   ├── memory/              # 基于文件系统的记忆状态存取
│   └── feishu/              # 飞书机器人交互回调
├── __init__.py
└── README.md
```

## 快速开始

运行程序：
```bash
python harness/cmd/claw/main.py
```
