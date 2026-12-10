class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        word= "".join(s)
        rev = word[ :  : -1]
        # s = rev.split('')
        s[:] = list(rev)

        # s =
        