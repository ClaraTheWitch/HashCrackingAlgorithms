# Dictionary Crack
# Author: Clara Siefke
# Last Modified: October 24th 2025
# Summary: Provides a function which takes a list of hashes as input and
#   outputs a list of the corresponding passwords. It accepts hash functions from
#   the hashlib module. By default, it uses a password dictionary
#   PasswordDictionary.txt created by Peter Staev. However, users may also
#   input their own dictionary as a text file.
# Password Dictionary: https://gist.github.com/PeterStaev/e707c22307537faeca7bb0893fdc18b7

# MODULES
import hashlib

# dictionaryCrack()
# @param hash  string representing a hash
# @param hfunc  string representing the name of the function from hashlib used
#   to get the hash value
# @param dictionary  a textfile containing the passwords to check. PasswordDictionary.txt by default
# @return  the password which generates the given hash
def dictionaryCrack(hash, hfunc, dictionary = "PasswordDictionary.txt"):

    h = hashlib.new(str(hfunc))

    for password in dictionary:
        h.update(str(password).encode())
        if(h.hexdigest() == str(hash)):
            return str(password)