class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
           
        """
            Solution with fixed indexing
        """
        n, m = len(s1), len(s2)

        if n > m: 
            return False

        count, seen = [0] * 26, [0] * 26
    
        idx = lambda ch: ord(ch) - ord('a')

        # Load target string table
        for ch in s1: 
            count[idx(ch)] += 1
        
        # Load window table
        for ch in s2[:n]: 
            seen[idx(ch)] += 1 
        
        for i in range(n, m): 
            if count == seen: 
                return True
            
            # Otherwise update table 
            seen[idx(s2[i-n])] -= 1
            seen[idx(s2[i])] += 1
        
            
        if count == seen: 
            # Need to do post loop check, since last window not checked by loop
            return True 

        return False

        
        """ 
            This solution is incorrect because of indexing things I will fix later. 
            
            TODO: Can you _reason_ about your indexing issue without resorting to Chattie (since you'll need to be able to do this in an interview)
            
            but the idea is correct: bruteforcing all window endpoints
        """
        
        
        # if len(s1) > len(s2): 
        #     # no permutation of s1 can be a substring of s2
        #     return False

        # # O(1) hashmap


        # # Permutation of s1 exists as a substring _if_ we find a substring of s2 that has same frequency table, the idea is as with other sliding window problems: it's not really a window, we're just bruteforcing valid windows at every possible window end point

        # # There's a really subtle bug here to do with indexing that is causing me some grief

        # # Frequency table for s1
        # count = [0] * 26 
        # for ch in s1: 
        #     count[ord(ch) - ord('a')] += 1

        # # Window frequency table, load during search of s2
        # seen = [0] * 26


        # n, m = len(s1), len(s2)

        # for j in range(m): 
        #     # Current window is s2[max(0, j-n), j], i.e. before check s2[j] is _not in window_
        #     # Invariant: seen should be the frequency table of this

        #     if j < n: 
        #         # j too small for permutation of s1 to fit in window
        #         seen[ord(s2[j]) - ord('a')] += 1
        #         continue
            

        #     # Check frequency table match on current window
        #     # O(1) since alphabet is fixed at 26 characters 
        #     if seen == count:
        #         # Tables match, found substring permutation
        #         return True

        #     # Set up next window
        #     seen[ord(s2[j-n])-ord('a')] -= 1
        #     if j < m: 
        #         seen[ord(s2[j]) - ord('a')] += 1

        # return False



