class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #sliding window 
        count = {}
        #num replacements = window length - highest frequency 
        left = 0
        result = 0

        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1
            
            #current sliding window & how to shrink it
            while (right - left + 1) - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1

            #update result
            result = max(result, right - left + 1)
        
        return result