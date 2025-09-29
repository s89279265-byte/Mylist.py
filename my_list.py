print(">>> my_list module loaded")

# my_list.py

# القائمة الرئيسية
my_list = []

def add_items(my_list):
    choice = int(input("Enter 1 to add multiple items, 0 to add one item: "))

    if choice == 1:  # إدخال أكثر من عنصر
        items = input("Enter items separated by space: ").split()
        for item in items:
            if len(item) < 3:
                print(f"'{item}' rejected: less than 3 characters")
                print('_________________-__')
            elif "product" not in item.lower():  # التحقق من وجود كلمة product
                print(f"'{item}' rejected: must contain the word 'product'")
                print('_________________-__')
            else:
                my_list.append(item)
                print(f"'{item}' added successfully")
                print('_________________-__')

    elif choice == 0:  # إدخال عنصر واحد
        item = input("Enter item: ")
        if len(item) < 3:
            print("Rejected: less than 3 characters")
            print('_________________-__')
        elif "product" not in item.lower():
            print("Rejected: must contain the word 'product'")
            print('_________________-__')
        else:
            my_list.append(item)
            print(f"'{item}' added successfully")
            print('_________________-__')

    else:
        print("Invalid choice")
        print('_________________-__')
    print("Current List:", my_list)   

# عرض القائمة
def show_list(my_list):
    if len(my_list) == 0:
        print('There is nothing on menu ')
    else:
        print('Contents list:')
        shown = []
        for item in my_list:
            if item not in shown:
                count = my_list.count(item)
                print(f'{item}: {count}')
                shown.append(item)

# حذف عنصر
def remove_item(my_list, item):
    if item in my_list:
        my_list.remove(item)
        print('The deletion process is complete ')
    else:
        print('Item not in list ')

# تشغيل تفاعلي فقط لو الملف انشغل لحاله
if __name__ == "__main__":
    while True:
        print('    Available commands   : ')
        print('_________________-__')
        print('Enter 0 : exit ')
        print('Enter 1 : add item ')
        print('Enter 2 : show list ')
        print('Enter 3 : remove item in list ')
        print('_________________-__')
        choice = int(input('ENTER the transaction number: '))
        if choice == 0:
            print('Exiting....')
            break
        elif choice == 1:
            add_items(my_list)
        elif choice == 2:
            if len(my_list) == 0:
                print('The list is empty ')
            else:
                show_list(my_list)    
        elif choice == 3:
            if len(my_list) == 0:
                print('The list is empty ')
            else:
                item = input('Enter item to remove : ')
                remove_item(my_list, item) 
        else:
            print('Try again ')
