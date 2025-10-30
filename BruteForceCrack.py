# Brute Force Crack
# Author: Clara Siefke
# Last Modified: October 23rd 2025
# Summary: Provides a function which takes a list of hashes as input and
#   outputs a list of the corresponding passwords. It accepts hash functions from
#   the hashlib module. It also takes a string consisting of the characters to
#   be used in generating passwords.

# MODULES
import hashlib
import sys

# Increase Recursion Limit
sys.setrecursionlimit(sys.getrecursionlimit())

# __replaceCharAt()
# @param string  string which will have a character replaced
# @param oldIdx  int representing index of character to be replaced
# @param newVal  value to be placed where old character was
# @return  new string with character replaced
def __replaceCharAt(string, oldIdx, newVal):
    return string[:int(oldIdx)] + str(newVal) + string[int(oldIdx)+1:]

# __nextLex()
# @param text  string containing characters in the given alphabet
# @param alph  string containing the characters being used
# @return  string which comes next in shortlex order
def __nextLex(string, alph):

    if(string[len(string)-1] != alph[len(alph)-1]):
        return __replaceCharAt(string, len(string)-1,
                               alph[alph.rindex(string[len(string)-1]) + 1])

    elif(string[len(string)-1] == alph[len(alph)-1] and len(string) == 1 ):
        return alph[0]+alph[0]

    else:
        return __nextLex(string[:len(string)-1], alph) + alph[0]

# bruteForceCrack()
# @param hash  string representing a hash
# @param hfunc  string representing the name of the function from hashlib used
#   to get the hash value
# @param alph  string containing the characters used for generating passwords
# @param password  string representing password to test
# @return  the password which produces the given hash as a string
def bruteForceCrack(hash, hfunc, alph, password):

    h = hashlib.new(str(hfunc))

    h.update(str(password).encode())

    if(h.hexdigest() == str(hash)):
        return password

    else:
        return bruteForceCrack(str(hash), str(hfunc), str(alph),
                               __nextLex(password, alph))

# bfListCrack()
# @param hashList  array containing strings representing hashes
# @param hfunc  string representing the name of the function from hashlib used
#   to get the hash value
# @param alph  string containing the characters used for generating passwords
# @param password  string representing password to test
# @return  an array of passwords corresponding to the given hashes
def bfListCrack(hashList, hfunc, alph, password):

    for i in range(0, len(hashList)):
        hashList[i] = bruteForceCrack(str(hashList[i]), str(hfunc), str(alph),
                                      str(password))

    return hashList