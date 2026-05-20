"""计算工具函数"""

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


def logarithm(a, base=10):
    if a <= 0:
        raise ValueError("对数真数必须大于0")
    if base <= 0 or base == 1:
        raise ValueError("对数底数必须大于0且不等于1")
    return math.log(a, base)
