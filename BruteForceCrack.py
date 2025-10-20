# Brute Force Crack
# Author: Clara Siefke
# Last Modified: October 20th 2025
# Summary: Provides a function which takes a list of hashes as input and
#   outputs a list of the corresponding passwords. It accepts hash functions from
#   the hashlib module. It also takes a string consisting of the characters to
#   be used in generating passwords.

# nextLex()
# @param text  string containing characters in the given alphabet
# @param alph  string containing the characters being used
# @return  string which comes next in shortlex order
def __nextLex(string, alph):

    if(string[len(string)-1] != alph[len(string)-1]):
        return string

    elif(string[len(string)-1] == alph[len(string)-1] and string[len(string)-1] == 0 ):
        return string

    else:
        return __nextLex(string, alph)