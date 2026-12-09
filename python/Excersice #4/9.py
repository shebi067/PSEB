
# Ex: word counter

def count_words(sentence):
    counts = {}

    for word in sentence.split():
        key = word.lower()
        counts[key] = counts.get(key, 0) + 1

    return counts



result = count_words("The cat and the dog and the bird")
print(result)