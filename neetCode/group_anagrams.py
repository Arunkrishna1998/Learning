"""
Input: strs = ["act","pots","tops","cat","stop","hat"]

Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]
"""
strs = ["act","pots","tops","cat","stop","hat", ""]
from collections import defaultdict
def group_anagrams(strs):
    grpMap = defaultdict(list)
    for i in strs:
        count = [0] * 26
        for j in i:
            count[ord(j) - ord("a")] += 1 
        grpMap[tuple(count)].append(i)
    return list(grpMap.values())

print("== ",group_anagrams(strs))