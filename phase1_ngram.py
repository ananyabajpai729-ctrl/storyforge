from pathlib import Path
import re
import random
from collections import defaultdict


def load_corpus(path="data/corpus.txt"):
    text = Path(path).read_text(encoding="utf-8")
    return text


def tokenize(text):
    text = text.lower()
    tokens = re.findall(r"\b[a-z']+\b", text)
    return tokens


def build_bigram_table(tokens):
    table = defaultdict(list)
    for i in range(len(tokens) - 1):
        current_word = tokens[i]
        next_word = tokens[i + 1]
        table[current_word].append(next_word)
    return table


def generate_text(table, start_word, num_words=50):
    current_word = start_word
    result = [current_word]

    for _ in range(num_words - 1):
        possible_next_words = table.get(current_word)
        if not possible_next_words:
            break
        next_word = random.choice(possible_next_words)
        result.append(next_word)
        current_word = next_word

    return " ".join(result)


def build_trigram_table(tokens):
    table = defaultdict(list)
    for i in range(len(tokens) - 2):
        key = (tokens[i], tokens[i + 1])
        next_word = tokens[i + 2]
        table[key].append(next_word)
    return table


def generate_trigram_text(table, start_pair, num_words=50):
    w1, w2 = start_pair
    result = [w1, w2]

    for _ in range(num_words - 2):
        possible_next_words = table.get((w1, w2))
        if not possible_next_words:
            break
        next_word = random.choice(possible_next_words)
        result.append(next_word)
        w1, w2 = w2, next_word

    return " ".join(result)


def save_samples(samples, path="outputs/phase1_samples.txt"):
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "a", encoding="utf-8") as f:
        for label, text in samples:
            f.write(f"--- {label} ---\n{text}\n\n")


if __name__ == "__main__":
    text = load_corpus()
    tokens = tokenize(text)
    print(f"Total tokens: {len(tokens):,}")

    bigram_table = build_bigram_table(tokens)
    trigram_table = build_trigram_table(tokens)

    bigram_sample = generate_text(bigram_table, start_word="the", num_words=50)
    trigram_sample = generate_trigram_text(trigram_table, start_pair=("the", "monster"), num_words=50)

    print("BIGRAM:", bigram_sample)
    print("TRIGRAM:", trigram_sample)

    save_samples([
        ("Bigram (1-word context)", bigram_sample),
        ("Trigram (2-word context)", trigram_sample),
    ])