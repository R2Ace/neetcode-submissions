class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) # mapping charCount of each string to the list of Anagrams
                                # made the default hashmap a list so if count doesn't exist we can bypass

        for string in strs: #for every string given in input
            count = [0] * 26 # a...z

            for char in string: #go through every char in each string
                count[ord(char) - ord("a")] += 1 #this is mapping the ASCII value of current char to lowercase a

            res[tuple(count)].append(string) #list can't be keys so we make it a tuple

        return list(res.values()) #after grouping anagrams in dictionaries/hashmaps, we can return values