
class Solution:
    def minEatingSpeed(self, piles, h):

        def calculateHours(speed):
            hours = 0

            for i in range(len(piles)):
                hours += piles[i] // speed

                if piles[i] % speed != 0:
                    hours += 1

            return hours

        low = 1
        high = max(piles)
        res = 0

        while low <= high:

            mid = (low + high) // 2

            if calculateHours(mid) <= h:
                high = mid - 1
            else:
                low = mid + 1

        return low
