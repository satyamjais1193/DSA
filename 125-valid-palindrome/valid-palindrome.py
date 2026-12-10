class Solution:
    def isPalindrome(self, s: str) -> bool:
        # rev = ''.join(s.split(" "))
        s = s.lower()
        word = ''
        for ch in s:
            if ch.isalpha() or ch.isdigit():
                word += ch
        # print(rev)
        print(word)
        rev = word[::-1]
        print(rev)
        return rev == word