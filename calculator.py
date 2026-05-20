"""
一个简单的命令行计算器
支持：加(+)、减(-)、乘(*)、除(/)、乘方(**)、取模(%)、开方(sqrt)、对数(log)
"""

from math_ops import add, subtract, multiply, divide, power, modulo, sqrt, logarithm


def main():
    print("=" * 30)
    print("  简易计算器 v2.0")
    print("=" * 30)
    print("操作: +  -  *  /  **  %  sqrt  log")
    print("输入 'q' 退出")
    print("例: 3+5, 2**8, sqrt 16, log 100")
    print("-" * 30)

    while True:
        expr = input("请输入算式: ").strip()
        if expr.lower() == 'q':
            print("再见！")
            break
        if not expr:
            continue

        # 处理 sqrt（单目运算）
        if expr.lower().startswith("sqrt"):
            try:
                a = float(expr[4:].strip())
                result = sqrt(a)
                if result == int(result):
                    result = int(result)
                print(f"结果: {result}")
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
                print(f"结果: {result}")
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
                    print(f"结果: {result}")
                except ValueError as e:
                    print(f"错误: {e}")
                break
        else:
            print("错误: 不支持的运算，请使用 + - * / ** % sqrt")


if __name__ == "__main__":
    main()
