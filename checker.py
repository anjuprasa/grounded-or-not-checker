"""A small, deterministic checker for answer claims against a reference."""

import json
import re


# Tune these cutoffs to make the checker stricter or more forgiving.
SUPPORTED_THRESHOLD = 0.8
NOT_SUPPORTED_THRESHOLD = 0.4

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "if", "in", "is", "it", "of", "on", "or", "the", "this", "to",
    "we", "within", "you", "your",
}


def split_sentences(text):
    """Split text at sentence-ending punctuation and discard empty pieces."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text.strip()) if part.strip()]


def meaningful_words(text):
    """Return unique, lowercase words after removing common stop words."""
    return {word for word in re.findall(r"\b\w+\b", text.lower()) if word not in STOP_WORDS}


def check_answer(reference, answer):
    """Score each answer sentence against its best-matching reference sentence."""
    reference_sentences = split_sentences(reference)
    results = []

    for claim in split_sentences(answer):
        words = meaningful_words(claim)
        best_evidence = ""
        best_ratio = 0.0

        # Use the single reference sentence covering the largest share of claim words.
        for sentence in reference_sentences:
            sentence_words = meaningful_words(sentence)
            ratio = len(words & sentence_words) / len(words) if words else 0.0
            if ratio > best_ratio:
                best_ratio, best_evidence = ratio, sentence

        if best_ratio >= SUPPORTED_THRESHOLD:
            verdict = "supported"
        elif best_ratio < NOT_SUPPORTED_THRESHOLD:
            verdict = "not supported"
        else:
            verdict = "partially supported"

        results.append({
            "claim": claim,
            "verdict": verdict,
            "overlap_ratio": round(best_ratio, 3),
            "evidence": best_evidence,
        })

    return results


# Three runnable examples: full match, no match, and mixed support.
EXAMPLES = [
    {
        "name": "fully supported",
        "reference": "Customers may request a refund within 30 days of purchase if the item is unused.",
        "answer": "Customers may request a refund within 30 days of purchase if the item is unused.",
    },
    {
        "name": "not supported",
        "reference": "Customers may request a refund within 30 days of purchase if the item is unused.",
        "answer": "Refunds are always issued as cash within 24 hours.",
    },
    {
        "name": "in between",
        "reference": "Customers may request a refund within 30 days of purchase if the item is unused.",
        "answer": "Customers can request a refund within 30 days for opened items. Shipping is always free.",
    },
]


if __name__ == "__main__":
    for example in EXAMPLES:
        print(f"Example: {example['name']}")
        print(json.dumps(check_answer(example["reference"], example["answer"]), indent=2))
