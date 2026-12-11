class Solution:
    def toggleLightBulbs(self, arr: list[int]) -> list[int]:
        dic = {}

        for i in range(len(arr)):
            if arr[i] not in dic:
                dic[arr[i]] = 1
            else:
                dic[arr[i]] += 1

        jvrc = []

        for i in dic:
            if dic[i]%2 == 1:
                jvrc.append(i)

        jvrc.sort()

        return jvrc
        