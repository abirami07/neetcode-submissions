class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        #brute force idea. to use a set! a set will makes sure that
        #there are only unique values in the set. then we can say like 
        # oh ok if this is found in the previously described set, then 
        # there is a duplicate that is found 

        #SLIDING WINDOW

        left = 0
        right = 0
        seen = set()
        max_length = 0

        for right in range(len(s)):
            while s[right] in seen: #makes sure to keep looping until the duplicate leaves
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            max_length = max(max_length, len(seen))
        return max_length
