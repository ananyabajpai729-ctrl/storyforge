import re
from pathlib import Path
from nltk.tokenize import sent_tokenize, word_tokenize


def load_text(path):
    text = Path(path).read_text(encoding="utf-8")
    return text


def analyze_sentence_lengths(text):
    sentences = sent_tokenize(text)
    lengths = [len(word_tokenize(sentence)) for sentence in sentences]
    average_length = sum(lengths) / len(lengths)
    return {
        "num_sentences": len(sentences),
        "average_sentence_length": average_length,
        "shortest": min(lengths),
        "longest": max(lengths),
    }


def find_longest_sentence(text):
    sentences = sent_tokenize(text)
    longest = max(sentences, key=lambda s: len(word_tokenize(s)))
    return longest


def analyze_vocabulary_richness(text):
    words = re.findall(r"\b[a-z']+\b", text.lower())
    total_words = len(words)
    unique_words = len(set(words))
    ttr = unique_words / total_words
    return {
        "total_words": total_words,
        "unique_words": unique_words,
        "type_token_ratio": ttr,
    }


def analyze_dialogue_ratio(text):
    dialogue_matches = re.findall(r"[\u201c\u0022](.*?)[\u201d\u0022]", text, re.DOTALL)
    dialogue_text = " ".join(dialogue_matches)

    dialogue_chars = len(dialogue_text)
    total_chars = len(text)
    narration_chars = total_chars - dialogue_chars

    return {
        "dialogue_chars": dialogue_chars,
        "narration_chars": narration_chars,
        "dialogue_percentage": (dialogue_chars / total_chars) * 100,
    }


def compare_stats(label_a, stats_a, label_b, stats_b, keys):
    print(f"\n{'Metric':<30}{label_a:<20}{label_b:<20}")
    for key in keys:
        val_a = stats_a[key]
        val_b = stats_b[key]
        if isinstance(val_a, float):
            print(f"{key:<30}{val_a:<20.4f}{val_b:<20.4f}")
        else:
            print(f"{key:<30}{val_a:<20}{val_b:<20}")


if __name__ == "__main__":
    my_book = load_text("cherala_princess.txt")
    classics = load_text("data/corpus.txt")

    my_sentence_stats = analyze_sentence_lengths(my_book)
    classics_sentence_stats = analyze_sentence_lengths(classics)

    my_vocab_stats = analyze_vocabulary_richness(my_book)
    classics_vocab_stats = analyze_vocabulary_richness(classics)

    my_dialogue_stats = analyze_dialogue_ratio(my_book)
    classics_dialogue_stats = analyze_dialogue_ratio(classics)

    compare_stats("Cherala Princess", my_sentence_stats, "Classics", classics_sentence_stats,
                  keys=["num_sentences", "average_sentence_length", "shortest", "longest"])

    compare_stats("Cherala Princess", my_vocab_stats, "Classics", classics_vocab_stats,
                  keys=["total_words", "unique_words", "type_token_ratio"])

    compare_stats("Cherala Princess", my_dialogue_stats, "Classics", classics_dialogue_stats,
                  keys=["dialogue_chars", "narration_chars", "dialogue_percentage"])