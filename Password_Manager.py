import json
import random
import string
from datetime import datetime
from cryptography.fernet import Fernet
import os

def generatekey():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)
        print("🔑 Key generated and saved as key.key")

def loadkey():
    # if not os.path.exists("key.key"):
    #     generatekey()
    with open("key.key", "rb") as key_file:
        return key_file.read()

def encryptPassword(password):
    key = loadkey()
    f = Fernet(key)
    return f.encrypt(password.encode()).decode()

def decryptPassword(encrypted):
    key = loadkey()
    f = Fernet(key)
    return f.decrypt(encrypted.encode()).decode()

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
        'Password': encryptPassword(PasswordEntry),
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
        print(f"{i}. {entry['Website']} ({entry['Username']}) \n {decryptPassword(entry['Password'])}\n {entry['timestamp']}")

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
        print(f"{i}. {entry['Website']} ({entry['Username']}) \n {decryptPassword(entry['Password'])}\n {entry['timestamp']}")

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
                changed['Password'] = encryptPassword(EditPassword)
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

def StrongPassword():

    try:
        length = int(input("Enter password length (recommended 12+): "))
        if length < 6:
            print("Password too short! Use at least 6 characters.")
            return
        string_punctuation = "!@#$%^&*()-_=+[]{};:,.<>?/\\|"

        characters = string.ascii_letters + string.digits + string_punctuation

        password = ''.join(random.choice(characters) for _ in range(length))
        print(f"\n🔐 Your strong password: {password}\n")
        choice=input("do you want use this password? (y/n)")
        if choice == 'y':
            websiteEntry = input("Enter the website: ")
            usernameEntry = input("Enter the username: ")
            addData(websiteEntry, usernameEntry, password)
        if choice == 'n':
            return



    except ValueError:
        print("Invalid input!")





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
        StrongPassword()
    elif choice == '0':
        break