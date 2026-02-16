# PRD 管理脚本使用指南

## 脚本说明

`prd_manager.py` 是一个 PRD（产品需求文档）管理工具，用于存储、查询、更新和管理 PRD 文档。

### 核心功能

1. **查询 PRD**：根据项目名称或标签查找历史 PRD
2. **创建 PRD**：新建一个 PRD 文档并存储到存档目录
3. **更新 PRD**：更新现有的 PRD 文档
4. **列出所有 PRD**：查看所有已存档的 PRD 列表

---

## 安装和准备

### 前置要求

- Python 3.6 或更高版本
- 无需安装额外的 Python 包（仅使用标准库）

### 创建 PRD 存档目录

在 Skill 使用前，需要创建 PRD 存档目录：

```bash
mkdir -p ./prd-archive
```

---

## 使用方法

### 1. 查询 PRD

#### 按项目名称查询

```bash
python scripts/prd_manager.py find --project-name "会议纪要助手"
```

**输出示例**：
```
找到 PRD: 会议纪要助手 App
文件路径: ./prd-archive/会议纪要助手.md
标签: 会议, 协作, AI
更新时间: 2025-01-21T12:00:00

==================================================

# 会议纪要助手 PRD

## 功能概述
...
```

#### 按标签查询

```bash
python scripts/prd_manager.py find --tags 会议 协作
```

**输出示例**：
```
找到 PRD: 会议纪要助手 App
文件路径: ./prd-archive/会议纪要助手.md
标签: 会议, 协作, AI
更新时间: 2025-01-21T12:00:00

==================================================

# 会议纪要助手 PRD

## 功能概述
...
```

#### 未找到的情况

```bash
python scripts/prd_manager.py find --project-name "不存在的项目"
```

**输出示例**：
```
未找到匹配的 PRD
```

---

### 2. 创建 PRD

#### 基本用法

```bash
python scripts/prd_manager.py create \
  --project-name "会议纪要助手" \
  --content "# 会议纪要助手 PRD

## 功能概述
会议纪要助手是一个 AI 驱动的会议记录和协作工具..."

```

**输出示例**：
```
PRD 已创建: ./prd-archive/会议纪要助手.md
```

#### 带标签和描述

```bash
python scripts/prd_manager.py create \
  --project-name "会议纪要助手" \
  --content "# 会议纪要助手 PRD

## 功能概述
..." \
  --tags 会议 协作 AI \
  --description "会议纪要助手 App"
```

#### 覆盖已存在的 PRD

如果项目已存在，使用 `--overwrite` 参数覆盖：

```bash
python scripts/prd_manager.py create \
  --project-name "会议纪要助手" \
  --content "# 更新后的 PRD

## 更新内容
..." \
  --overwrite
```

---

### 3. 更新 PRD

#### 更新内容

```bash
python scripts/prd_manager.py update \
  --project-name "会议纪要助手" \
  --content "# 更新后的 PRD

## 更新内容
..."
```

**输出示例**：
```
PRD 已更新: ./prd-archive/会议纪要助手.md
```

#### 更新标签和描述

```bash
python scripts/prd_manager.py update \
  --project-name "会议纪要助手" \
  --tags 会议 协作 AI 音频转写 \
  --description "会议纪要助手 App（支持音频转写）"
```

---

### 4. 列出所有 PRD

```bash
python scripts/prd_manager.py list
```

**输出示例**：
```
共有 2 个 PRD:

项目名称: 会议纪要助手
描述: 会议纪要助手 App
标签: 会议, 协作, AI
文件路径: ./prd-archive/会议纪要助手.md
创建时间: 2025-01-21T10:00:00
更新时间: 2025-01-21T12:00:00
--------------------------------------------------
项目名称: 资源管理系统
描述: 企业资源管理系统
标签: 资源, 管理, 企业
文件路径: ./prd-archive/资源管理系统.md
创建时间: 2025-01-20T15:00:00
更新时间: 2025-01-21T09:00:00
--------------------------------------------------
```

