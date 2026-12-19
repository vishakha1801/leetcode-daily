class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # only the first k needs checking
        # avoid string concat bec python strings are immutable and this can result in o(n^2) TC
        i = 0

        for word in words:
            if not s.startswith(word, i):
                return False

            i += len(word)

            if i == len(s):
                return True

        return False
