"""
def my_function():
    x = 3
    print(x)


my_function()
print(x)
## 출력 결과 오류 NameError: name 'x' is not defined
"""


"""
함수 내에서 정의한 변수는 로컬 변수
함수 밖에서는 유효하지 않다
"""

x = 2 # 글로벌 변수: 함수 밖에서 정의한 변수(모든 곳에서 사용 가능)

def my_function():
    print(x)


my_function()
print(x)
"""
출력 
2
2
"""

x = 2

def my_function():
    x = 3
    print(x)

my_function()
print(x)

"""
출력
3
2
"""


def square(x):
    return x * x

print(square(3))

# 파라미터 x 도 로컬 변수라고 할 수 있다.