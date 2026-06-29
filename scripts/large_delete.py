#!/usr/bin/env python3
"""
Large Editor - 大规模代码删除工具
处理超过Trae Edit工具限制的大型文件删除操作
"""

import sys
import os
import shutil
import argparse
from pathlib import Path
from typing import List, Tuple, Optional
import chardet


class LargeEditor:
    """大规模文件编辑器"""
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.backup_path: Optional[Path] = None
        self.encoding: Optional[str] = None
        self.original_lines: List[str] = []
        
    def detect_encoding(self) -> str:
        """自动检测文件编码"""
        try:
            with open(self.file_path, 'rb') as f:
                raw_data = f.read(10000)  # 读取前10000字节用于检测编码
                result = chardet.detect(raw_data)
                encoding = result['encoding']
                
                # 验证编码是否有效
                try:
                    with open(self.file_path, 'r', encoding=encoding) as f:
                        f.read(100)
                    return encoding
                except:
                    # 如果检测失败，尝试常见编码
                    for enc in ['utf-8', 'gbk', 'gb2312', 'utf-16', 'latin1']:
                        try:
                            with open(self.file_path, 'r', encoding=enc) as f:
                                f.read(100)
                            return enc
                        except:
                            continue
                    return 'utf-8'  # 默认使用utf-8
        except Exception as e:
            print(f"编码检测失败: {e}", file=sys.stderr)
            return 'utf-8'
    
    def create_backup(self) -> bool:
        """创建备份文件"""
        try:
            timestamp = str(int(time.time()))
            self.backup_path = self.file_path.with_suffix(f'.{timestamp}.bak')
            shutil.copy2(self.file_path, self.backup_path)
            print(f"✓ 已创建备份文件: {self.backup_path}")
            return True
        except Exception as e:
            print(f"✗ 创建备份失败: {e}", file=sys.stderr)
            return False
    
    def read_file(self, chunk_size: int = 10000) -> bool:
        """读取文件内容（支持大文件分段读取）"""
        try:
            self.encoding = self.detect_encoding()
            print(f"✓ 检测到文件编码: {self.encoding}")
            
            self.original_lines = []
            with open(self.file_path, 'r', encoding=self.encoding) as f:
                line_count = 0
                while True:
                    chunk = list(f.readlines(chunk_size))
                    if not chunk:
                        break
                    self.original_lines.extend(chunk)
                    line_count += len(chunk)
                    print(f"  已读取 {line_count} 行...", end='\r')
            
            print(f"\n✓ 文件读取完成，共 {len(self.original_lines)} 行")
            return True
        except Exception as e:
            print(f"✗ 文件读取失败: {e}", file=sys.stderr)
            return False
    
    def delete_lines(self, start_line: int, end_line: int) -> Tuple[bool, str]:
        """删除指定行范围
        
        Args:
            start_line: 起始行号（从1开始）
            end_line: 结束行号（包含）
        
        Returns:
            (成功标志, 消息)
        """
        total_lines = len(self.original_lines)
        
        # 参数验证
        if start_line < 1 or end_line > total_lines or start_line > end_line:
            return False, f"无效的行范围: {start_line}-{end_line} (文件共 {total_lines} 行)"
        
        lines_to_delete = end_line - start_line + 1
        print(f"\n删除操作:")
        print(f"  文件: {self.file_path.name}")
        print(f"  行范围: {start_line}-{end_line}")
        print(f"  删除行数: {lines_to_delete}")
        print(f"  剩余行数: {total_lines - lines_to_delete}")
        
        # 显示待删除内容的预览
        preview_start = max(0, start_line - 3)
        preview_end = min(total_lines, end_line + 3)
        print(f"\n预览 (行 {preview_start+1} 到 {preview_end}):")
        for i in range(preview_start, preview_end):
            if start_line - 1 <= i <= end_line - 1:
                print(f">>> {i+1:6d} | {self.original_lines[i]}", end='')
            else:
                print(f"    {i+1:6d} | {self.original_lines[i]}", end='')
        
        # 执行删除
        del self.original_lines[start_line - 1:end_line]
        
        return True, f"已删除 {lines_to_delete} 行"
    
    def delete_pattern(self, pattern: str, start_line: int = None, end_line: int = None) -> Tuple[bool, str]:
        """删除匹配模式的所有行
        
        Args:
            pattern: 正则表达式模式
            start_line: 起始行（可选）
            end_line: 结束行（可选）
        
        Returns:
            (成功标志, 消息)
        """
        import re
        
        try:
            regex = re.compile(pattern)
        except re.error as e:
            return False, f"无效的正则表达式: {e}"
        
        total_lines = len(self.original_lines)
        search_start = (start_line - 1) if start_line else 0
        search_end = end_line if end_line else total_lines
        
        print(f"\n模式删除操作:")
        print(f"  文件: {self.file_path.name}")
        print(f"  模式: {pattern}")
        print(f"  搜索范围: {search_start + 1}-{search_end}")
        
        # 找出匹配的行
        lines_to_delete = []
        for i in range(search_start, min(search_end, total_lines)):
            if regex.search(self.original_lines[i]):
                lines_to_delete.append(i)
        
        if not lines_to_delete:
            return True, "未找到匹配的行"
        
        print(f"  找到 {len(lines_to_delete)} 行匹配")
        
        # 显示部分匹配行
        print("\n匹配行预览 (最多显示10行):")
        for idx in lines_to_delete[:10]:
            print(f">>> {idx+1:6d} | {self.original_lines[idx]}", end='')
        
        # 从后往前删除（避免索引变化）
        for idx in reversed(lines_to_delete):
            del self.original_lines[idx]
        
        return True, f"已删除 {len(lines_to_delete)} 行匹配模式"
    
    def write_file(self) -> bool:
        """写入修改后的文件"""
        try:
            with open(self.file_path, 'w', encoding=self.encoding, newline='') as f:
                f.writelines(self.original_lines)
            
            print(f"\n✓ 文件已成功写入")
            print(f"  原始行数: {len(self.original_lines) + (len(self.original_lines) - len(self.original_lines))}")
            print(f"  当前行数: {len(self.original_lines)}")
            return True
        except Exception as e:
            print(f"✗ 文件写入失败: {e}", file=sys.stderr)
            return False
    
    def rollback(self) -> bool:
        """回滚到备份版本"""
        if not self.backup_path or not self.backup_path.exists():
            print("✗ 未找到备份文件", file=sys.stderr)
            return False
        
        try:
            shutil.copy2(self.backup_path, self.file_path)
            print(f"✓ 已回滚到备份版本: {self.backup_path}")
            return True
        except Exception as e:
            print(f"✗ 回滚失败: {e}", file=sys.stderr)
            return False
    
    def cleanup_backup(self):
        """清理备份文件"""
        if self.backup_path and self.backup_path.exists():
            try:
                os.remove(self.backup_path)
                print(f"✓ 已清理备份文件: {self.backup_path}")
            except Exception as e:
                print(f"✗ 清理备份失败: {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(
        description='大规模代码删除工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  # 删除第50到600行
  python large_delete.py file.txt --lines 50 600
  
  # 删除匹配模式的所有行
  python large_delete.py file.txt --pattern "console\\.log.*"
  
  # 删除指定范围内的匹配行
  python large_delete.py file.txt --pattern "// TODO.*" --start 100 --end 1000
  
  # 无备份删除（危险操作）
  python large_delete.py file.txt --lines 1 100 --no-backup
        """
    )
    
    parser.add_argument('file', help='要编辑的文件路径')
    parser.add_argument('--lines', nargs=2, type=int, metavar=('START', 'END'),
                       help='删除指定行范围（从1开始）')
    parser.add_argument('--pattern', help='删除匹配正则表达式的行')
    parser.add_argument('--start', type=int, help='模式匹配的起始行（可选）')
    parser.add_argument('--end', type=int, help='模式匹配的结束行（可选）')
    parser.add_argument('--no-backup', action='store_true', help='不创建备份文件（危险）')
    parser.add_argument('--rollback', help='回滚到指定的备份文件')
    
    args = parser.parse_args()
    
    # 回滚操作
    if args.rollback:
        editor = LargeEditor(args.file)
        editor.backup_path = Path(args.rollback)
        success = editor.rollback()
        sys.exit(0 if success else 1)
    
    # 验证参数
    if not args.lines and not args.pattern:
        parser.error("必须指定 --lines 或 --pattern")
    
    # 创建编辑器实例
    editor = LargeEditor(args.file)
    
    # 验证文件存在
    if not editor.file_path.exists():
        print(f"✗ 文件不存在: {editor.file_path}", file=sys.stderr)
        sys.exit(1)
    
    # 创建备份
    if not args.no_backup:
        if not editor.create_backup():
            sys.exit(1)
    
    # 读取文件
    if not editor.read_file():
        sys.exit(1)
    
    # 执行删除操作
    success = False
    message = ""
    
    if args.lines:
        success, message = editor.delete_lines(args.lines[0], args.lines[1])
    elif args.pattern:
        success, message = editor.delete_pattern(args.pattern, args.start, args.end)
    
    print(f"\n{message}")
    
    if not success:
        print("✗ 操作失败", file=sys.stderr)
        sys.exit(1)
    
    # 写入文件
    if not editor.write_file():
        print("✗ 文件写入失败，尝试回滚...", file=sys.stderr)
        editor.rollback()
        sys.exit(1)
    
    print("\n✓ 操作成功完成")
    
    # 询问是否保留备份
    if not args.no_backup and editor.backup_path:
        try:
            response = input("\n是否保留备份文件? (y/N): ").strip().lower()
            if response != 'y':
                editor.cleanup_backup()
        except KeyboardInterrupt:
            print("\n备份文件已保留")


if __name__ == '__main__':
    import time  # 导入time模块用于备份文件命名
    main()