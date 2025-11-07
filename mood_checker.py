
import random

def get_mood(sentence):
    sentence = sentence.lower()
    positive_keywords = ["happy", "joy", "good", "great", "awesome", "love", "excited", "fantastic", "wonderful"]
    negative_keywords = ["sad", "unhappy", "bad", "terrible", "hate", "angry", "frustrated", "stressed", "depressed"]

    for keyword in positive_keywords:
        if keyword in sentence:
            return "positive"
    for keyword in negative_keywords:
        if keyword in sentence:
            return "negative"
    return "neutral"

def get_quote(mood):
    positive_quotes = [
        "The best way to predict the future is to create it.",
        "Happiness is not something ready made. It comes from your own actions.",
        "Keep your face always toward the sunshine—and shadows will fall behind you."
    ]
    negative_quotes = [
        "Even the darkest night will end and the sun will rise.",
        "The only way out of the labyrinth of suffering is to forgive.",
        "It is during our darkest moments that we must focus to see the light."
    ]
    neutral_quotes = [
        "The journey of a thousand miles begins with a single step.",
        "The only true wisdom is in knowing you know nothing.",
        "Life is what happens when you're busy making other plans."
    ]

    if mood == "positive":
        return random.choice(positive_quotes)
    elif mood == "negative":
        return random.choice(negative_quotes)
    else:
        return random.choice(neutral_quotes)

def main():
    print("Welcome to the Mood Checker!")
    while True:
        user_sentence = input("Please enter a sentence (or type 'exit' to quit): ")
        if user_sentence.lower() == 'exit':
            print("Goodbye!")
            break

        mood = get_mood(user_sentence)
        quote = get_quote(mood)

        print(f"It seems you are feeling: {mood.capitalize()}")
        print(f"Here's a quote for you: {quote}")
        print("-" * 30)

if __name__ == "__main__":
    main()
