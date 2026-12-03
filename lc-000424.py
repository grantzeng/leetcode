class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        i, j = 0, 0 
        n = len(s) 
        max_len = 0

        freq = defaultdict(int)
    
        while j < n: 
            # Invariant: j < n so that s[j] is always valid 
            # Invariant: window s[i:j] always requires  <= k replacements to be the same

            # Naive/greedily extend window
            # - but this might violate window invariant, so naive/greedy shrink left bound 
            freq[s[j]] += 1

            remaining = lambda l, r, freq: (r - l) - max(freq.values(), default=0)
            while remaining(i, j + 1, freq) > k: 
                freq[s[i]] -= 1
                i += 1        

            # Record size (this is safe because current window of s[i:j+1] satisifes invariant again)
            max_len = max(max_len, j + 1 - i)

            # goto next candidate to add to window
            j += 1


        return max_len
