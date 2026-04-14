def validate_choice(choice : str) -> bool :
    return choice in ['1','2','3','0']

def get_user_choice () -> int : 
        return input("Choose (1 / 2 / 3 / 0): ").lower().strip()

def show_instructions () -> None :
    print('='*40)
    print("1 -> To add an item")
    print("2 -> To remove an item")
    print("3 -> To list all items")
    print("0 -> To exit the program")
    print('='*40)