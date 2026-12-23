class Solution:
    def licenseKeyFormatting(self, s: str, k: int) -> str:
        chars = [c.upper() for c in s if c != "-"]
        groups = []
        while chars:
            groups.append("".join(chars[-k:]))
            chars = chars[:-k]
        return "-".join(reversed(groups))
