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
    for i in range(len(array)):
        for j in range(len(array)):
            if(array[i] == array[j]):
                array.pop(j)
    return array