class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #brute force approach:
        # --> sorted("abc") == sorted("bac")

        #SLIDING WINDOW & DICTIONARY!!

        count1 = {}
        count2 = {}
        left = 0

        for i in s1:
            count1[i] = count1.get(i,0) + 1  #dict[key] = value

            #sliding window size = len(s1)

        for right in range(len(s2)):
            count2[s2[right]] = count2.get(s2[right],0) + 1

            if right - left + 1 > len(s1): #current window bigger?       
                count2[s2[left]] -= 1

                if count2[s2[left]] == 0:
                    count2.pop(s2[left])

                left += 1 #remove the leftmost character
            
            if count1 == count2:
                return True
        
        return False
        

