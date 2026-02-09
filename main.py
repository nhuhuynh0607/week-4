import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

# 1. INPUT TEXT
text = """Hi! My name is Như Huỳnh.I am 20 years old, a student from HCM City, Vietnam @ HCMU.
I enjoy coding in Python, exploring NLP, and solving problems! Reach me anytime via email: vothinhuhuynh0607@gmail.com."""

print("\n=== INPUT TEXT ===")
print(text)

# 2. TOKENIZATION
tokens = word_tokenize(text)
print("\n=== TOKENIZATION ===")
print(tokens)

# 3. LOWERCASING
tokens_lower = [word.lower() for word in tokens]
print("\n=== LOWERCASE ===")
print(tokens_lower)

# 4. STOPWORD REMOVAL
stop_words = set(stopwords.words('english'))
tokens_no_stop = [word for word in tokens_lower if word.isalnum() and word not in stop_words]
print("\n=== STOPWORD REMOVAL ===")
print(tokens_no_stop)

# 5. PUNCTUATION REMOVAL (already mostly removed above)

# 6. STEMMING
stemmer = PorterStemmer()
stemmed = [stemmer.stem(word) for word in tokens_no_stop]
print("\n=== STEMMING ===")
print(stemmed)

# 7. LEMMATIZATION
lemmatizer = WordNetLemmatizer()
lemmatized = [lemmatizer.lemmatize(word) for word in tokens_no_stop]
print("\n=== LEMMATIZATION ===")
print(lemmatized)

# 8. TEXT NORMALIZATION (combined result)
normalized_text = " ".join(lemmatized)
print("\n=== NORMALIZED TEXT ===")
print(normalized_text)

# 9. REGEX-BASED EXTRACTION (Name, Age, Email)

# Extract Name (after "My name is")
name_pattern = r"My name is ([A-Za-z\s_]+)"
name_match = re.search(name_pattern, text)
name = name_match.group(1) if name_match else "Not found"

# Extract Age (number before "years old")
age_pattern = r"(\d+)\s+years old"
age_match = re.search(age_pattern, text)
age = age_match.group(1) if age_match else "Not found"

# Extract Email
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
email_match = re.search(email_pattern, text)
email = email_match.group(0) if email_match else "Not found"

print("\n=== REGEX EXTRACTION ===")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Email: {email}")


