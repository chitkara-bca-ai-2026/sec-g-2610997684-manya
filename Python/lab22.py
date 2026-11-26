def search_keyword(filename, keyword):
    count = 0

    with open(filename, "r") as file:
        for line_no, line in enumerate(file, start=1):
            if keyword.lower() in line.lower():
                matches = line.lower().count(keyword.lower())
                count += matches
                print("Line", line_no, ":", line.strip())

    print("Total occurrences found:", count)

def display_document(filename):
    with open(filename, "r") as file:
        print("Full Report Document:")

        for line in file:
            print(line.strip())

filename = "report.txt"

while True:
    print("KEYWORD SEARCH UTILITY")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        keyword = input("Enter the keyword you want to search: ")
        search_keyword(filename, keyword)

    elif choice == "2":
        display_document(filename)

    elif choice == "3":
        print("Thank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")
