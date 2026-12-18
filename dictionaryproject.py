dictionary = {
    "apple": "A sweet fruit",
    "computer": "An electronic device",
    "python": "A programming language",
    "beautiful": "Pleasing to the senses",
    "happy": "Feeling pleasure or joy"
}

while True:

    print("\n===== MY DICTIONARY =====")
    print("1. Search Word")
    print("2. Add Word")
    print("3. Delete Word")
    print("4. Display All Words")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        word = input("Enter word to search: ").lower()

        if word in dictionary:
            print("Meaning:", dictionary[word])
        else:
            print("Word not found!")

    elif choice == "2":
        word = input("Enter new word: ").lower()
        meaning = input("Enter meaning: ")

        dictionary[word] = meaning
        print("Word added successfully!")

    elif choice == "3":
        word = input("Enter word to delete: ").lower()

        if word in dictionary:
            del dictionary[word]
            print("Word deleted successfully!")
        else:
            print("Word not found!")

    elif choice == "4":
        print("\nAvailable Words:")

        for word, meaning in dictionary.items():
            print(word, ":", meaning)

    elif choice == "5":
        print("Thank you for using My Dictionary!")
        break

    else:
        print("Invalid choice!")