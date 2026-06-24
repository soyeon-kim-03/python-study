"""
print와 return의 차이
def print_square():
    print(x*x)


def get_square(x):
    return x * x

print_squre(3)
-> 9가 출력

get_square(3)
-> 9로 대체되나 출력되지는 않는다

print(get_square(3)
-> 9출력

print(print_square(3))
-> 9 출력, return 값이 업으므로 none으로 대체 되어 none 출력
"""


def first():
    message = "코드잇"
    return message


def second():
    message = "codeit"
    print(message)


def third():
    message = None
    print(message)


# 테스트 코드
print(first())
second()
print(third())