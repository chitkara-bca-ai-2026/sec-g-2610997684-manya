def get_document_statistics(filename):
    with open(filename, "r") as file:
        text = file.read()

    lines = text.splitlines()
    words = text.split()
    characters = len(text)

    line_count = len(lines)
    word_count = len(words)
    char_count = characters

    return line_count, word_count, char_count

def display_document(filename):
    with open(filename, "r") as file:
        print("Document Content:")

        for line_no, line in enumerate(file, start=1):
            print(line_no, "|", line.strip())


# Main program
filename = "document.txt"

while True:
    print("DOCUMENT STATISTICS TOOL")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        line_count, word_count, char_count = get_document_statistics(filename)

        print("\n========== DOCUMENT REPORT ==========")
        print("Target File     :", filename)
        print("Total Lines     :", line_count)
        print("Total Words     :", word_count)
        print("Total Characters:", char_count)

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("Thank you for using Document Statistics Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
