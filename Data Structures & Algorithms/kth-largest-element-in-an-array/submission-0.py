class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        #create a min heap. keep only the k largest elements. return heap[0], which is the kth largest. 

        heap = []
        for i in nums:
            heapq.heappush(heap,i)

            if len(heap) > k:
                heapq.heappop(heap)
        
        return heap[0]
