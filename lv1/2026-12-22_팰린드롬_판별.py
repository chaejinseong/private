"""
[Lv1] 팰린드롬 판별
문제: 문자열이 앞뒤로 읽어도 같은지 판별한다. 대소문자와 공백, 문장부호는 무시한다.
접근: 글자와 숫자만 소문자로 남긴 뒤, 양 끝에서 가운데로 오며 비교한다.
시간복잡도: O(n)
"""


def is_palindrome(s):
    t = [ch.lower() for ch in s if ch.isalnum()]
    i, j = 0, len(t) - 1
    while i < j:
        if t[i] != t[j]:
            return False
        i += 1
        j -= 1
    return True


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("기러기")
    assert not is_palindrome("hello")
    assert is_palindrome("")
    print("통과")
