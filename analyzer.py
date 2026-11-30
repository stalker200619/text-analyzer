import argparse
import re
from collections import Counter
from pathlib import Path


def read_text(path):
    """Read a text file and return its content."""
    return Path(path).read_text(encoding="utf-8")


def tokenize(text):
    """Split text into lowercase words (letters and apostrophes only)."""
    return re.findall(r"[a-z']+", text.lower())


def count_words(words):
    return len(words)


def most_common_words(words, n=10, min_length=1):
    """Return the n most frequent words as (word, count) pairs."""
    filtered = [w for w in words if len(w) >= min_length]
    return Counter(filtered).most_common(n)


def average_word_length(words):
    if not words:
        return 0.0
    return sum(len(w) for w in words) / len(words)


def count_sentences(text):
    """Roughly count sentences by counting ., ! and ? groups."""
    return len(re.findall(r"[.!?]+", text))


def analyze(text, top=10, min_length=1):
    words = tokenize(text)
    return {
        "words": count_words(words),
        "unique_words": len(set(words)),
        "sentences": count_sentences(text),
        "average_word_length": average_word_length(words),
        "most_common": most_common_words(words, top, min_length),
    }


def format_report(stats):
    lines = [
        f"Total words:        {stats['words']}",
        f"Unique words:       {stats['unique_words']}",
        f"Sentences:          {stats['sentences']}",
        f"Avg word length:    {stats['average_word_length']:.2f}",
        "",
        "Most common words:",
    ]
    for word, count in stats["most_common"]:
        lines.append(f"  {word:<15} {count}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Analyze a text file")
    parser.add_argument("file", help="Path to a .txt file")
    parser.add_argument("--top", type=int, default=10, help="How many common words to show")
    parser.add_argument(
        "--min-length", type=int, default=1,
        help="Ignore words shorter than this (useful to skip 'a', 'of', 'to')",
    )
    args = parser.parse_args()

    try:
        text = read_text(args.file)
    except FileNotFoundError:
        print(f"Error: file not found: {args.file}")
        return

    print(format_report(analyze(text, args.top, args.min_length)))


if __name__ == "__main__":
    main()