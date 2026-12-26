class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {"a", "e", "i", "o", "u"}
        best = 0
        current = 0

        for right in range(len(s)):
            if s[right] in vowels:
                current += 1

            if right >= k:
                if s[right - k] in vowels:
                    current -= 1
            
            if right >= k - 1:
                if current > best:
                    best = current
                if best == k:
                    return k
        
        return best