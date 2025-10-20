# Test Driver
# Author: Clara Siefke
# Last Modified: October 20th 2025
# Summary: Runs tests for all the functions in this repository. Some functions
#   are recreated here due to being private.

# __replaceCharAt() as found in BruteForceCrack.py
def __replaceCharAt(string, oldIdx, newVal):
    return string[:int(oldIdx)] + str(newVal) + string[int(oldIdx)+1:]

# TEST __replaceCharAt()
print("TESTING __replaceCharAt()")
testReplace = "The quick brown fox jumps over the lazy dog!"
print("Original text: " + testReplace)
print("Replacing first character with \'t\'...")
print("Expected text: the quick brown fox jumps over the lazy dog!")
print("Resulting text: " + __replaceCharAt(testReplace, "0", "t"))
print("Replacing last character with \'?\'...")
print("Expected text: The quick brown fox jumps over the lazy dog?")
print("Resulting text: " + __replaceCharAt(testReplace, len(testReplace) - 1, "?"))
print("\n")

# __nextLex() as found in BruteForceCrack
def __nextLex(string, alph):

    if(string[len(string)-1] != alph[len(alph)-1]):
        return __replaceCharAt(string, len(string)-1, alph[alph.rindex(string[len(string)-1]) + 1])

    elif(string[len(string)-1] == alph[len(alph)-1] and len(string) == 1 ):
        return alph[0]+alph[0]

    else:
        return __nextLex(string[:len(string)-1], alph) + alph[0]

print("TESTING __nextLex()")
alphabet = "abcdefghijklmnopqrstuvwxyz0123456789"
testNext = ["a", "9", "9u", "a9", "a99", "999"]
print("Alphabet: " + alphabet)
print("Test values: " + str(testNext))
print("Original: a\nExpected: b\nResult: " + __nextLex(testNext[0], alphabet))
print("Original: 9\nExpected: aa\nResult: " + __nextLex(testNext[1], alphabet))
print("Original: 9u\nExpected: 9v\nResult: " + __nextLex(testNext[2], alphabet))
print("Original: a9\nExpected: ba\nResult: " + __nextLex(testNext[3], alphabet))
print("Original: a99\nExpected: baa\nResult: " + __nextLex(testNext[4], alphabet))
print("Original: 999\nExpected: aaaa\nResult: " + __nextLex(testNext[5], alphabet))