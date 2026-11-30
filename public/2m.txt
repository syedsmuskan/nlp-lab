6==
lexicon = {
    "the": "", "a": "", "boy": "ಹುಡುಗ",
    "girl": "ಹುಡುಗಿ", "eats": "ತಿನ್ನುತ್ತಾನೆ",
    "apple": "ಸೇಬು", "good": "ಒಳ್ಳೆಯ",
    "book": "ಪುಸ್ತಕ", "reads": "ಓದುತ್ತಾನೆ"
}
s = input("Enter English sentence: ").lower().split()
s = [w for w in s if w not in ["a", "an", "the"]]
words = [lexicon.get(w, w) for w in s]
if len(words) == 3:
    words = [words[0], words[2], words[1]]
print("Kannada Translation:", " ".join(words))
7==
from collections import Counter
freq = {"the": 5, "cat": 3, "dog": 2, "apple": 1}
N = sum(freq.values())
V = len(freq)
k = 0.5
Nr = Counter(freq.values())
print("Word\tMLE\tLaplace\tAdd-k\tGood-Turing")
for w, f in freq.items():
    mle = f / N
    laplace = (f + 1) / (N + V)
    addk = (f + k) / (N + k * V)
    gt = ((f + 1) * Nr[f + 1] / (N * Nr[f])
          if Nr[f + 1] else mle)
    print(w, round(mle, 3), round(laplace, 3),
          round(addk, 3), round(gt, 3), sep="\t")
8==
from collections import Counter
documents = [
    "I love natural language processing",
    "I love machine learning",
    "Natural language processing is interesting"
]
bigrams = []
for doc in documents:
    words = doc.lower().split()
    for i in range(len(words) - 1):
        bigrams.append((words[i], words[i+1]))
freq = Counter(bigrams)
print("Total Bigrams:", len(bigrams))
print("Unique Bigrams:", len(freq))
print("Top 5 Bigrams:")
for bg, count in freq.most_common(5):
    print(bg, count)
9==
from collections import defaultdict, Counter
text = "i love python i love machine learning i love natural language processing"
words = text.split()
bigram = defaultdict(Counter)
for i in range(len(words)-1):
    bigram[words[i]][words[i+1]] += 1
s = input("Enter sentence: ").lower()
last = s.split()[-1]
if last in bigram:
    predictions = bigram[last].most_common(5)
    print("Top 5 Next Words:")
    for word, count in predictions:
        print(word, count)
    print("Completed Sentence:", s, predictions[0][0])
else:
    print("No prediction available")
10==
from nltk import CFG
from nltk.parse import RecursiveDescentParser, ShiftReduceParser

grammar = CFG.fromstring("""
S -> NP VP
NP -> Det N
VP -> V NP
Det -> 'the' | 'a' | 'an'
N -> 'boy' | 'girl' | 'apple'
V -> 'eats' | 'likes'
""")
sentence = input("Enter sentence: ").lower().split()
print("\nTOP-DOWN PARSING")
top = RecursiveDescentParser(grammar)
print("\nBOTTOM-UP PARSING")
bottom = ShiftReduceParser(grammar)
for name, parser in [("Top-Down", top), ("Bottom-Up", bottom)]:
    try:
        trees = list(parser.parse(sentence))
        if trees:
            print("\n", name, "Parse Tree:")
            trees[0].pretty_print()
        else:
            print(name, ": Sentence not accepted")
    except ValueError:
        print(name, ": Word not found in grammar")
```[cite: 1]
