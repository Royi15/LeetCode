class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        MaxC = candies[0]
        for i in range(len(candies)):
            if candies[i] > MaxC:
                MaxC = candies[i]

        result = []
        for i in range(len(candies)):
            if candies[i] + extraCandies < MaxC:
                result.append(False)
            else:
                result.append(True)

        return result
