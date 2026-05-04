import json
import random
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load data
with open('intents.json') as file:
    data = json.load(file)

sentences = []
labels = []

# Prepare training data
for intent in data['intents']:
    for pattern in intent['patterns']:
        sentences.append(pattern)
        labels.append(intent['tag'])

# Convert text to numbers (TF-IDF)
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(sentences)

# Train model
model = LogisticRegression()
model.fit(X, labels)

# Chat function
def get_response(user_input):
    user_vec = vectorizer.transform([user_input])
    prediction = model.predict(user_vec)[0]

    for intent in data['intents']:
        if intent['tag'] == prediction:
            return random.choice(intent['responses'])

    return "Sorry, I didn't understand."

