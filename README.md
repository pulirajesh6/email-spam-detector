# 📧 Email Spam Detection Web Application

A Machine Learning based Email Spam Detection System built using Python, Flask, and Scikit-learn.

This project classifies email messages as **SPAM** or **NOT SPAM** using Natural Language Processing (NLP) and a supervised machine learning model.

---

## 🚀 Features

- Real-time email spam detection
- Web-based user interface (HTML + CSS)
- Machine Learning classification model
- Spam probability percentage display
- Full-stack integration (Frontend + Backend)
- Clean and professional UI design

---

## 🧠 Machine Learning Details

This project uses:

- Supervised Learning
- Text Classification
- Natural Language Processing (NLP)
- Count Vectorization
- Multinomial Naive Bayes / Logistic Regression

### Model Workflow:

1. Load dataset (spam.csv)
2. Convert text into numerical features using CountVectorizer
3. Train classification model
4. Predict whether email is spam or not
5. Display prediction with confidence score

---

## 🏗️ Project Structure

```
email-spam-detector
│── app.py
│── spam.csv
│── README.md
│
├── templates
│     └── index.html
│
└── static
      └── style.css
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/pulirajesh6/email-spam-detector.git
cd email-spam-detector
```

### 2️⃣ Install Dependencies

```bash
pip install flask pandas scikit-learn
```

### 3️⃣ Run the Application

```bash
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 📊 Example Usage

### Input:
```
Congratulations! You have won a free prize.
```

### Output:
```
SPAM
Confidence: 89%
```

---

## 🛠 Technologies Used

- Python
- Flask
- Scikit-learn
- Pandas
- HTML
- CSS
- Git & GitHub

---

## 📈 Future Improvements

- Use larger dataset (Kaggle SMS Spam Collection)
- Deploy to cloud (Render / Railway)
- Add user authentication
- Add message history tracking
- Improve model accuracy with advanced NLP techniques

---

## 🌐 Deployment

This project can be deployed on:

- Render
- Railway
- PythonAnywhere
- Replit

After deployment, it can be accessed from any device via a public URL.

---

## 👨‍💻 Author

**Pulirajesh6**

GitHub: https://github.com/pulirajesh6

---

## 📜 License

This project is for educational and learning purposes.


