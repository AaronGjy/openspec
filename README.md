# openspec 黑熊怪主刀

一个用 OpenSpec 规范驱动的 Python 练习项目，目前包含一个适合零基础入门的终端小游戏。

## 项目简介

本项目有两层用途：

1. **练习项目**：从零开始的小型 Python 项目，帮助零基础学习者掌握变量、循环、条件判断和输入输出。
2. **规范驱动开发**：使用 OpenSpec 管理需求与变更，所有功能都经过 proposal、spec、design、tasks 四个规划文件后再实现。

## 环境要求

- Python 3.10+
- 使用 `venv` 管理虚拟环境

## 快速上手

```powershell
# 1. 进入项目目录
cd D:\deveople\PythonProject\openspec

# 2. 创建虚拟环境
python -m venv .venv

# 3. 激活虚拟环境（Windows PowerShell）
.venv\Scripts\Activate.ps1

# 4. 安装项目及依赖
pip install -e .
```

> 开发时安装测试依赖：`pip install -e ".[dev]"`

## 猜大小游戏

程序随机想一个 1 到 10 的整数，你反复输入数字，它提示"大了"或"小了"，猜中即结束。

运行：

```powershell
python guess.py
```

示例：

```
我心里想了一个 1-10 之间的数字，猜猜看！
请输入一个数字：5
大了
请输入一个数字：2
小了
请输入一个数字：3
猜对了!
```

游戏逻辑只有约 10 行，全部在 `guess.py` 中。第一版不处理非数字输入，也不限制猜测次数。

## 项目结构

```
openspec/
├── guess.py          # 猜大小游戏（当前唯一实现）
├── pyproject.toml    # 项目配置与依赖
├── README.md
├── docs/             # 文档目录
└── openspec/         # OpenSpec 规范与变更
    ├── config.yaml
    └── changes/
        └── simple-text-adventure-game/   # 猜大小游戏的 change 规划
```

## OpenSpec 工作流

项目的变更通过 OpenSpec 管理，位于 `openspec/changes/` 下的每个 change 包含：

- `proposal.md` —— 为什么做、做什么
- `specs/<capability>/spec.md` —— 系统行为需求
- `design.md` —— 技术设计
- `tasks.md` —— 可追踪的实现任务

常用命令：

```powershell
openspec list                              # 查看变更
openspec status --change "<名称>"           # 查看变更状态
openspec validate "<名称>"                  # 校验变更
```

> 注：`pyproject.toml` 中声明了 `openspec` 命令行入口，但对应的 `src/openspec/cli.py` 尚未实现，因此该入口目前不可用。规范操作请直接使用 `openspec` CLI 工具。
