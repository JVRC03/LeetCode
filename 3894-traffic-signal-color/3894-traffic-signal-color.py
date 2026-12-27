class Solution:
    def trafficSignal(self, n: int) -> str:
        if n == 0:
            return "Green"

        if n == 30:
            return "Orange"

        if 30 < n <= 90:
            return "Red"

        return "Invalid"
        