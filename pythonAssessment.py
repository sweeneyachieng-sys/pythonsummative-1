def count_specific_word(str, str2):
    words= str.split()
    return words.count(str2)
print(count_specific_word("i drive a lc 200 and m8", "m8"))


def identify_most_common_word(str):
    if not str:
        return None
    words = str.split()
    if not words:
        return None
    return max(words, key = words.count)
print(identify_most_common_word(""))

def calculate_average_word_length(str):
    if not str:
        return 0.0
    words = str.split()
    clean_words = [''.join(ch for ch in word if ch.isalnum())for word in words]
    clean_words = [w for w in clean_words if w]

    if not clean_words:
        return 0.0

    return sum(len(w) for w in clean_words)/len(clean_words)

print(calculate_average_word_length(""))

def count_paragraphs(str):
    if not str:
        return 1
    parts = str.split("\n\n")
    paragraphs=[p for p in parts if p.strip()!=""]
    if not paragraphs:
        return 1
    return len(paragraphs)
print(count_paragraphs(""))


def count_sentences(str):
    if not str.strip():
        return 0
    count = sum(1 for ch in str if ch in ".!?")
    return count if count > 0 else 1
print(count_sentences(""))     