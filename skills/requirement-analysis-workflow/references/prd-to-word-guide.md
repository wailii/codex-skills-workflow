# PRD 转 Word 工具使用指南

## 工具说明

`prd_to_word.py` 是一个 PRD 转 Word 工具，使用 Pandoc 将 Markdown 格式的 PRD 转换为 Word 文档，支持自定义样式模板。

### 核心功能

1. **检查 Pandoc 安装**：验证 Pandoc 是否已正确安装
2. **导出默认模板**：导出 Pandoc 的默认 Word 模板，用于自定义样式
3. **列出所有模板**：查看所有已配置的 Word 模板
4. **转换 Markdown 到 Word**：将 Markdown 文件转换为 Word 文档，支持应用自定义模板

---

## 安装和准备

### 第 1 步：安装 Pandoc

#### Windows
1. 访问 https://pandoc.org/installing.html
2. 下载 Windows 安装包（.msi）
3. 运行安装程序，按提示完成安装
4. 验证安装：
   ```bash
   pandoc --version
   ```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install pandoc
```

#### macOS
```bash
brew install pandoc
```

### 第 2 步：验证安装

使用以下命令验证 Pandoc 是否已正确安装：

```bash
python scripts/prd_to_word.py check
```

**输出示例**：
```
✓ Pandoc 已安装: pandoc 3.1.1
```

---

## 使用方法

### 1. 导出默认 Word 模板

首次使用时，需要导出 Pandoc 的默认 Word 模板：

```bash
python scripts/prd_to_word.py export-template
```

**输出示例**：
```
正在导出默认 Word 模板...
✓ 默认模板已导出到: ./prd-archive/templates/default-reference.docx

下一步:
  1. 用 Microsoft Word 打开模板文件
  2. 修改样式（标题、正文、表格等）
  3. 保存模板文件
  4. 使用以下命令转换 PRD:
     python scripts/prd_to_word.py convert --template default-reference.docx --input <prd-file>
```

### 2. 自定义 Word 模板样式

导出默认模板后，需要自定义样式：

#### 打开模板文件
使用 Microsoft Word 打开 `./prd-archive/templates/default-reference.docx`

#### 修改样式
在 Word 中，找到"开始"选项卡中的"样式"面板，修改以下样式：

**常用样式配置示例**：

| 样式名称 | 字体 | 字号 | 颜色 | 对齐方式 | 说明 |
|----------|------|------|------|----------|------|
| **标题 1（Heading 1）** | 黑体 | 小二（22pt） | 黑色 | 居中 | 一级标题 |
| **标题 2（Heading 2）** | 黑体 | 三号（16pt） | 黑色 | 左对齐 | 二级标题 |
| **标题 3（Heading 3）** | 黑体 | 四号（14pt） | 黑色 | 左对齐 | 三级标题 |
| **正文（Normal）** | 宋体 | 小四（12pt） | 黑色 | 左对齐 | 正文内容 |
| **代码块（Code Block）** | Consolas | 10pt | 黑色 | 左对齐 | 代码块，灰色背景 |
| **表格（Table）** | 宋体 | 小四（12pt） | 黑色 | 左对齐 | 表格，黑色边框 |

**修改步骤**：
1. 在"样式"面板中找到要修改的样式（如"标题 1"）
2. 右键点击样式，选择"修改"
3. 在弹出的对话框中修改格式：
   - 字体：选择字体类型
   - 字号：选择或输入字号
   - 颜色：选择字体颜色
   - 对齐方式：选择对齐方式
   - 段落间距：设置段前、段后间距
4. 点击"确定"保存样式
5. 重复以上步骤，修改所有需要的样式

#### 保存模板文件
修改完成后，直接保存模板文件即可。

### 3. 列出所有可用模板

查看所有已配置的 Word 模板：

```bash
python scripts/prd_to_word.py list-templates
```

**输出示例**：
```
可用的 Word 模板（共 2 个）:

1. default-reference.docx
2. company-standard.docx
```

### 4. 转换 PRD 到 Word

#### 基本用法（不使用模板）
```bash
python scripts/prd_to_word.py convert --input ./prd-archive/会议纪要助手.md
```

**输出示例**：
```
正在转换: 会议纪要助手.md
  输出文件: ./prd-archive/会议纪要助手.docx
  执行命令: pandoc ./prd-archive/会议纪要助手.md -o ./prd-archive/会议纪要助手.docx
✓ 转换成功: ./prd-archive/会议纪要助手.docx
```

#### 使用自定义模板
```bash
python scripts/prd_to_word.py convert \
  --input ./prd-archive/会议纪要助手.md \
  --template default-reference.docx
```

**输出示例**：
```
正在转换: 会议纪要助手.md
  使用模板: default-reference.docx
  输出文件: ./prd-archive/会议纪要助手.docx
  执行命令: pandoc ./prd-archive/会议纪要助手.md -o ./prd-archive/会议纪要助手.docx --reference-doc ./prd-archive/templates/default-reference.docx
✓ 转换成功: ./prd-archive/会议纪要助手.docx
```

#### 指定输出文件
```bash
python scripts/prd_to_word.py convert \
  --input ./prd-archive/会议纪要助手.md \
  --output ./prd-archive/会议纪要助手-v2.docx \
  --template default-reference.docx
