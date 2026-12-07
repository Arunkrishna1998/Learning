from collections import Counter
s = "anagram"
t = "nagaram"
print(Counter(s.lower()) == Counter(t.lower()))

def isAnagram(s, t):
    if len(s) != len(t):
        return False
    sMap, tMap = {}, {}
    for i in range(len(s)):
        sMap[s[i]] = 1 + sMap.get(s[i], 0)
        tMap[t[i]] = 1 + tMap.get(t[i], 0)

    return sMap == tMap

print("=", isAnagram(s, t))


"""
Dictionary equality in Python ignores insertion order.
Two dicts are equal if they have the same set of keys and each key maps to an equal value. 
Here both have "a": 1 and "b": 2, so they compare equal, even though the keys were inserted in a different order.
"""
d1 = {"a":1, "b":2}
d2 = {"b":2, "a":1}
print(d1==d2)
print(d1 is d2)