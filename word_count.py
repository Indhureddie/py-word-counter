def word_count(text):
    """
    Function to count the number of words in the given text.

    Parameters:
    text (str): The input text to be counted.

    Returns:
    int: The number of words in the input text.
    """

    words = text.split()  # Split the text into words
    return len(words)  # Return the count of words


def main():
    """
    Main function to handle user input and display word count.
    """

    print("Welcome to the Word Count Program!")

    # Prompting the user for input
    user_input = input("Please enter a sentence or paragraph: ")

    # Checking for empty input
    if not user_input.strip():
        print("Error: No input provided.")
    else:
        # Counting the words in the input
        count = word_count(user_input)
        print("Word count:", count)


if __name__ == "__main__":
    main()