class Solution:
    def candyDistribution(self, a: int, b: int) -> int:
        jvrc = 0

        while a > 4 and b > 8:
            jvrc += 5
            a -= 4
            b -= 8
        
        while True:
            if a >= 4:
                a -= 4
                if b + 1 <= 8:
                    return jvrc
                jvrc += 5
                b -= 8
            else:
                rem = 12 - a
                a = 0

                if b + 1 <= rem:
                    return jvrc
                
                b -= rem
                jvrc += 5
        


        