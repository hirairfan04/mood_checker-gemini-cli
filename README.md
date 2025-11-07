# Mood Checker Program

This is a simple Python program that acts as a mood checker. It takes a sentence from the user, attempts to determine the mood of the sentence (positive, negative, or neutral) based on keywords, and then provides a suitable motivational or inspirational quote.

## How to Run

1.  **Save the file:** Save the provided Python code as `mood_checker.py` in a directory of your choice.

2.  **Open a terminal or command prompt:** Navigate to the directory where you saved `mood_checker.py`.

3.  **Run the program:** Execute the following command:
    ```bash
    python mood_checker.py
    ```

4.  **Interact with the program:** The program will prompt you to enter a sentence. Type your sentence and press Enter. It will then display the detected mood and a corresponding quote.

5.  **Exit:** To exit the program, type `exit` when prompted for a sentence and press Enter.

## Example Usage

```
Welcome to the Mood Checker!
Please enter a sentence (or type 'exit' to quit): I am feeling great today!
It seems you are feeling: Positive
Here's a quote for you: The best way to predict the future is to create it.
------------------------------
Please enter a sentence (or type 'exit' to quit): I had a terrible day.
It seems you are feeling: Negative
Here's a quote for you: Even the darkest night will end and the sun will rise.
------------------------------
Please enter a sentence (or type 'exit' to quit): The sky is blue.
It seems you are feeling: Neutral
Here's a quote for you: The journey of a thousand miles begins with a single step.
------------------------------
Please enter a sentence (or type 'exit' to quit): exit
Goodbye!
```

## How it Works

*   **Mood Detection:** The `get_mood` function analyzes the input sentence for predefined positive and negative keywords. If a positive keyword is found, the mood is classified as "positive". If a negative keyword is found, it's classified as "negative". If neither is found, it defaults to "neutral".
*   **Quote Selection:** The `get_quote` function selects a random quote from a list of quotes appropriate for the detected mood.

## Customization

You can easily customize the program by:

*   **Adding more keywords:** Modify the `positive_keywords` and `negative_keywords` lists in the `get_mood` function to improve mood detection.
*   **Adding more quotes:** Expand the `positive_quotes`, `negative_quotes`, and `neutral_quotes` lists in the `get_quote` function with your favorite quotes.