```

#### 使用额外的 Pandoc 参数
```bash
python scripts/prd_to_word.py convert \
  --input ./prd-archive/会议纪要助手.md \
  --template default-reference.docx \
  --extra-args --toc --toc-depth=3
```

---

## 在 Skill 工作流中的应用

### 使用场景

在步骤 6（需求说明书生成）完成后，用户可以主动发起 PRD 转 Word 的请求：

**用户输入**：
```
帮我把这个 PRD 转换成 Word 文档，使用公司标准模板，要求：
- 标题 1：黑体，小二，黑色，居中
- 标题 2：黑体，三号，黑色，左对齐
- 正文：宋体，小四，黑色，1.5 倍行距
```

**智能体处理流程**：

1. **检查 Pandoc 安装**
   ```bash
   python scripts/prd_to_word.py check
   ```

2. **检查是否有合适的模板**
   ```bash
   python scripts/prd_to_word.py list-templates
   ```

3. **如果已有模板**：
   - 使用模板直接转换
   ```bash
   python scripts/prd_to_word.py convert \
     --input ./prd-archive/会议纪要助手.md \
     --template company-standard.docx
   ```

4. **如果没有合适的模板**：
   - 导出默认模板
   ```bash
   python scripts/prd_to_word.py export-template
   ```
   - 指导用户修改模板样式
   - 使用修改后的模板转换

---

## 常见样式配置示例

### 示例 1：公司标准文档样式

**配置要求**：
- 标题 1：黑体，小二（22pt），黑色，居中，段后 12pt
- 标题 2：黑体，三号（16pt），黑色，左对齐，段后 10pt
- 标题 3：黑体，四号（14pt），黑色，左对齐，段后 8pt
- 正文：宋体，小四（12pt），黑色，左对齐，首行缩进 2 字符，1.5 倍行距
- 表格：黑色边框，白色背景，单元格内边距 5pt

**操作步骤**：
1. 导出默认模板
2. 按"修改样式"部分说明修改各样式
3. 保存为 `company-standard.docx`

### 示例 2：技术文档样式

**配置要求**：
- 标题 1：Arial，18pt，蓝色（#0000FF），左对齐
- 标题 2：Arial，16pt，深蓝色（#00008B），左对齐
- 标题 3：Arial，14pt，深灰色（#333333），左对齐
- 正文：Times New Roman，12pt，黑色，左对齐，1.2 倍行距
- 代码块：Consolas，10pt，黑色，灰色背景（#F5F5F5），等宽字体

### 示例 3：简约文档样式

**配置要求**：
- 标题 1：微软雅黑，20pt，黑色，居中，加粗
- 标题 2：微软雅黑，16pt，黑色，左对齐，加粗
- 标题 3：微软雅黑，14pt，黑色，左对齐，加粗
- 正文：微软雅黑，12pt，黑色，左对齐，1.0 倍行距
- 表格：浅灰色边框，白色背景

---

## 常见问题

### Q1: 转换后的 Word 文档样式不对

**A**: 检查以下几点：
1. 确认是否正确指定了模板文件：`--template <模板文件名>`
2. 确认模板文件中的样式名称是否正确（如"标题 1"、"正文"等）
3. 确认 Markdown 文档中的语法是否正确（如 `#` 表示一级标题，`##` 表示二级标题等）
4. 尝试重新导出默认模板并重新配置样式

### Q2: 如何批量转换多个 PRD 文件？

**A**: 可以使用 shell 脚本批量转换：

```bash
# Linux/macOS
for file in ./prd-archive/*.md; do
  python scripts/prd_to_word.py convert \
    --input "$file" \
    --template company-standard.docx
done

# Windows PowerShell
Get-ChildItem ./prd-archive/*.md | ForEach-Object {
  python scripts/prd_to_word.py convert `
    --input $_.FullName `
    --template company-standard.docx
}
```

### Q3: 如何在模板中添加新的样式？

**A**:
1. 用 Word 打开模板文件
2. 在"样式"面板中点击"新建样式"
3. 设置新样式的格式
4. 保存模板文件
5. 在 Markdown 中使用特定的 HTML 或 Pandoc 扩展语法引用该样式

### Q4: 转换后的表格样式不对

**A**:
Pandoc 使用名为"Table"的样式来控制表格样式。确保在模板中：
1. 创建一个示例表格
2. 选中表格，在"表格工具" → "设计"中选择表格样式
3. 右键点击表格样式，选择"修改表格样式"
4. 修改边框、背景色等属性
5. 保存模板文件

### Q5: 如何处理中文字体？

**A**:
在配置样式时，确保选择支持中文的字体，如：
- 宋体（SimSun）
- 黑体（SimHei）
- 微软雅黑（Microsoft YaHei）
- 楷体（KaiTi）

如果 Word 提示字体不可用，说明系统中未安装该字体，需要先安装字体。

---

## 总结

PRD 转 Word 工具提供了完整的 Markdown 到 Word 的转换功能，支持：
- 检查 Pandoc 安装
- 导出和自定义 Word 模板
- 列出所有可用模板
- 转换 Markdown 到 Word
- 支持自定义样式（字体、字号、颜色、间距等）

通过这个工具，你可以：
1. 导出默认模板
2. 根据公司标准配置样式
3. 批量转换 PRD 为 Word 文档
4. 确保所有文档格式统一一致

**关键优势**：
- 一次配置，永久使用
- 批量转换能力
- 完全控制所有样式
- 与 Skill 工作流无缝集成
