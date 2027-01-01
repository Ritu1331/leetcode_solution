class Solution(object):

    def hours_needed(self, piles, speed):
        hours = 0

        for bananas in piles:
            hours += bananas // speed

            if bananas % speed != 0:
                hours += 1

        return hours

    def minEatingSpeed(self, piles, h):

        low = 1
        high = max(piles)

        ans = -1

        while low <= high:

            mid = (low + high) // 2

            hours = self.hours_needed(piles, mid)

            if hours > h:
                low = mid + 1

            else:
                ans = mid
                high = mid - 1

        return ans