class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        leftBound = max(weights)
        rightBound = sum(weights)
        
        result = rightBound
        
        def canShip(capacity):
            ship = 1
            currentCapacity = capacity
            for w in weights:
                if currentCapacity - w < 0:
                    ship += 1
                    if ship > days:
                        return False
                    currentCapacity = capacity
                currentCapacity -= w
            return True

        while leftBound <= rightBound:
            capacity = (leftBound + rightBound) // 2
            if canShip(capacity):
                #Want to update the result
                result = min(rightBound, capacity)
                rightBound = capacity - 1
            else:
                leftBound = capacity + 1
        
        return result
            


        