# SIMPLE SHOPPING LIST MANAGER 

# create a shopping list
shopping_list = []

#create add item function
def add_item(item):
    shopping_list.append(item)
    print(f"Item has been successfully added. {shopping_list} ")

#create remove item function
def remove_item(item):
    if item in shopping_list:
        shopping_list.remove(item)
        print(f"The item has been removed. {shopping_list} ")
    else:
        print(f"This item doesn't exist in the list. {shopping_list}")

#create view list function
def view_list():
    for items in shopping_list:
        print(items)


# ask user if they would like to add, remove or view the items in the list

while True:
    try:
        action = int(input(" Please choose an action to perform. 1 = add item, 2 = remove item, 3 = view list, 4 = exit "))
         # matching case
        match action: 
            case 1:
                item_to_add = input(" Please input the item that you would like to add to your list ").upper()
                add_item(item_to_add)
            case 2:
                item_to_remove = input(" Please input the item you want to remove from the list ").upper()
                remove_item(item_to_remove)
            case 3:
                print("These are the items currently in your shopping list")
                view_list()
            case 4:
                print("Exiting. Thank you for using the shopping list.")
                break
            case _:
                print("Invalid action!")
    except ValueError:
        print("Choose a valid action. 1, 2, 3 or 4. ")