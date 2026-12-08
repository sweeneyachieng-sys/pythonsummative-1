def count_specific_word(str, str2):
    words= str.split()
    count = 0
    i = 0
    while i < len (words):
      if words[i]==str2:
          count += 1
      i += 1 
    return count
print(count_specific_word("This is a test.This is only a test.","test"))
print(count_specific_word("apple apple banana banana banana","banana"))
print(count_specific_word("","test"))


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
    clean_words = []
    i=0
    while i < len(words):
        clean =""
        j = 0
        while j < len(words[i]):
            if words[i][j].isalnum():
                clean += words[i][j]
            j += 1

        if clean:
            clean_words.append(clean)
        i += 1 
    if not clean_words:
        return 0.0

    total = 0
    k = 0
    while k < len(clean_words):
        total += len(clean_words[k])
        k += 1  
    return total / len(clean_words)        
    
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
print(count_sentences("This is a test. This is only a test."))     
print(count_sentences("Hello world. How are you? I'm fine , thanks."))     
print(count_sentences(""))     