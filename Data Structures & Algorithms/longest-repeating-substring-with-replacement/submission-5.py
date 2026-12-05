from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = right = 0
        mp = defaultdict(int)
        max_len = 0
        majority = 0
        while right < len(s):
            mp[s[right]] += 1
            majority = max(majority, mp[s[right]])
            while majority + k < right - left + 1:
                mp[s[left]] -= 1
                left += 1
            max_len = max(max_len, right - left + 1)
            right += 1
        return max_len



