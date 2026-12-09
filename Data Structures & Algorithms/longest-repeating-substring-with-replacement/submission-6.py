from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, right = 0, 0
        majority = 0
        max_len = 0
        mp = defaultdict(int)
        while right < len(s):
            mp[s[right]] += 1
            majority = max(majority, mp[s[right]])
            while k < right - left + 1 - majority:
                mp[s[left]] -= 1
                left += 1
            max_len = max(right - left + 1, max_len)
            right += 1

        return max_len
