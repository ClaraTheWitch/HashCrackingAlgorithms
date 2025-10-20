# Test Driver
# Author: Clara Siefke
# Last Modified: October 20th 2025
# Summary: Runs tests for all the functions in this repository. Some functions
#   are recreated here due to being private.

# replaceCharAt() as found in BruteForceCrack.py
def __replaceCharAt(string, oldIdx, newVal):
    return string[:int(oldIdx)] + str(newVal) + string[int(oldIdx)+1:]

# TEST __replaceCharAt()
print("TESTING --replaceCharAt()")
testReplace = "The quick brown fox jumps over the lazy dog!"
print("Original text: " + testReplace)
print("Replacing first character with \'t\'...")
print("Expected text: the quick brown fox jumps over the lazy dog!")
print("Resulting text: " + __replaceCharAt(testReplace, "0", "t"))
print("Replacing last character with \'?\'...")
print("Expected text: The quick brown fox jumps over the lazy dog?")
print("Resulting text: " + __replaceCharAt(testReplace, len(testReplace) - 1, "?"))