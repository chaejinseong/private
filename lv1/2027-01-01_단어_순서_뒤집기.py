"""
[Lv1] 단어 순서 뒤집기
문제: 문장의 단어 순서를 거꾸로 바꾼다. 단어 사이 공백이 여러 개여도 하나로 본다.
접근: split()은 공백 여러 개를 알아서 나눠 준다. 거꾸로 돌려 공백 하나로 이어 붙인다.
시간복잡도: O(n)
"""


def reverse_words(s):
    words = s.split()
    return " ".join(words[::-1])


if __name__ == "__main__":
    assert reverse_words("the sky is blue") == "blue is sky the"
    assert reverse_words("  hello   world  ") == "world hello"
    assert reverse_words("") == ""
    print("통과")
