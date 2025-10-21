# Test Driver
# Author: Clara Siefke
# Last Modified: October 21st 2025
# Summary: Runs tests for all the functions in this repository. Some functions
#   are recreated here due to being private.
from BruteForceCrack import bruteForceCrack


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

import BruteForceCrack

print("TESTING bruteForceCrack()")
alphabet = "abcdefghijklmnopqrstuvwxyz0123456789"
testHashes = ['f14aae6a0e050b74e4b7b9a5b2ef1a60ceccbbca39b132ae3e8bf88d3a946c6d8687f3266fd2b626419d8b67dcf1d8d7c0fe72d4919d9bd05efbd37070cfb41a',
'e85e639da67767984cebd6347092df661ed79e1ad21e402f8e7de01fdedb5b0f165cbb30a20948f1ba3f94fe33de5d5377e7f6c7bb47d017e6dab6a217d6cc24',
'4e2589ee5a155a86ac912a5d34755f0e3a7d1f595914373da638c20fecd7256ea1647069a2bb48ac421111a875d7f4294c7236292590302497f84f19e7227d80',
'afd66cdf7114eae7bd91da3ae49b73b866299ae545a44677d72e09692cdee3b79a022d8dcec99948359e5f8b01b161cd6cfc7bd966c5becf1dff6abd21634f4b']
print("Alphabet: " + alphabet)
print("Test hashes: " + str(testHashes))
print("First password: " + BruteForceCrack.bruteForceCrack(testHashes[0], 'sha512', alphabet, alphabet[0]))
print("Second password: " + BruteForceCrack.bruteForceCrack(testHashes[1], 'sha512', alphabet, alphabet[0]))
print("Third password: " + BruteForceCrack.bruteForceCrack(testHashes[2], 'sha512', alphabet, alphabet[0]))
print("Fourth password: " + BruteForceCrack.bruteForceCrack(testHashes[3], 'sha512', alphabet, alphabet[0]))