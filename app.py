import os
from fileinput import filename


def create_file(filename):
    try:
        with open(filename, 'x') as f:
            print(f"File name {filename} is successfully created!")
    except FileExistsError:
        print(f"File name {filename} is already exists!")

    except Exception as E:
        print("An error occurred!")

def view_all_files():
    files = os.listdir()
    if not files:
        print("NO files found")
    else:
        print("The files in the directory :")
        for file in files:
            print(file)
def delete_file(filename):
    try:
        os.remove(filename)
        print(f'fil {filename} is deleted!')
    except FileNotFoundError:
        print(f'file {filename} does not exist')
    except Exception as E:
        print('An error occurred!')
def read_file(filename):
    try:
        with open('sample.txt', 'r') as f:
            content = f.read()
            print(f'file {filename} is read and content is: \n{content}')
    except FileNotFoundError:
        print(f'file {filename} does not exist')
    except Exception as E:
        print('An error occurred!')
def edit_file(filename):
    try:
        with open('sample.txt', 'a') as f:
            content = input('Enter new file content: ')
            f.write(content + '\n')
            print(f'file {filename} is edited!')
    except FileNotFoundError:
        print(f'file {filename} does not exist')
    except Exception as E:
        print('An error occurred!')
def main():
    while True:
        print("Welcome to FILE MANAGEMENT")
        print("1: Create an file")
        print("2: View all files")
        print("3: delete a file")
        print("4: read a file")
        print("5: Edit a file")
        print("6: Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            filename = input("Enter file name: ")
            create_file(filename)
        elif choice == '2':
            view_all_files()

        elif choice == '3':
            filename = input("Enter the file to delete")
            delete_file(filename)

        elif choice == '4':
            filename = input("Enter file name to read")
            read_file(filename)
        elif choice == '5':
            filename = input("Enter file name to edit")
            edit_file(filename)
        elif choice == '6':
            print("Thank you for using FILE MANAGEMENT")
            break
        else:
            print("INVALID SYNTAX")

if __name__ == '__main__':
    main()