from pathlib import Path

def readfileandfolder():
    path=Path("")
    items=list(path.rglob("*"))
    for i, items in enumerate (items):
        print(f"{i+1}:{items}")




def createfile():
    try:
    
        readfileandfolder()
        name=input("please tell your file name:- ")
        p=Path(name)
        if not p.exists():
           with open(p,"w") as fs:
             data = input("What you want write in this file:- ")
             fs.write(data)

           print(F"FILE CREATED SUCCESSFULLY")
        else:
            print("This file already exist")
  
    except Exception as err:
        print(f"An error occured as {err}")

def readfile():
    try:
        readfileandfolder()
        name = input("which file you want to :")
        p= Path(name)
        if p.exists() and p.is_file():
            with open(p,"r") as fs:
                data = fs.read()
            print(data)
            print("Readed successfully")
        else:
            print("the file does not exist")
    except Exception as err:
        print(f"there is an exception as {err}")

def updatefile():
    try:
        readfileandfolder()
        name = input("Which file you want to update :")
        p=Path(name)
        if p.exists() and p.is_file():
            print("press 1 for changing the name of you file")
            print("press 2 for over writing the data")
            print("press 3 for appending some content in your file")
            
            res = int(input("tell your response :- "))

            if  res == 1:
                name2=input("tell your new file name")
                p2=Path(name2)
                p.rename(p2)
            if res == 2:
                with open(p,"w") as fs:
                    data = input("tell what you  to write :-")
                    fs.write(data)
            if res ==3 :
                 with open(p,"a") as fs:
                    data = input("tell what you want to append :-")
                    fs.write(""+data)
    except Exception as err:
        print(f"an error occured as {err}")

def deletefile():
    try:
        readfileandfolder()
        name=input("which file you want delete :-")
        p=Path(name)

        if p.exists() and p.is_file():
            p.unlink()

            print("file removes successfully")
        else:
            print("No such file exist")
    except Exception as err:
        print(f"an error occured as {err}")




print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for updating a file")
print("Press 4 for deletion a file")

check = int(input("Please tell your response :- "))

if check == 1:
    createfile()
if check == 2:
    readfile()
if check == 3:
    updatefile()
if check  == 4:
    deletefile()