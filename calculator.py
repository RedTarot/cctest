"""
一个简单的命令行计算器
支持：加(+)、减(-)、乘(*)、除(/)、乘方(**)、取模(%)、开方(sqrt)、对数(log)
"""

from math_ops import add, subtract, multiply, divide, power, modulo, sqrt, logarithm


def main():
    history = []
    memory = 0

    print("=" * 30)
    print("  简易计算器 v2.0")
    print("=" * 30)
    print("操作: +  -  *  /  **  %  sqrt  log")
    print("命令: history  clear  M+  MR  MC  q(退出)")
    print("例: 3+5, 2**8, sqrt 16, log 100")
    print("-" * 30)

    while True:
        expr = input("请输入算式: ").strip()
        if expr.lower() == 'q':
            print("再见！")
            break
        if not expr:
            continue

        if expr.lower() == 'history':
            if history:
                print("计算历史:")
                for i, entry in enumerate(history, 1):
                    print(f"  {i}. {entry}")
            else:
                print("(暂无历史记录)")
            continue

        if expr.lower() == 'clear':
            history.clear()
            print("历史记录已清空")
            continue

        # 记忆功能
        if expr.upper() == 'M+':
            if history:
                memory = history[-1].split(" = ")[-1]
                try:
                    memory = float(memory)
                except ValueError:
                    pass
            print(f"已存储: {memory}")
            continue

        if expr.upper() == 'MR':
            print(f"记忆值: {memory}")
            continue

        if expr.upper() == 'MC':
            memory = 0
            print("记忆已清零")
            continue

        # 处理 sqrt（单目运算）
        if expr.lower().startswith("sqrt"):
            try:
                a = float(expr[4:].strip())
                result = sqrt(a)
                if result == int(result):
                    result = int(result)
                record = f"sqrt({a}) = {result}"
                print(f"结果: {result}")
                history.append(record)
            except ValueError as e:
                print(f"错误: {e}")
            continue

        # 处理 log（单目运算）
        if expr.lower().startswith("log"):
            try:
                parts = expr[3:].strip().split()
                a = float(parts[0])
                base = float(parts[1]) if len(parts) > 1 else 10
                result = logarithm(a, base)
                if result == int(result):
                    result = int(result)
                record = f"log{a}"
                if base != 10:
                    record = f"log{a}(base={base})"
                record += f" = {result}"
                print(f"结果: {result}")
                history.append(record)
            except (ValueError, IndexError) as e:
                print(f"错误: {e}")
            continue

        # 处理双目运算
        ops = [('**', power), ('%', modulo), ('*', multiply),
               ('/', divide), ('+', add), ('-', subtract)]
        for op, func in ops:
            if op in expr:
                try:
                    left, right = expr.split(op, 1)
                    a, b = float(left.strip()), float(right.strip())
                    result = func(a, b)
                    if result == int(result):
                        result = int(result)
                    record = f"{a} {op} {b} = {result}"
                    print(f"结果: {result}")
                    history.append(record)
                except ValueError as e:
                    print(f"错误: {e}")
                break
        else:
            print("错误: 不支持的运算，支持 + - * / ** % sqrt log")


if __name__ == "__main__":
    main()
