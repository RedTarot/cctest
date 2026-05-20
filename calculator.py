"""
一个简单的命令行计算器
支持：加法(add)、减法(subtract)、乘法(multiply)、除法(divide)
"""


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


def main():
    print("=" * 30)
    print("  简易计算器")
    print("=" * 30)
    print("操作: +  -  *  /")
    print("输入 'q' 退出")
    print("-" * 30)

    while True:
        expr = input("请输入算式 (如 3+5): ").strip()
        if expr.lower() == 'q':
            print("再见！")
            break
        if not expr:
            continue

        for op, func in [('+', add), ('-', subtract), ('*', multiply), ('/', divide)]:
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
                except ZeroDivisionError:
                    print("错误: 除数不能为0")
                break
        else:
            print("错误: 不支持的运算，请使用 + - * /")


if __name__ == "__main__":
    main()
