import re
from ml_fallacy_model import predict_fallacy

EXTREME_WORDS = ["always", "never", "everyone", "no one", "all", "none"]
HEDGING_WORDS = ["maybe", "probably", "possibly", "might", "could"]
EVIDENCE_MARKERS = ["because", "since", "therefore", "thus", "hence", "as a result"]
EMOTIONAL_WORDS = ["terrible", "awful", "disgusting", "horrible", "evil", "ridiculous", "insane"]


def _contains_any(text, words):
    text_l = text.lower()
    return any(w in text_l for w in words)


def _sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def analyze_argument(argument: str) -> dict:
    text = argument.strip()
    if not text:
        return {
            "strength_score": 0,
            "explanation": "Empty argument.",
            "weaknesses": ["No content provided"],
            "fallacies": [],
            "improved_argument": ""
        }

    weaknesses = []
    fallacies = []
    sents = _sentences(text)
    has_evidence = _contains_any(text, EVIDENCE_MARKERS)
    has_extremes = _contains_any(text, EXTREME_WORDS)
    has_hedging = _contains_any(text, HEDGING_WORDS)
    has_emotional = _contains_any(text, EMOTIONAL_WORDS)

    if not has_evidence:
        weaknesses.append("No clear evidence markers such as 'because', 'therefore', or 'thus'")

    if has_extremes:
        weaknesses.append("Uses extreme or absolute terms")
        fallacies.append("Hasty Generalization / Overgeneralization")

    if has_hedging:
        weaknesses.append("Uses hedging language that weakens the claim")

    if has_emotional:
        weaknesses.append("Relies on emotionally loaded language")
        fallacies.append("Appeal to Emotion")

    if re.search(r"\b(stupid|idiot|dumb|lazy|corrupt|incompetent)\b", text, re.IGNORECASE):
        weaknesses.append("Attacks the person instead of the argument")
        fallacies.append("Ad Hominem")

    if re.search(r"if .* then .* will .*", text, re.IGNORECASE) and _contains_any(text, ["ruin", "destroy", "collapse", "end"]):
        weaknesses.append("Predicts extreme negative outcomes without clear intermediate steps")
        fallacies.append("Slippery Slope")

    if "because" in text.lower() and not re.search(r"(data|evidence|study|example|statistics|research)", text, re.IGNORECASE):
        weaknesses.append("Causal claim without explicit supporting evidence")
        fallacies.append("False Cause (Post hoc)")

    if re.search(r"everyone knows|everybody knows|it'?s obvious that|clearly,? ", text, re.IGNORECASE):
        weaknesses.append("Relies on 'everyone knows' style assumptions instead of explicit support")
        fallacies.append("Appeal to Common Belief")

    if re.search(r"they (just|only) want", text, re.IGNORECASE) or re.search(r"they say .* but", text, re.IGNORECASE):
        weaknesses.append("May misrepresent the opposing position instead of addressing it fairly")
        fallacies.append("Strawman")

    if re.search(r"after .* happened,? .* happened", text, re.IGNORECASE) and re.search(r"so|therefore", text, re.IGNORECASE):
        weaknesses.append("Infers causation merely from one event following another")
        fallacies.append("False Cause (Post hoc)")

    if len(sents) >= 2:
        first, last = sents[0].lower(), sents[-1].lower()
        tokens_first = set(re.findall(r"\w+", first))
        tokens_last = set(re.findall(r"\w+", last))
        overlap = tokens_first.intersection(tokens_last)
        if len(overlap) > 3 and ("because" in last or "so" in last):
            weaknesses.append("Conclusion appears to restate the premise")
            fallacies.append("Circular Reasoning")

    if re.search(r"\bbut\b|\bhowever\b", text, re.IGNORECASE):
        if re.search(r"good" , text, re.IGNORECASE) and re.search(r"bad", text, re.IGNORECASE):
            weaknesses.append("Possible internal contradiction around key concept")

    if len(sents) == 1:
        weaknesses.append("Single-sentence argument; supporting premises or examples may be missing")

    if not re.search(r"for example|for instance|such as", text, re.IGNORECASE):
        weaknesses.append("No concrete examples provided")

    score = 7
    score -= len(weaknesses) // 2
    score -= len(fallacies)
    score = max(0, min(10, score))

    ml_labels = predict_fallacy(argument)
    for label in ml_labels:
        if label not in fallacies:
            fallacies.append(label)

    if score >= 8:
        explanation = "The argument is generally strong, with mostly clear structure and limited weaknesses."
    elif score >= 5:
        explanation = "The argument is moderately strong but shows several weaknesses that could be improved."
    elif score >= 3:
        explanation = "The argument is weak and contains multiple logical or structural issues."
    else:
        explanation = "The argument is very weak, with serious logical or structural problems."

    improved = rewrite_argument(argument, weaknesses)

    return {
        "strength_score": score,
        "explanation": explanation,
        "weaknesses": weaknesses,
        "fallacies": sorted(set(fallacies)),
        "improved_argument": improved,
    }


def rewrite_argument(argument: str, weaknesses=None) -> str:
    text = argument.strip()
    if not text:
        return ""

    improved = text

    for w in EXTREME_WORDS:
        pattern = re.compile(r"\b" + re.escape(w) + r"\b", re.IGNORECASE)
        improved = pattern.sub("often", improved)

    for w in EMOTIONAL_WORDS:
        pattern = re.compile(r"\b" + re.escape(w) + r"\b", re.IGNORECASE)
        improved = pattern.sub("problematic", improved)

    if not _contains_any(improved, EVIDENCE_MARKERS):
        improved_sents = _sentences(improved)
        if improved_sents:
            first = improved_sents[0]
            if " because " not in first.lower() and " is " in first.lower():
                parts = re.split(r" is ", first, flags=re.IGNORECASE)
                if len(parts) == 2:
                    first = parts[0] + " is " + "because " + parts[1]
            improved_sents[0] = first
            improved = " ".join(improved_sents)

    extra = []
    if weaknesses:
        if any("examples" in w.lower() for w in weaknesses):
            extra.append("For example, specific cases or data could be cited to support this claim.")
        if any("evidence" in w.lower() for w in weaknesses):
            extra.append("This argument would be stronger by referencing studies, data, or clear evidence.")
        if any("hedging" in w.lower() for w in weaknesses):
            extra.append("Clarifying the level of certainty and the conditions under which the claim holds would improve precision.")
        if any("emotional" in w.lower() for w in weaknesses):
            extra.append("Focusing on factual impacts rather than emotional language would increase objectivity.")

    if extra:
        if not improved.endswith(('.', '!', '?')):
            improved += "."
        improved += " " + " ".join(extra)

    return improved


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        arg = " ".join(sys.argv[1:])
    else:
        print("Enter an argument (end with Ctrl+D / Ctrl+Z):")
        arg = sys.stdin.read()

    result = analyze_argument(arg)

    print("Argument Strength Score:", result["strength_score"])
    print("Explanation:", result["explanation"])
    print("\nWeaknesses:")
    for w in result["weaknesses"]:
        print("-", w)
    print("\nFallacies:")
    for f in result["fallacies"]:
        print("-", f)
    print("\nImproved Version:\n" + result["improved_argument"])
