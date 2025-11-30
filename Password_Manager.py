import json
from dataclasses import field
from datetime import datetime

def loadData():

    try:
        with open('data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def saveData(data):

    with open('data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

def addData(websiteEntry,UsernameEntry,PasswordEntry):
    data = loadData()
    entry = {
        'Website': websiteEntry,
        'Username': UsernameEntry,
        'Password': PasswordEntry,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    }
    data.append(entry)
    saveData(data)
    print("✅ Data added successfully!")

def showPasswords():
    data = loadData()
    if not data:
        print('i dont have data yet')
        return
    for i, entry in enumerate(data, 1):
        print(f"{i}. {entry['Website']} ({entry['Username']}) \n {entry['Password']}\n {entry['timestamp']}")

def searchUsername(username):
    data = loadData()
    resultByUser = []
    for i, entry in enumerate(data, 1):
        if entry['Username'] == username:
            resultByUser.append(entry)
    for i, entry in enumerate(resultByUser, 1):
        print(f"{i}. {entry['Website']} ({entry['Username']}) \n {entry['Password']}\n {entry['timestamp']}")



def searchWebsite(website):
    data = loadData()
    resultByWebsite = []
    for i, entry in enumerate(data, 1):
        if entry["Website"] == website:
            resultByWebsite.append(entry)
    for i, entry in enumerate(resultByWebsite, 1):
        print(f"{i}. {entry['Website']} ({entry['Username']}) \n {entry['Password']}\n {entry['timestamp']}")

def search(feild,text):
    # data = loadData()
    if feild == 'website'or feild == '1':
        searchWebsite(text)
    elif feild == 'username'or feild == '2':
        searchUsername(text)

def edit():
    data = loadData()
    if not data:
        print('i dont have data yet')
        return
    showPasswords()
    try:
        choice = int(input("Enter your selection: "))
        if 1 <= choice <= len(data):
            changed = data[choice - 1]

            print('\n1.Cahnge the Website')
            print('2.Change the Username')
            print('3.Change the Password')
            selectSection = input('What would you like to do?')

            if selectSection == '1':
                EditText = input("Enter the new Website: ")
                old = changed['Website']
                changed['Website'] = EditText
                saveData(data)
                print(f"Task updated: '{old}' → '{EditText}'")
            elif selectSection == '2':
                EditUsername = (input("Enter the new Username: "))
                old = changed['Username']
                changed['Username'] = EditUsername
                saveData(data)
                print(f'Username updated: {old} → {EditUsername}')
            elif selectSection == '3':
                # categoryData=categoryDataLoad()
                EditPassword = input("Enter the new Password: ")
                old = changed['Password']
                changed['Password'] = EditPassword
                saveData(data)
                print(f'Password updated: {old} in {EditPassword}')
    except ValueError:
        print('Invalid input')

def Delete():
    data = loadData()
    if not data:
        print('i dont have data yet')
        return
    showPasswords()
    try:
        choice = int(input("Enter your selection: "))
        if 1 <= choice <= len(data):
             DeleteEntry=data.pop(choice - 1)
             saveData(data)
             print(f"Task deleted: {DeleteEntry['Website']}-{DeleteEntry['Username']}")
    except ValueError:
        print('Invalid input')



while True:
    print('\n1.Add new password')
    print('2.Show all passwords')
    print('3.Search')
    print('4.Edit')
    print('5.Delete')
    print('6.Generate strong password')
    print('0.Exit')

    choice = input('Enter your choice: ')
    if choice == '1':
        websiteEntry= input('Enter your Website: ')
        usernameEntry=input('Enter your Username: ')
        PasswordEntry=input('Enter your Password: ')
        addData(websiteEntry,usernameEntry,PasswordEntry)

    elif choice == '2':
        showPasswords()
    elif choice == '3':
        print('\n1.website ')
        print('2.username ')
        feild=input('search by website or username?')
        choiceby = input('Enter your subject: ')
        search(feild,choiceby)

    elif choice == '4':
        edit()
    elif choice == '5':
        Delete()
    elif choice == '6':
        ''
    elif choice == '0':
        break