class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        
        """
            Solution using half open intervals
            - The update to j changes because you don't treat j as inclusive
            - Also you use i < j, because the smallest interval singleton is [i, i+1) 
        """
        
        n = len(nums)
        i, j = 0, n

        while i < j: 
            # invariant: if target exists it's in [i, j)
            # invariant: I can only guarantee indicies i, i+ 1, ..., j -1 are safe, j is not a safe index 
            
            # nums[mid] is safe, because for i < j, (i + j) //2  < j
            mid = (i + j) // 2

            if nums[mid] > target: 
                j = mid # because we can't discard mid -1, but mid is not included
            elif nums[mid] < target: 
                i = mid + 1 
            else: 
                return mid

        return -1; 


        
        
        
        """
            Solution where search space is uses closed intervals

            Tricky edge cases are the single element arrays/when search space shrinks close to where target is
        """
        
        
        n = len(nums)
        i, j = 0, n - 1 
        
        while i <= j:
            # Invariant: i, j are valid indexes
            # Invariant: if target exists, then it in closed interval [i, j]
            mid = (i + j) // 2

            if nums[mid] > target: 
                # Safe to discard at mid and everything to the right, since bigger than target 
                j = mid - 1  
        
            elif nums[mid] < target:
                # Safe everything to the left of mid _and_ mid since smaller than target 
                i = mid + 1
            else: 
                # found 
                return mid

        return -1