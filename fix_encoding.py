#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复输出文件编码问题
"""
import sys
import subprocess
import os

def fix_output_encoding():
    """修复输出文件编码"""
    try:
        # 设置环境变量
        env = os.environ.copy()
        env['PYTHONIOENCODING'] = 'utf-8'
        
        print("🔧 正在重新生成输出文件...")
        
        # 运行主程序并捕获输出
        result = subprocess.run([
            sys.executable, 'python_scripts/DT-LOS21.py'
        ], capture_output=True, text=True, encoding='utf-8', env=env)
        
        # 保存输出到文件
        with open('output_utf8_fixed.txt', 'w', encoding='utf-8') as f:
            f.write(result.stdout)
            if result.stderr:
                f.write('\n=== 错误信息 ===\n')
                f.write(result.stderr)
        
        print("✅ 已生成正确编码的输出文件: output_utf8_fixed.txt")
        
        # 显示文件前几行内容
        print("\n📄 文件内容预览:")
        with open('output_utf8_fixed.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()[:10]
            for i, line in enumerate(lines, 1):
                print(f"{i:2d}: {line.rstrip()}")
        
        print(f"\n📊 文件总行数: {len(lines)}")
        
    except Exception as e:
        print(f"❌ 修复过程中出现错误: {e}")

if __name__ == "__main__":
    fix_output_encoding()
