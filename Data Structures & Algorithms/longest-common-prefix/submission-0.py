class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        # Iterate through each character index of the first string
        for i in range(len(strs[0])):
            char = strs[0][i]
            
            # Compare this character with the character at index i in all other strings
            for s in strs[1:]:
                # If we reach the end of a string or find a mismatch, return the prefix found so far
                if i == len(s) or s[i] != char:
                    return strs[0][:i]
                    
        return strs[0]