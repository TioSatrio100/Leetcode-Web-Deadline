class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        result = [words[0]]
        prev_sorted = sorted(words[0])

        for i in range(1, len(words)):
            curr_sorted = sorted(words[i])
            if curr_sorted != prev_sorted:
                result.append(words[i])
                prev_sorted = curr_sorted
