import re
import pandas as pd
from pathlib import Path
from nltk.stem import PorterStemmer, WordNetLemmatizer

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

words = ["studies", "running", "technologies", "students"]

results = []

for word in words:
    results.append({
        "Original Word": word,
        "Stemming": stemmer.stem(word),
        "Lemmatization": lemmatizer.lemmatize(word)
    })

df = pd.DataFrame(results)

output = Path(__file__).resolve().parent / "stemming_comparison.csv"

df.to_csv(output, index=False)

print("Comparison saved successfully!")
print(df.to_string(index=False))
print("File exists:", output.exists())