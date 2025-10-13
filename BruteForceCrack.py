# Brute Force Crack
# Author: Clara Siefke
# Last Modified: October 13th 2025
# Summary: Provides a function which takes a list of hashes as input and outputs
#   a list of the corresponding passwords. Currently, it assumes the hashes were
#   made using the hashlib.sha512() function from the hashlib module. It also
#   assumes the passwords consist of characters a-z and 0-9. This may be changed
#   later to make the function more general.

# nextLex()
# @param s  array with characters a-z and 1-9 in ASCII decimal form
# @return  array which comes next in shortlex order

def __nextLex(s):
    # SKELETON
    return s