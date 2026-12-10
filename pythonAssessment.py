import re


def _extract_words(text):
    return re.findall(r"\b\w+\b", text.lower())


def count_specific_word(text, search_word):
    if not search_word:
        return 0
    pattern = rf"\b{re.escape(search_word)}\b"
    return len(re.findall(pattern, text, flags=re.IGNORECASE))


def identify_most_common_word(text):
    words = _extract_words(text)
    if not words:
        return None

    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    return max(word_counts, key=word_counts.__getitem__)


def calculate_average_word_length(text):
    words = _extract_words(text)
    if not words:
        return 0.0

    total_length = 0
    index = 0
    while index < len(words):
        total_length += len(words[index])
        index += 1
    return total_length / len(words)


def count_paragraphs(text):
    if not text or not text.strip():
        return 1

    paragraphs = re.split(r"(?:\r?\n)[ \t]*(?:\r?\n)+", text.strip())
    return sum(1 for paragraph in paragraphs if paragraph.strip())


def count_sentences(text):
    if not text or not text.strip():
        return 1

    sentence_endings = re.findall(r"[.!?]+", text)
    return len(sentence_endings) if sentence_endings else 1
