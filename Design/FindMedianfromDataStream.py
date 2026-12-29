import heapq

class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:

        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)

        else:
            heapq.heappush(self.large, num)

        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        elif len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)

    def findMedian(self) -> float:

        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0

def print_mf(mf):
    print('[', end="")
    if mf.small:
        for s in mf.small:
            print(-s, end=", ")
    if mf.large:
        for l in mf.large:
            print(l, end=", ")
    print(']')

if __name__ == "__main__":
    medianFinder = MedianFinder()
    medianFinder.addNum(1)
    print_mf(medianFinder)    
    medianFinder.addNum(2)    
    print_mf(medianFinder)
    print(medianFinder.findMedian()) 
    medianFinder.addNum(3) 
    print_mf(medianFinder)   
    print(medianFinder.findMedian()) 
