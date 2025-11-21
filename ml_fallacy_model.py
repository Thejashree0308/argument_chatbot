from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

examples = [
    ("Everyone always lies in politics, so voting is pointless.", "Hasty Generalization"),
    ("Everyone I know failed the test, so the exam is impossible.", "Hasty Generalization"),
    ("All teenagers are addicted to their phones.", "Hasty Generalization"),
    ("Nobody from that city can be trusted.", "Hasty Generalization"),
    ("People from that school are always lazy.", "Hasty Generalization"),

    ("After we allowed phones in class, test scores dropped, so phones ruined education.", "False Cause"),
    ("After the new law passed, crime fell, so the law must be the only reason.", "False Cause"),
    ("The lights went out after you arrived, so you caused the power cut.", "False Cause"),
    ("I wore my lucky shirt and we won, so the shirt caused the victory.", "False Cause"),
    ("I started drinking coffee and then slept badly, so coffee destroyed my sleep.", "False Cause"),

    ("If we legalize this, soon society will collapse.", "Slippery Slope"),
    ("If we let students use notes, next they will want the answers, and exams will become meaningless.", "Slippery Slope"),
    ("If we allow one exception, everything will fall apart.", "Slippery Slope"),
    ("If we raise taxes a little, soon the government will take all our money.", "Slippery Slope"),
    ("If we allow this rule, it will quickly lead to total chaos.", "Slippery Slope"),

    ("Only an idiot would believe climate change is real.", "Ad Hominem"),
    ("Anyone who supports this policy is stupid.", "Ad Hominem"),
    ("That politician is corrupt and ugly, so you cannot trust anything they say.", "Ad Hominem"),
    ("You are too uneducated to have an opinion on this.", "Ad Hominem"),
    ("We can ignore her argument because she is a terrible person.", "Ad Hominem"),

    ("They say they care about safety, but they just want to control us.", "Strawman"),
    ("Environmentalists just want to destroy the economy.", "Strawman"),
    ("Teachers only care about giving homework and making students suffer.", "Strawman"),
    ("They claim they want fair rules, but really they want to ban all fun.", "Strawman"),
    ("People who support this policy just hate freedom.", "Strawman"),

    ("Social media is bad because social media is bad.", "Circular Reasoning"),
    ("This rule is unfair because it is not fair.", "Circular Reasoning"),
    ("The policy works because the policy is effective.", "Circular Reasoning"),
    ("Our team is the best because we are better than everyone else.", "Circular Reasoning"),
    ("The law is just because it is a just law.", "Circular Reasoning"),

    ("This idea is disgusting and evil, so it must be wrong.", "Appeal to Emotion"),
    ("Only a heartless monster would oppose this proposal.", "Appeal to Emotion"),
    ("Imagine how terrible it would feel if this happened to your family, so you must agree.", "Appeal to Emotion"),
    ("The story is so sad that we have to change the law.", "Appeal to Emotion"),
    ("This frightening scenario proves we should ban it.", "Appeal to Emotion"),
]

texts = [t for t, _ in examples]
labels = [l for _, l in examples]

vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=600)
X = vectorizer.fit_transform(texts)
clf = LogisticRegression(max_iter=3000).fit(X, labels)


def predict_fallacy(text: str):
    if not text.strip():
        return []
    X_test = vectorizer.transform([text])
    label = clf.predict(X_test)[0]
    return [label]
