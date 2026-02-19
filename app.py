from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__)

# ----- Train Model -----
data = pd.read_csv("spam.csv")
X = data["v2"]
y = data["v1"].map({"ham":0, "spam":1})

vectorizer = CountVectorizer()
X_vec = vectorizer.fit_transform(X)

model = MultinomialNB()
model.fit(X_vec, y)

# ----- Routes -----
@app.route("/", methods=["GET","POST"])
def home():
    result = None

    if request.method == "POST":
        text = request.form["email_text"]
        vec = vectorizer.transform([text])
        pred = model.predict(vec)[0]
        result = "SPAM" if pred else "NOT SPAM"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
