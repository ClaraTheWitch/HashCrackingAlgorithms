# Dictionary Crack
# Author: Clara Siefke
# Last Modified: October 25th 2025
# Summary: Provides a function which takes a list of hashes as input and
#   outputs a list of the corresponding passwords. It accepts hash functions
#   from the hashlib module. By default, it uses a password dictionary
#   PasswordDictionary.txt created by Peter Staev. However, users may also
#   input their own dictionary as a text file.
# Password Dictionary: https://gist.github.com/PeterStaev/e707c22307537faeca7bb0893fdc18b7

# MODULES
import hashlib

# dictionaryCrack()
# @param hash  string representing a hash
# @param hfunc  string representing the name of the function from hashlib used
#   to get the hash value
# @param dictionary  a textfile containing the passwords to check.
#   PasswordDictionary.txt by default
# @return  the password which generates the given hash
def dictionaryCrack(hash, hfunc, dictionary = "PasswordDictionary.txt"):

    with open(str(dictionary), "rt") as file:
        for password in file:
            h = hashlib.new(str(hfunc))
            h.update(str(password)[:len(password)-1].encode())
            if(h.hexdigest() == str(hash)):
                return str(password)[:len(password)-1]
    return "not found"

# dictionaryCrack()
# @param hashlist  array of strings representing a hash
# @param hfunc  string representing the name of the function from hashlib used
#   to get the hash value
# @param dictionary  a textfile containing the passwords to check. PasswordDictionary.txt by default
# @return  the array of passwords which generate the given hashes
def dictListCrack(hashList, hfunc, dictionary = "PasswordDictionary.txt"):

    for i in range(0, len(hashList)):
        hashList[i] = dictionaryCrack(str(hashList[i]), str(hfunc), dictionary)

    return hashList