# Hash Cracking Algorithms

## Basic Information

**Author:** Clara Siefke

**Professor:** Dr. Chunyan Mu

**Institution:** University of Aberdeen

**Last Modified:** October 30th 2025

## Summary

This repository provides functions for password cracking using brute force and 
dictionary methods. It also provides functions for mangling passwords and 
password dictionaries. Deeper explanations can be found in the 
[report](HashCrackingReport.pdf). Clarification on parameters and returned 
values can be found commented above functions.

## Instructions

### Dependencies

[Python 3.14.0](https://www.python.org/downloads/)

[PyCharm](https://www.jetbrains.com/pycharm/download/?section=linux)

### Installation

The program may be downloaded as a zip file from the repository on 
[git.gay](https://git.gay/ClaraTheWitch/HashCrackingAlgorithms).

## Documentation

### [BruteForceCrack](BruteForceCrack.py)

#### __replaceCharAt(string, oldIdx, newVal)

This is a private function which takes a string, an index, and some value. It 
then outputs a new string with the character at the given index now replaced by the 
new value.

#### __nextLex(string, alph)

This is a private function which takes two strings, one being the string used 
to get the next string in shortlex order, and the other containing the 
characters to be considered. It outputs the next string in shortlex order.

#### bruteForceCrack(hash, hfunc, alph, password)

This is a public function which takes a hash, a hash function, a string of 
characters to use when generating passwords, and a password to test. The 
function keeps generating passwords and checking if using the hash function on 
one of them will yield the hash. The corresponding password is returned.

#### bfListCrack(hashList, hfunc, alph, password)

This function is similar to bruteForceCrack(), but takes an array of hashes 
instead of a single string. It returns the list of passwords corresponding to 
the given hashes.

### [DictionaryCrack](DictionaryCrack.py)

#### dictionaryCrack(hash, hfunc, dictionary)

This is a public function which takes a hash, a hash function, and a 
dictionary (optional), and returns the password which generates the given hash 
using the given hash function.

#### dictListCrack(hashList, hfunc, dictionary)

This is a public function which takes a list of hashes, a hash function, and a 
dictionary (optional), and returns the list of passwords which generate the given hashes 
using the given hash function.

### [DictSaltCrack](DictSaltCrack.py)

#### dictSaltCrack(shash, hfunc, dictionary)

This is a public function which takes a tuple containing a hash and a salt, a 
hash function, and a dictionary (optional), and returns the password which 
generates the given hash using the given hash function.

#### dsListCrack(shashList, hfunc, dictionary)

This is a public function which takes a list of tuples containing a hash and a 
salt, a hash function, and a dictionary (optional), and returns a list of 
passwords which generate the given hashes using the given hash function.

### [PasswordMangler](PasswordMangler.py)

#### __removeDuplicates(array)

This is a private function which takes an array and returns it with the 
duplicate values removed.

#### manglePassword(password, substitutions)

This is a public function which takes a string password and a dictionary 
mapping characters to arrays, and returns an array of mangled passwords.

#### mangleDictionary(dictionary, substitutions)

This is a public function which takes a password dictionary text file and a 
python dictionary mapping characters to arrays, and then creates a new file 
with mangled passwords.