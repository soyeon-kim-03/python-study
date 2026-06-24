x = -6
y = 3

x += 2
y -= 1

print(x + y)


def hello(name):
    print(f"안녕하세요. {name}입니다.")
    print("만나서 반갑습니다.")


print("함수 실행 전")
hello("영훈")
print("함수 실행 후")


def hello(name):
    print(f"안녕하세요. {name}입니다.")
    return "만나서 반갑습니다."


print(hello("영훈"))
