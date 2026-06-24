def myself(name, age, nationality="한국"):
    print(f"내 이름은 {name}")
    print(f"나이는 {age}살")
    print(f"국적은 {nationality}")


myself("코드잇", 1, "미국")  # 옵셔널 파라미터에 값을 제공하는 경우
print()
myself("코드잇", 1)  # 옵셔널 파라미터에 값을 제공하지 않는 경우

"""
옵셔널 파라미터를 중간에 넣는 경우 오류 발생

def myself(name, nationality="한국", age):
    print(f"내 이름은 {name}")
    print(f"나이는 {age}살")
    print(f"국적은 {nationality}")


myself("코드잇", 1)  # 기본값이 설정된 파라미터를 바꾸지 않을 때
print()
myself("코드잇", "미국", 1)  # 기본값이 설정된 파라미터를 바꾸었을 때
"""