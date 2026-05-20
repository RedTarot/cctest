"""
一个简单的命令行计算器
支持：加(+)、减(-)、乘(*)、除(/)、乘方(**)、取模(%)、开方(sqrt)
"""

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为0")
    return a / b


def power(a, b):
    return a ** b


def modulo(a, b):
    if b == 0:
        raise ValueError("除数不能为0")
    return a % b


def sqrt(a):
    if a < 0:
        raise ValueError("不能对负数开方")
    return math.sqrt(a)


def main():
    print("=" * 30)
    print("  简易计算器 v2.0")
    print("=" * 30)
    print("操作: +  -  *  /  **  %  sqrt")
    print("输入 'q' 退出")
    print("例: 3+5, 2**8, sqrt 16")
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
