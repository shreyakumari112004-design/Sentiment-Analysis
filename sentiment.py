import re
positive_words = {"good", "like", "happy", "nice", "amazing", "great", "awesome", "love"}
negative_words = {"bad", "worse", "terrible", "awefull", "ugly", "hate"}
negation_words = {"not", "never", "no", "nither", "n't"}

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    a = text.split()
    return a

def sentiment(text):
    a = preprocess(text)
    c = 0
    n = False
    for i in a:
      if i in negation_words:
        n = True
      elif i in positive_words:
        if n == True:
            c = c - 1
            n = False
        else:
            c = c + 1
      elif i in negative_words:
        if n == True:
            c = c + 1
            n = False
        else:
            c = c - 1
    # These conditional statements should be outside the loop
    if c > 0:
        return "positve"
    elif c < 0:
        return "negative"
    else:
        return "neutral"
a = input ("Enter a Sentance")
b = sentiment(a)
print(b)
    

          
         
       
       
    
                        