---

## 文件结构

### PRD 存档目录

```
prd-archive/
├── index.json                 # PRD 索引文件
├── 会议纪要助手.md            # PRD 文档
├── 资源管理系统.md            # PRD 文档
└── ...
```

### index.json 结构

```json
{
  "projects": {
    "会议纪要助手": {
      "filename": "会议纪要助手.md",
      "created_at": "2025-01-21T10:00:00",
      "updated_at": "2025-01-21T12:00:00",
      "tags": ["会议", "协作", "AI"],
      "description": "会议纪要助手 App"
    },
    "资源管理系统": {
      "filename": "资源管理系统.md",
      "created_at": "2025-01-20T15:00:00",
      "updated_at": "2025-01-21T09:00:00",
      "tags": ["资源", "管理", "企业"],
      "description": "企业资源管理系统"
    }
  },
  "last_updated": "2025-01-21T12:00:00"
}
```

---

## 在 Skill 工作流中的应用

### Gem2（需求转功能）

当 Gem2 接收到功能需求时，首先查询是否有同类项目的 PRD：

```bash
# 智能体调用
python scripts/prd_manager.py find --project-name "会议纪要助手"
```

**如果找到**：
- 读取历史 PRD 内容
- 分析新功能与现有功能的冲突
- 在功能列表中标注冲突和影响

**如果未找到**：
- 直接进行功能设计
- 无需进行冲突检测

### Gem2.5（功能设计细化）

当 Gem2.5 接收到功能列表时，同样查询是否有同类项目的 PRD：

```bash
# 智能体调用
python scripts/prd_manager.py find --project-name "会议纪要助手"
```

**如果找到**：
- 读取历史 PRD 内容
- 进行详细的冲突检测和风险分析
- 在功能设计文档中输出冲突检测报告

**如果未找到**：
- 直接进行功能设计
- 无需进行冲突检测

**存档 PRD（可选）**：

当功能设计方案确定后，可以存档到 PRD 存档目录：

```bash
# 智能体调用
python scripts/prd_manager.py create \
  --project-name "会议纪要助手" \
  --content "<功能设计文档内容>" \
  --tags 会议 协作 AI \
  --description "会议纪要助手 App"
```

或更新现有 PRD：

```bash
# 智能体调用
python scripts/prd_manager.py update \
  --project-name "会议纪要助手" \
  --content "<更新后的功能设计文档内容>"
```

---

## 常见问题

### Q1: 如何判断"同类需求"？

**A**: 脚本支持两种判断方式：
1. **按项目名称**：最准确的方式，需要用户提供明确的项目名称
2. **按标签**：适用于跨项目查找，可以按业务领域、技术栈等标签查询

### Q2: PRD 文件损坏了怎么办？

**A**:
1. 可以手动编辑 `prd-archive/index.json` 修复索引
2. 可以使用 `--overwrite` 参数重新创建 PRD

### Q3: 如何批量导入历史 PRD？

**A**:
目前需要逐个创建，但可以通过脚本批量处理：

```bash
# 批量创建的示例脚本
for file in *.md; do
  python scripts/prd_manager.py create \
    --project-name "$(basename "$file" .md)" \
    --content "$(cat "$file")"
done
```

### Q4: PRD 文件可以放在其他目录吗？

**A**:
可以，使用 `--prd-dir` 参数指定目录：

```bash
python scripts/prd_manager.py --prd-dir /path/to/prd-archive list
```

---

## 总结

PRD 管理脚本提供了完整的 PRD 存档和查询功能，支持：
- 按项目名称或标签查询历史 PRD
- 创建、更新、列出 PRD
- 与 Gem2 和 Gem2.5 无缝集成
- 支持冲突检测和风险评估

通过这个脚本，Gem2 和 Gem2.5 可以自动访问之前的 PRD，进行冲突检测，确保功能设计的一致性和可行性。
