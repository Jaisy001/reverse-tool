def reverse_text(text):
    result = ""
    i = len(text) - 1
    while i >= 0:
        result += text[i]
        i -= 1
    return result


def reverse_items(items):
    reversed_list = []
    i = len(items) - 1
    while i >= 0:
        reversed_list.append(items[i])
        i -= 1
    return reversed_list


def main():
    word = input("Enter a word or phrase: ")
    print("Reversed text:", reverse_text(word))

    raw_items = input("Enter items separated by commas: ")
    item_list = [x.strip() for x in raw_items.split(",") if x.strip()]
    print("Reversed items:", reverse_items(item_list))


if __name__ == "__main__":
    main()