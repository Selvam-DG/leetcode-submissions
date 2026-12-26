class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = dict()

        for bulb in bulbs:
            count[bulb] = 1 + count.get(bulb, 0)
        
        result = []

        for bulb, cnt in count.items():
            if cnt % 2 == 1:
                result.append(bulb)
        result.sort()
        return result