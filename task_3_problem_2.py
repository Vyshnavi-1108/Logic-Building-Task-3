# Search Query Keyword Analysis
# query as input
query = "Buy mobile phone buy phone online"
# converting query to lowercase
query = query.lower()
# removing punctuation in query
for symbol in [",", ".", "!", "?", ";", ":"]:
    query = query.replace(symbol, "")
# spliting into seperate words
words = query.split()
# counting frequency
word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# for storing the keywords which search morethan one
repeated_keywords = {}
for word, count in word_count.items():
    if count > 1:
        repeated_keywords[word] = count
print(repeated_keywords)
