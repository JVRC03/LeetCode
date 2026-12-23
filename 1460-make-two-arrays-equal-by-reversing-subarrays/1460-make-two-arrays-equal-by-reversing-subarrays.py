class Solution:
    def canBeEqual(self, a: list[int], b: list[int]) -> bool:
        a.sort()
        b.sort()

        return a == b

        