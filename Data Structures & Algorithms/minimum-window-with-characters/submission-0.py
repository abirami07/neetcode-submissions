class Solution:
    def minWindow(self, s: str, t: str) -> str:
        countT = {} #counting t
        window = {}
        left = 0

        if t == "":
            return ""

        for i in t:
            countT[i] = countT.get(i,0) + 1 #building what we need to have
        
        have = 0
        need = len(countT)
        result = []
        start = 0
        min_length = float("inf")


        for right in range(len(s)):
            window[s[right]] = window.get(s[right], 0) + 1 

            if s[right] in countT and window[s[right]] == countT[s[right]]:
                have += 1
        
            while have == need:
                #update result
                if (right - left + 1) < min_length: #keep updating the result length
                    min_length = right - left + 1
                    start = left
                
                window[s[left]] -= 1 

                if s[left] in countT and window[s[left]] < countT[s[left]]:
                    have -= 1

                left += 1

        if min_length == float("inf"):
            return ""

        return s[start:start + min_length]





