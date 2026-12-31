from cryptography.fernet import Fernet

'''tutorial from Tech with Tim'''

'''def write_key():
    key = Fernet.generate_key()  # wb stands for write byte
    with open("key.key", "wb") as key_file:  
        key_file.write(Fernet.generate_key())'''

#write_key() 
 
# calling this again overwrites the old key and this'll crash. 
# comment out after key.key is created

def load_key():
    file = open("key.key", 'rb') #rb is read byte
    result = file.read()
    file.close() # if we don't use with open(), we have to manually close it back
    return result

key = load_key()
fer = Fernet(key)

def view_pwd():
    with open("passwords.txt", "r") as f:
        for line in f.readlines():
           data = line.rstrip()  #rstrip is to trim off the \n in each line
           user, psword = data.split('|')
           print(f"Username: {user} | Password: {fer.decrypt(psword.strip().encode()).decode()}")

def add_pwd():
    name = input("Account name: ")
    password = input("Password: ")

    #with open() opens a file. 1st is file name and 2nd is mode.
    # w for write, which creates or overwrite. r for read only, which raises an error if the file isn't found
    # and a for append, which creates new one or appends if the file already exists (most flexible one)
    with open("passwords.txt", 'a') as f:
        f.write(name + ' | ' + fer.encrypt(password.encode()).decode() + '\n')

while True:
    mode = input("What would you like to do? View or add password? (Enter view/add/or q to quit) ").lower()
    if mode == 'q':
        break
    if mode == 'view':
        view_pwd()
    elif mode == 'add':
        add_pwd()
    else:
        print("Invalid input. Check your spelling and try again.")
        continue
