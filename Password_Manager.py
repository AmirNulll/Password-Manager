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

    print(resultByUser)


def searchWebsite(website):
    data = loadData()
    resultByWebsite = []
    for i, entry in enumerate(data, 1):
        if entry["Website"] == website:
            resultByWebsite.append(entry)
    print(resultByWebsite)

def search(feild,text):
    # data = loadData()
    if feild == 'website'or feild == '1':
        searchWebsite(text)
    elif feild == 'username'or feild == '2':
        searchUsername(text)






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
        ''
    elif choice == '5':
        ''
    elif choice == '6':
        ''
    elif choice == '0':
        break