import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

print("Training spam model...")

# Load dataset
data = pd.read_csv("spam.csv")

X = data["v2"]
y = data["v1"].map({"ham":0, "spam":1})

# Convert text to numbers
vectorizer = CountVectorizer()
X_vec = vectorizer.fit_transform(X)

# Train model
model = MultinomialNB()
model.fit(X_vec, y)

print("Model ready ✅")

# Live loop
while True:
    msg = input("\nEnter email text (type quit to stop): ")

    if msg.lower() == "quit":
        break

    vec = vectorizer.transform([msg])
    pred = model.predict(vec)[0]

    if pred == 1:
        print("🚨 SPAM")
    else:
        print("✅ NOT SPAM")
