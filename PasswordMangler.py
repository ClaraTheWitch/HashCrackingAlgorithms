# Password Mangler
# Author: Clara Siefke
# Last Modified: October 29th 2025
# Summary: Provides a function which takes a password dictionary and a python
#   dictionary mapping characters to common substitutions, and creates a file
#   containing mangled versions of those passwords.

# __removeDuplicates()
# @param array  an array
# @return  the given array with all duplicates removed
def __removeDuplicates(array):
    return list(set(array))

# manglePassword()
# @param password  string representing the password to mangle
# @param substitutions  a python dictionary mapping characters to arrays of substitutions
def manglePassword(password, substitutions):

    passwords = [password]

    for m in passwords:
        for character in substitutions:
            if m.find(str(character)) != -1:
                for i in range(len(substitutions[character])):
                    passwords.append(m.replace(str(character),
                                               str(substitutions[character][i])))

    passwords = __removeDuplicates(passwords)

    return passwords

# mangledDictionary()
# @param dictionary  password dictionary as a text file
# @param substitutions  python dictionary mapping characters to arrays of
#   substitutions
def mangleDictionary(dictionary, substitutions):
    with open("Mangled" + str(dictionary), "a") as newFile:
        with open(dictionary) as oldFile:
            for line in oldFile:
                for password in manglePassword(line[:len(line)-1],
                                               substitutions):
                    newFile.write(password + "\n")