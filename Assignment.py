import time

def populate_list(list_name):
    """
    Prompts the user to enter inputs until they are 'through',
    populating and returning a list.
    """
    current_list = []
    print(f"\n--- Populating {list_name} ---")
    while True:
        # a. Prompt for input
        user_input = input("Enter an item: ")
        current_list.append(user_input)

        # a. Ask if they are through
        is_through = input("Are you through? (yes/no): ").strip().lower()

        if is_through == 'yes':
            break
        elif is_through != 'no':
            print("Invalid input. Please enter 'yes' or 'no'. Continuing...")

    print(f"{list_name} created: {current_list}")
    return current_list

def create_dictionary_from_lists():
    """
    Main function to populate two lists, check their lengths,
    and create a dictionary if the lengths match.
    """
    # a. and b. Populate list1 and list2
    list1 = populate_list("list1 (Keys)")
    list2 = populate_list("list2 (Values)")

    # c. Check if the length of the lists is the same
    if len(list1) != len(list2):
        print('\n----------------------------------------')
        print('🚨 length of lists don\'t match. The program will now terminate.')
        print(f'list1 length: {len(list1)}, list2 length: {len(list2)}')
        print('----------------------------------------')
        return # Terminate the function/program
    else:
        # d. If both lengths match
        print('\n----------------------------------------')
        print('✅ lengths match. Proceeding', end='')
        # Print three periods one second apart
        for _ in range(3):
            time.sleep(1)
            print('.', end='', flush=True) # flush=True ensures the output is printed immediately
        print() # Newline after the periods
        print('----------------------------------------')

        # e. Create a dictionary from both lists
        # zip() pairs the elements, and dict() converts the pairs to a dictionary
        result_dictionary = dict(zip(list1, list2))

        print('\n--- Final Result ---')
        print(f"List 1 (Keys): {list1}")
        print(f"List 2 (Values): {list2}")
        print(f"Combined Dictionary: {result_dictionary}")
        print('--------------------')

# Execute the main function
if __name__ == "__main__":
    create_dictionary_from_lists()