class Solution:
    def compress(self, chars: list[str]) -> int:
        read = 0
        write = 0
        count = 1
        n = len(chars)

        while read < n:
            if read + 1 < n and chars[read] == chars[read + 1]:
                count += 1
            else:
                chars[write] = chars[read]
                write += 1

                if count > 1:
                    for digit in str(count):
                        chars[write] = digit
                        write += 1

                count = 1

            read += 1

        return write