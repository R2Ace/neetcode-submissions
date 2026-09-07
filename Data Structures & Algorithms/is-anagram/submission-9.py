class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        #anagrams must contain the same amount of characters, that's our first edgecase
        if len(s) != len(t):
            return False

        #we need a container to keep track of characters and letter similarity
        #let's use a hashmap
        count = {} #gives us storage and tracking

        #we can loop through both string list and compare if they have same characters
        #and return true if they do

        for char in s:
            count[char] = count.get(char, 0) + 1

        for char in t:
            if char not in count:
                return False
            count[char] -= 1
            if count[char] < 0:
                return False

        print(f' "Final hashmap", {count}')

        
        return True



        




