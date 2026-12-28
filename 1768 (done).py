word1 = "abcd"
word2 = "pq"

def mergeAlternately(word1: str, word2: str) -> str:
    result = ''
    for i in range(len(word1) if len(word1) >= len(word2) else len(word2)):
        if i<len(word1):
            result += word1[i]
        if i<len(word2):
            result += word2[i]
    return result

print(mergeAlternately(word1, word2))