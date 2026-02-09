def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    try:
        name, phone = args
        contacts[name] = phone
        return "Contact added."
    except:
        return "Incorrect data or not enough arguments"

def change_phone(args, contacts):
    try:
        name, phone = args
        contacts[name] = phone
        return "Contact changed."
    except:
        return "Incorrect data, not enough arguments or missing arguments."

def print_phone(args, contacts):
    try:
        return f"Phone: {contacts[args[0]]}"
    except:
        return "Not enough arguments or missing arguments."

def all_contact(contacts):
    all_list = []
    for key,value in contacts.items():
        all_list.append(f"Name: {key} phone: {value}")
    if all_list:
        return "\n".join(all_list)
    return "List is empty"

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_phone(args, contacts))
        elif command == "phone":
            print(print_phone(args, contacts))
        elif command == "all":
            print(all_contact(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
