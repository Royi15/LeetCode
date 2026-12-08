class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        left = 0
        chars = list(s)
        right = len(chars) - 1

        while left < right:
            if chars[left] in vowels and chars[right] in vowels:
                chars[left], chars[right] = chars[right], chars[left]
                right = right - 1
                left = left + 1

            elif chars[left] in vowels:
                right = right -1
            
            elif chars[right] in vowels:
                left = left + 1

            else:
                right = right - 1
                left = left + 1


        return "".join(chars)
