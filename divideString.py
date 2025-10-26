from typing import List

class Solution:
    def divideString(self, s: str, k: int, fill: str) -> List[str]:
        # If string length is not divisible by k, pad it with fill characters
        if len(s) % k != 0:
            s += fill * (k - len(s) % k)
        
        # Split into chunks of size k
        return [s[i:i + k] for i in range(0, len(s), k)]
