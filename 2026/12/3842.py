class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lights = set()

        for bulb in bulbs:
            if bulb in lights:
                # keyerror safe method
                lights.discard(bulb)
            else:
                lights.add(bulb)

        return [i for i in range(1, 101) if i in lights]
