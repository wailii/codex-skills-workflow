#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PRD 管理脚本
用于管理产品需求文档（PRD）的存储、查询、更新和新建
"""

import os
import json
import argparse
from datetime import datetime
from pathlib import Path


class PRDManager:
    """PRD 管理器"""

    def __init__(self, prd_dir: str = "./prd-archive"):
        """
        初始化 PRD 管理器

        Args:
            prd_dir: PRD 存储目录路径
        """
        self.prd_dir = Path(prd_dir)
        self.index_file = self.prd_dir / "index.json"
        self._ensure_prd_dir()
        self._load_index()

    def _ensure_prd_dir(self):
        """确保 PRD 存储目录存在"""
        self.prd_dir.mkdir(parents=True, exist_ok=True)

    def _load_index(self):
        """加载 PRD 索引"""
        if self.index_file.exists():
            with open(self.index_file, 'r', encoding='utf-8') as f:
                self.index = json.load(f)
        else:
            self.index = {
                "projects": {},  # 项目名 -> PRD 信息
                "last_updated": None
            }
            self._save_index()

    def _save_index(self):
        """保存 PRD 索引"""
        self.index["last_updated"] = datetime.now().isoformat()
        with open(self.index_file, 'w', encoding='utf-8') as f:
            json.dump(self.index, f, ensure_ascii=False, indent=2)

    def find_prd(self, project_name: str = None, tags: list = None) -> dict:
        """
        查找 PRD

        Args:
            project_name: 项目名称（可选）
            tags: 标签列表（可选）

        Returns:
            找到的 PRD 信息，如果未找到返回 None
        """
        # 优先按项目名称查找
        if project_name:
            if project_name in self.index["projects"]:
                prd_info = self.index["projects"][project_name]
                prd_file = self.prd_dir / prd_info["filename"]
                if prd_file.exists():
                    with open(prd_file, 'r', encoding='utf-8') as f:
                        return {
                            "info": prd_info,
                            "content": f.read(),
                            "file_path": str(prd_file)
                        }

        # 按标签查找
        if tags:
            for prd_name, prd_info in self.index["projects"].items():
                prd_tags = prd_info.get("tags", [])
                if any(tag in prd_tags for tag in tags):
                    prd_file = self.prd_dir / prd_info["filename"]
                    if prd_file.exists():
                        with open(prd_file, 'r', encoding='utf-8') as f:
                            return {
                                "info": prd_info,
                                "content": f.read(),
                                "file_path": str(prd_file)
                            }

        return None

    def create_prd(self, project_name: str, content: str, tags: list = None,
                   description: str = None, overwrite: bool = False) -> dict:
        """
        创建或更新 PRD

        Args:
            project_name: 项目名称
            content: PRD 内容（Markdown 格式）
            tags: 标签列表（可选）
            description: 项目描述（可选）
            overwrite: 是否覆盖现有 PRD

        Returns:
            创建/更新的 PRD 信息
        """
        # 检查是否已存在
        if project_name in self.index["projects"] and not overwrite:
            raise ValueError(f"PRD '{project_name}' 已存在，如需覆盖请使用 --overwrite 参数")

        # 生成文件名
        filename = f"{project_name}.md"
        prd_file = self.prd_dir / filename

        # 写入 PRD 内容
        with open(prd_file, 'w', encoding='utf-8') as f:
            f.write(content)

        # 更新索引
        self.index["projects"][project_name] = {
            "filename": filename,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "tags": tags or [],
            "description": description or ""
        }
        self._save_index()

        return {
            "project_name": project_name,
            "file_path": str(prd_file),
            "info": self.index["projects"][project_name]
        }

    def update_prd(self, project_name: str, content: str, tags: list = None,
                   description: str = None) -> dict:
        """
        更新现有 PRD

        Args:
            project_name: 项目名称
            content: 新的 PRD 内容（Markdown 格式）
            tags: 标签列表（可选，为 None 则不更新）
            description: 项目描述（可选，为 None 则不更新）

        Returns:
            更新后的 PRD 信息
        """
        if project_name not in self.index["projects"]:
            raise ValueError(f"PRD '{project_name}' 不存在，请先创建")

        prd_info = self.index["projects"][project_name]
        prd_file = self.prd_dir / prd_info["filename"]

        # 写入新内容
        with open(prd_file, 'w', encoding='utf-8') as f:
            f.write(content)

        # 更新索引
        if tags is not None:
            prd_info["tags"] = tags
        if description is not None:
            prd_info["description"] = description
        prd_info["updated_at"] = datetime.now().isoformat()
        self._save_index()

        return {
            "project_name": project_name,
            "file_path": str(prd_file),
            "info": prd_info
        }

    def list_prds(self) -> list:
        """
        列出所有 PRD

        Returns:
            PRD 信息列表
        """
        prd_list = []
        for prd_name, prd_info in self.index["projects"].items():
            prd_list.append({
                "project_name": prd_name,
                "description": prd_info.get("description", ""),
                "tags": prd_info.get("tags", []),
                "created_at": prd_info.get("created_at", ""),
                "updated_at": prd_info.get("updated_at", ""),
                "file_path": str(self.prd_dir / prd_info["filename"])
            })
        return prd_list


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="PRD 管理工具")
    parser.add_argument("--prd-dir", default="./prd-archive",
                        help="PRD 存储目录（默认: ./prd-archive）")

    subparsers = parser.add_subparsers(dest="command", help="子命令")

    # find 命令
    find_parser = subparsers.add_parser("find", help="查找 PRD")
    find_parser.add_argument("--project-name", help="项目名称")
    find_parser.add_argument("--tags", nargs="+", help="标签列表")

    # create 命令
    create_parser = subparsers.add_parser("create", help="创建 PRD")
    create_parser.add_argument("--project-name", required=True, help="项目名称")
    create_parser.add_argument("--content", required=True, help="PRD 内容")
    create_parser.add_argument("--tags", nargs="+", help="标签列表")
    create_parser.add_argument("--description", help="项目描述")
    create_parser.add_argument("--overwrite", action="store_true",
                               help="覆盖已存在的 PRD")

    # update 命令
    update_parser = subparsers.add_parser("update", help="更新 PRD")
    update_parser.add_argument("--project-name", required=True, help="项目名称")
    update_parser.add_argument("--content", required=True, help="新的 PRD 内容")
    update_parser.add_argument("--tags", nargs="+", help="标签列表")
    update_parser.add_argument("--description", help="项目描述")

    # list 命令
    list_parser = subparsers.add_parser("list", help="列出所有 PRD")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    manager = PRDManager(args.prd_dir)

    if args.command == "find":
        prd = manager.find_prd(project_name=args.project_name, tags=args.tags)
        if prd:
            print(f"找到 PRD: {prd['info']['description'] or prd['info']['filename']}")
            print(f"文件路径: {prd['file_path']}")
            print(f"标签: {', '.join(prd['info']['tags'])}")
            print(f"更新时间: {prd['info']['updated_at']}")
            print("\n" + "="*50 + "\n")
            print(prd['content'])
        else:
            print("未找到匹配的 PRD")
            return 1

    elif args.command == "create":
        result = manager.create_prd(
            project_name=args.project_name,
            content=args.content,
            tags=args.tags,
            description=args.description,
            overwrite=args.overwrite
        )
        print(f"PRD 已创建: {result['file_path']}")

    elif args.command == "update":
        result = manager.update_prd(
            project_name=args.project_name,
            content=args.content,
            tags=args.tags,
            description=args.description
        )
        print(f"PRD 已更新: {result['file_path']}")

    elif args.command == "list":
        prds = manager.list_prds()
        print(f"共有 {len(prds)} 个 PRD:\n")
        for prd in prds:
            print(f"项目名称: {prd['project_name']}")
            print(f"描述: {prd['description'] or '无'}")
            print(f"标签: {', '.join(prd['tags'])}")
            print(f"文件路径: {prd['file_path']}")
            print(f"创建时间: {prd['created_at']}")
            print(f"更新时间: {prd['updated_at']}")
            print("-" * 50)

    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
