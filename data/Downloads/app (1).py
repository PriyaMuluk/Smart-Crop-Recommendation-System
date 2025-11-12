from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import re
import string
from urllib.parse import urlparse
from tldextract import extract

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Load and preprocess the dataset
# Load the CSV and handle the column with extra space (' MESSAGE')
data = pd.read_csv('spam.csv', encoding='latin-1')

# Step 1: Fix column names by stripping whitespace
data.columns = data.columns.str.strip()

# Ensure we are using only the necessary columns ('LABEL' and 'MESSAGE')
data = data[['LABEL', 'MESSAGE']]

# Remove any rows with missing values in 'LABEL' or 'MESSAGE'
data.dropna(subset=['LABEL', 'MESSAGE'], inplace=True)

# Ensure consistent label values (e.g., 'spam' and 'ham')
data['LABEL'] = data['LABEL'].map({'spam': 1, 'ham': 0})

# Vectorize the messages
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(data['MESSAGE'])
y = data['LABEL']

# Train a Naive Bayes classifier
classifier = MultinomialNB()
classifier.fit(X, y)

# Expanded spam check lists
spam_keywords_list = [
    "free money", "earn cash", "winner", "prize", "free gift", "claim your prize",
    "urgent", "limited time offer", "buy now", "risk-free", "congratulations",
    "free access", "act now", "exclusive deal", "click here", "offer expires",
    "100% free", "get paid", "guaranteed", "free consultation"
]

suspicious_links_list = [
    "bit.ly", "tinyurl.com", "goo.gl", "t.co", "ow.ly", "shorturl.at", 
    "rebrand.ly", "shorte.st", "snip.ly", "adf.ly", "j.mp", "buff.ly", 
    "is.gd", "cutt.ly", "zurl.co", "linktr.ee", "clicky.me", "click2sell.eu",
    "bit.do", "q.gs", "clck.ru"
]

personal_info_requests_list = [
    "social security number", "credit card number", "bank account number", 
    "password", "PIN", "security code", "account number", "tax ID", 
    "driver's license number", "routing number", "personal identification number", 
    "SSN", "date of birth", "mother's maiden name", "address", "telephone number", 
    "email address", "security question", "medical records", "biometric data","bank account", "routing number", "account details"
]

urgency_keywords_list = [
    "urgent action required", "immediate response needed", "act now", 
    "limited time", "last chance", "deadline approaching", "response required", 
    "time-sensitive", "urgent request", "immediate attention", "act fast", 
    "instant", "quickly", "now or never", "important information", 
    "limited offer", "final notice", "expires soon", "don't miss out", 
    "hurry up"
]

# Helper function to extract domains from URLs
def extract_domains(message):
    """Extract all domains from a message"""
    urls = re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', message)
    domains = []
    for url in urls:
        domain_info = extract(url)
        domains.append(f"{domain_info.domain}.{domain_info.suffix}")
    return domains

# Function to check for suspicious links
def check_suspicious_links(message):
    """Check if the message contains suspicious shortened URLs"""
    extracted_domains = extract_domains(message)
    for domain in extracted_domains:
        if domain in suspicious_links_list:
            return True
    return False

# Heuristic spam checks
def check_spam_keywords(message):
    message = message.lower()
    for keyword in spam_keywords_list:
        if keyword in message:
            return True
    return False

def check_unusual_characters(message):
    return any(char not in string.printable for char in message)

def check_personal_info_request(message):
    message = message.lower()
    return any(keyword in message for keyword in personal_info_requests_list)

def check_urgency(message):
    message = message.lower()
    return any(keyword in message for keyword in urgency_keywords_list)

def check_message_length(message):
    min_length = 10
    max_length = 500
    length = len(message)
    return length < min_length or length > max_length

def check_unsubscribe_link(message):
    return "unsubscribe" in message.lower()

# Adjusted scoring function
def check_spam_heuristics(message):
    score = 0
    factors = []

    if check_spam_keywords(message):
        score += 1
        factors.append("Spam-related keywords detected.")
    if check_suspicious_links(message):
        score += 3
        factors.append("Suspicious links detected.")
    if check_unusual_characters(message):
        score += 2
        factors.append("Unusual characters found.")
    if check_message_length(message):
        score += 1
        factors.append("Message length is unusual.")
    if check_personal_info_request(message):
        score += 4
        factors.append("Personal information request detected.")
    if check_urgency(message):
        score += 2
        factors.append("Urgency detected in the message.")
    if check_unsubscribe_link(message):
        score += 1
        factors.append("Unsubscribe link found.")
    
    return score, factors

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    message = request.form['message']
    
    # Step 1: Naive Bayes Prediction
    message_vec = vectorizer.transform([message])
    nb_prediction = classifier.predict(message_vec)[0]

    # Step 2: Heuristic spam check
    score, factors = check_spam_heuristics(message)

    # Final spam decision
    is_spam = (nb_prediction == 1 or score >= 4)

    if is_spam:
        return redirect(url_for('why', message=message, spam=is_spam, nb_prediction=nb_prediction, factors=factors))
    else:
        flash('This message is classified as NOT SPAM. You can check another message.', 'success')
        return render_template('index.html', message=message, nb_prediction=nb_prediction, factors=factors, spam=is_spam)

@app.route('/why')
def why():
    message = request.args.get('message', '')
    spam = request.args.get('spam') == 'True'
    nb_prediction = request.args.get('nb_prediction')
    factors = request.args.getlist('factors')

    return render_template('why.html', factors=factors, message=message, spam=spam, nb_prediction=nb_prediction)

# Feedback route to collect user feedback
@app.route('/feedback', methods=['POST'])
def feedback():
    message = request.form['message']
    label = request.form['label']

    # Store feedback in CSV
    feedback_data = pd.DataFrame([[message, label]], columns=['message', 'label'])
    feedback_data.to_csv('user_feedback.csv', mode='a', header=False, index=False)

    flash('Your feedback has been recorded. Thank you!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
