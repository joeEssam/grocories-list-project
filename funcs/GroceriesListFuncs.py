def validate_item(item : str , groceriesList : list[str]) -> bool :
    return not (item in " " or item in groceriesList)

def add_item (item : str  , groceriesList : list[str]) -> None :
    groceriesList.append(item)
    print(f"the item {item} has been added")
    
def remove_item (item : str , groceriesList : list[str]) -> None :
    try :
        groceriesList.remove(item)
        print(f"the item {item} has been removed")
    except ValueError : 
        print(f'the item {item} is not in the groceries list')
    except Exception: print(f"new error encountered : {Exception} ")

def show_groceries_list (groceriesList : list[str]) -> None :
    if bool(groceriesList) :
        print('the groceries list is :')
        for index,item in enumerate(groceriesList , start= 1) :
            print(f"{index}- {item.capitalize()}")
    else : print("the groceries list is empty")