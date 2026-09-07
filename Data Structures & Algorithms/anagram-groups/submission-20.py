class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # --- INITIALIZATION ---
        # Use a dict where every new key automatically starts with an empty list []
        # Key = character counts (abcde... the "FINGERPRINT"), Value = list of words that have similar char
        res = defaultdict(list) 

        # --- STEP 1: PROCESS EACH WORD ---
        for string in strs: 
            # Create a frequency map (count of each letter a-z)
            count = [0] * 26 

            # --- STEP 2: BUILD THE "FINGERPRINT" ---
            for char in string: 
                # ord() converts char to number; subtracting ord("a") gives index 0-25
                count[ord(char) - ord("a")] += 1 

            # --- STEP 3: GROUP BY FINGERPRINT ---
            # Convert list to tuple because lists are mutable (unhashable) and cannot be keys
            res[tuple(count)].append(string) 

        # --- STEP 4: RETURN RESULTS ---
        # Extract only the groups of words from the dictionary
        return list(res.values()) 
