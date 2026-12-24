class Solution:
    def bulbSwitch(self, n: int) -> int:
        # TLE exceeded
        bulbState = [0] * n

        def toggleSwitch(step: int):
            for i in range(step - 1, n, step):
                bulbState[i] = 1 - bulbState[i]

        for i in range(1, n + 1):
            toggleSwitch(i)

        count = 0
        for i in range(n):
            if bulbState[i] == 1:
                count += 1

        return count
