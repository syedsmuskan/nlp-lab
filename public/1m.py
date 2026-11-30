import nltk
nltk.download(['punkt', 'stopwords', 'averaged_perceptron_tagger_eng'])
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk import pos_tag
review = "The product is very good and delivery was fast."
words = word_tokenize(review)
filtered = [w for w in words if w.lower() not in stopwords.words('english') and w.isalpha()]
tagged = pos_tag(filtered)
print("Tokens:", words)
print("After Stopword Removal:", filtered)
print("POS Tags:", tagged)
2===
import nltk
nltk.download('wordnet')
nltk.download('omw-1.4')
from nltk.stem import PorterStemmer, WordNetLemmatizer
ps = PorterStemmer()
lm = WordNetLemmatizer()
word = input("Enter a root word: ")
print("Stem:", ps.stem(word))
print("Lemma:", lm.lemmatize(word, pos='v'))
print("Past tense:", word + "ed")
print("-ing form:", word + "ing")
3==
import nltk
import matplotlib.pyplot as plt
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist
nltk.download('punkt')
text = "AI is useful. AI makes work easy. AI is powerful."
words = word_tokenize(text.lower())
freq = FreqDist(words)
freq.plot(10, title="Word Frequency Distribution")
plt.show()
4==
a = input("Misspelled word: ")
b = input("Correct word: ")
m, n = len(a), len(b)
dp = [[0]*(n+1) for _ in range(m+1)]
for i in range(m+1):
    dp[i][0] = i
for j in range(n+1):
    dp[0][j] = j
for i in range(1, m+1):
    for j in range(1, n+1):
        c = 0 if a[i-1] == b[j-1] else 1
        dp[i][j] = min(
            dp[i-1][j]+1,
            dp[i][j-1]+1,
            dp[i-1][j-1]+c
        )
print("Matrix:")
for row in dp:
    print(row)
print("Edit Distance:", dp[m][n])
print("Operations: Insertion, Deletion, Substitution")
5==
import nltk
from nltk import word_tokenize, pos_tag
from nltk.tree import Tree
nltk.download(['punkt', 'averaged_perceptron_tagger_eng'])
text = "The cat is eating food."
words = word_tokenize(text)
tags = pos_tag(words)
print("POS Tags:", tags)
tree = Tree('S', [(word, tag) for word, tag in tags])
tree.pretty_print()
