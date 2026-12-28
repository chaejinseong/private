"""
[Lv2] 올바른 괄호 (스택)
문제: (), [], {} 로 이루어진 문자열이 올바르게 열리고 닫혔는지 판별한다.
접근: 여는 괄호는 스택에 넣고, 닫는 괄호가 오면 스택 맨 위와 짝이 맞는지 본다.
      끝났을 때 스택이 비어 있어야 한다.
시간복잡도: O(n)
"""

PAIR = {")": "(", "]": "[", "}": "{"}


def is_valid(s):
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in PAIR:
            if not stack or stack.pop() != PAIR[ch]:
                return False
    return not stack


if __name__ == "__main__":
    assert is_valid("([]{})")
    assert is_valid("")
    assert not is_valid("([)]")
    assert not is_valid("((")
    assert not is_valid("())")
    print("통과")
