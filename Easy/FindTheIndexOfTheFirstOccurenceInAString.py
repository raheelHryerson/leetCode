# Given two strings needle and haystack, return the index of the first occurrence of needle in haystack, or -1 if needle is not part of haystack.

 

# Example 1:

# Input: haystack = "sadbutsad", needle = "sad"
# Output: 0
# Explanation: "sad" occurs at index 0 and 6.
# The first occurrence is at index 0, so we return 0.
# Example 2:

# Input: haystack = "leetcode", needle = "leeto"
# Output: -1
# Explanation: "leeto" did not occur in "leetcode", so we return -1.
 

# Constraints:

# 1 <= haystack.length, needle.length <= 104
# haystack and needle consist of only lowercase English characters.


## Brute force
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Only need to track the first element. Iterate in order, and skip if first letter is not the same.

        if len(needle) > len(haystack):
            return -1
        for i, chars in enumerate(haystack):
            if (needle[0] != chars):
                continue
            else:
                count = 0
                for needleChars in needle:
                    if (needleChars == haystack[i+count]):
                        count += 1
                    else:
                        break
                if len(needle) == count:
                    return i
        
        return -1
