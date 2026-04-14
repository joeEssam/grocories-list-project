import sys
from funcs import UI
from funcs import GroceriesListFuncs

def main() -> int : 
    groceries_list : list[str] = []
    print('welcome to groceries \n')
    print('='*40)
    

        
    while True :
        UI.show_instructions
        
        choice = UI.get_user_choice()
        if not UI.validate_choice(choice) :
                print('invalid choice . please choose 1 , 2 , 3 or 0')
                continue
        else :  
            choice = int(choice)
            
            if choice == 1 :
                item = input("what is the item you wanna add : ").lower().strip()
                if GroceriesListFuncs.validate_item(item,groceries_list) :
                    GroceriesListFuncs.add_item(item,groceries_list)
                else : 
                    print('invalid item (it is just empty spaces or already in the list)')
            elif choice == 2 :
                item = input("what is the item you wanna remove : ").lower().strip()
                GroceriesListFuncs.remove_item(item,groceries_list)
                
            elif choice == 3 : 
                GroceriesListFuncs.show_groceries_list(groceries_list)
            elif choice == 0 : 
                print("="*40)
                print('thank you for using groceries list program')
                print('exiting the program')
                break
            else : 
                print("unknown input . exiting the program")
                break
    
    return 0
    



if __name__ == "__main__" :
    sys.exit(main())