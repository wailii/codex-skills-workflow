#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PRD 转 Word 脚本
使用 Pandoc 将 Markdown 格式的 PRD 转换为 Word 文档，支持自定义样式模板
"""

import os
import sys
import argparse
import subprocess
from pathlib import Path


class PRDToWordConverter:
    """PRD 转 Word 转换器"""

    def __init__(self, prd_dir: str = "./prd-archive"):
        """
        初始化转换器

        Args:
            prd_dir: PRD 存储目录
        """
        self.prd_dir = Path(prd_dir)
        self.template_dir = self.prd_dir / "templates"

    def _check_pandoc(self):
        """检查 Pandoc 是否已安装"""
        try:
            result = subprocess.run(
                ["pandoc", "--version"],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                version_line = result.stdout.split('\n')[0]
                print(f"✓ Pandoc 已安装: {version_line}")
                return True
        except FileNotFoundError:
            pass
        except Exception as e:
            print(f"✗ 检查 Pandoc 时出错: {e}")

        print("✗ 未找到 Pandoc，请先安装 Pandoc")
        print("  Windows: 从 https://pandoc.org/installing.html 下载安装")
        print("  Linux: sudo apt-get install pandoc")
        print("  macOS: brew install pandoc")
        return False

    def _ensure_template_dir(self):
        """确保模板目录存在"""
        self.template_dir.mkdir(parents=True, exist_ok=True)

    def _export_default_template(self, template_name: str = "default-reference.docx"):
        """
        导出 Pandoc 的默认 Word 模板

        Args:
            template_name: 模板文件名
        """
        print(f"\n正在导出默认 Word 模板...")

        try:
            result = subprocess.run(
                ["pandoc", "--print-default-data-file", "reference.docx"],
                capture_output=True,
                timeout=30
            )

            if result.returncode == 0:
                template_path = self.template_dir / template_name
                with open(template_path, 'wb') as f:
                    f.write(result.stdout)

                print(f"✓ 默认模板已导出到: {template_path}")
                print(f"\n下一步:")
                print(f"  1. 用 Microsoft Word 打开模板文件")
                print(f"  2. 修改样式（标题、正文、表格等）")
                print(f"  3. 保存模板文件")
                print(f"  4. 使用以下命令转换 PRD:")
                print(f"     python scripts/prd_to_word.py convert --template {template_name} --input <prd-file>")
                return template_path
            else:
                print(f"✗ 导出模板失败: {result.stderr}")
                return None

        except Exception as e:
            print(f"✗ 导出模板时出错: {e}")
            return None

    def list_templates(self):
        """列出所有可用的模板"""
        self._ensure_template_dir()

        templates = list(self.template_dir.glob("*.docx"))

        if not templates:
            print(f"\n未找到任何模板文件")
            print(f"模板目录: {self.template_dir}")
            print(f"\n提示: 可以使用 'export-template' 命令导出默认模板")
            return []

        print(f"\n可用的 Word 模板（共 {len(templates)} 个）:\n")
        for i, template in enumerate(templates, 1):
            print(f"{i}. {template.name}")

        return templates

    def convert(self, input_file: str, output_file: str = None,
                 template: str = None, extra_args: list = None):
        """
        转换 Markdown 到 Word

        Args:
            input_file: 输入的 Markdown 文件路径
            output_file: 输出的 Word 文件路径（可选，默认在输入文件同目录）
            template: Word 模板文件名（可选，默认不使用模板）
            extra_args: 额外的 Pandoc 参数（可选）
        """
        # 检查输入文件
        input_path = Path(input_file)
        if not input_path.exists():
            print(f"✗ 输入文件不存在: {input_path}")
            return False

        print(f"\n正在转换: {input_path.name}")

        # 确定输出文件
        if output_file:
            output_path = Path(output_file)
        else:
            output_path = input_path.with_suffix('.docx')

        # 构建命令
        cmd = ["pandoc", str(input_path), "-o", str(output_path)]

        # 添加模板参数
        if template:
            template_path = self.template_dir / template
            if not template_path.exists():
                print(f"✗ 模板文件不存在: {template}")
                print(f"  可用模板: {[t.name for t in self.template_dir.glob('*.docx')]}")
                return False
            cmd.extend(["--reference-doc", str(template_path)])
            print(f"  使用模板: {template}")

        # 添加额外参数
        if extra_args:
            cmd.extend(extra_args)

        # 执行转换
        print(f"  输出文件: {output_path}")
        print(f"  执行命令: {' '.join(cmd)}")

        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60
            )

            if result.returncode == 0:
                print(f"✓ 转换成功: {output_path}")
                return True
            else:
                print(f"✗ 转换失败: {result.stderr}")
                return False

        except Exception as e:
            print(f"✗ 转换时出错: {e}")
            return False


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="PRD 转 Word 工具 - 使用 Pandoc 将 Markdown 转换为 Word 文档，支持自定义样式",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:

1. 检查 Pandoc 安装:
   python scripts/prd_to_word.py check

2. 导出默认 Word 模板:
   python scripts/prd_to_word.py export-template

3. 列出所有可用模板:
   python scripts/prd_to_word.py list-templates

4. 转换 PRD（不使用模板）:
   python scripts/prd_to_word.py convert --input ./prd-archive/会议纪要助手.md

5. 转换 PRD（使用自定义模板）:
   python scripts/prd_to_word.py convert \\
     --input ./prd-archive/会议纪要助手.md \\
     --template default-reference.docx

6. 转换 PRD（指定输出文件）:
   python scripts/prd_to_word.py convert \\
     --input ./prd-archive/会议纪要助手.md \\
     --output ./prd-archive/会议纪要助手.docx \\
     --template default-reference.docx
        """
    )

    parser.add_argument(
        "--prd-dir",
        default="./prd-archive",
        help="PRD 存储目录（默认: ./prd-archive）"
    )

    subparsers = parser.add_subparsers(dest="command", help="子命令")

    # check 命令
    check_parser = subparsers.add_parser("check", help="检查 Pandoc 是否已安装")

    # export-template 命令
    export_parser = subparsers.add_parser("export-template", help="导出 Pandoc 的默认 Word 模板")
    export_parser.add_argument(
        "--template-name",
        default="default-reference.docx",
        help="模板文件名（默认: default-reference.docx）"
    )

    # list-templates 命令
    list_parser = subparsers.add_parser("list-templates", help="列出所有可用的模板")

    # convert 命令
    convert_parser = subparsers.add_parser("convert", help="转换 Markdown 到 Word")
    convert_parser.add_argument("--input", required=True, help="输入的 Markdown 文件路径")
    convert_parser.add_argument("--output", help="输出的 Word 文件路径（可选）")
    convert_parser.add_argument("--template", help="Word 模板文件名（可选）")
    convert_parser.add_argument("--extra-args", nargs="+", help="额外的 Pandoc 参数（可选）")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    converter = PRDToWordConverter(args.prd_dir)

    if args.command == "check":
        if converter._check_pandoc():
            return 0
        else:
            return 1

    elif args.command == "export-template":
        if not converter._check_pandoc():
            return 1

        template_path = converter._export_default_template(args.template_name)
        if template_path:
            return 0
        else:
            return 1

    elif args.command == "list-templates":
        converter.list_templates()
        return 0

    elif args.command == "convert":
        if not converter._check_pandoc():
            return 1

        if converter.convert(
            input_file=args.input,
            output_file=args.output,
            template=args.template,
            extra_args=args.extra_args
        ):
            return 0
        else:
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
