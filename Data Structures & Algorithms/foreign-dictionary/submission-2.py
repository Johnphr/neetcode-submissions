from collections import deque
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        myMap = {}
        in_degrees = {}
        res = ""
        # Add all letters
        letters = set()
        for word in words:
            for c in word:
                letters.add(c)

        # Build Graph
        for i in range(len(words) - 1):
            curWord = words[i]
            nextWord = words[i + 1]
            j = 0
            # First Cond
            while j < len(curWord) and j < len(nextWord) and curWord[j] == nextWord[j]:
                j += 1
            if j < len(curWord) and j < len(nextWord):
                a = curWord[j]
                b = nextWord[j]
                if a not in myMap:
                    myMap[a] = []
                if b not in myMap:
                    myMap[b] = []
                myMap[a].append(b)
                in_degrees[b] = in_degrees.get(b, 0) + 1
            else:
                # Second Cond: a.length < b.length and a is a prefix of b
                if not ((len(nextWord) > len(curWord) and nextWord[0:len(curWord)] == curWord) or curWord == nextWord):
                    return ""
        q = deque()
        for key in myMap.keys():
            if key not in in_degrees:
                q.append(key)
        while q:
            u = q.pop()
            res += u
            letters.discard(u)
            for v in myMap[u]:
                in_degrees[v] -= 1
                if in_degrees[v] == 0:
                    in_degrees.pop(v)
                    q.append(v)
        if len(in_degrees) == 0:
            for c in letters:
                res += c
            return res
        return ""