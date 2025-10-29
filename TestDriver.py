# Test Driver
# Author: Clara Siefke
# Last Modified: October 29th 2025
# Summary: Runs tests for all the functions in this repository. Some functions
#   are recreated here due to being private.
from PasswordMangler import manglePassword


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
print("\n")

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
#print("Third password: " + BruteForceCrack.bruteForceCrack(testHashes[2], 'sha512', alphabet, alphabet[0]))
#print("Fourth password: " + BruteForceCrack.bruteForceCrack(testHashes[3], 'sha512', alphabet, alphabet[0]))
print("\n")

import DictionaryCrack

print("TESTING dictionaryCrack()")
testHashes = ['31a3423d8f8d93b92baffd753608697ebb695e4fca4610ad7e08d3d0eb7f69d75cb16d61caf7cead0546b9be4e4346c56758e94fc5efe8b437c44ad460628c70',
'9381163828feb9072d232e02a1ee684a141fa9cddcf81c619e16f1dbbf6818c2edcc7ce2dc053eec3918f05d0946dd5386cbd50f790876449ae589c5b5f82762',
'a02f6423e725206b0ece283a6d59c85e71c4c5a9788351a24b1ebb18dcd8021ab854409130a3ac941fa35d1334672e36ed312a43462f4c91ca2822dd5762bd2b',
'834bd9315cb4711f052a5cc25641e947fc2b3ee94c89d90ed37da2d92b0ae0a33f8f7479c2a57a32feabdde1853e10c2573b673552d25b26943aefc3a0d05699',
'0ae72941b22a8733ca300161619ba9f8314ccf85f4bad1df0dc488fdd15d220b2dba3154dc8c78c577979abd514bf7949ddfece61d37614fbae7819710cae7ab',
'6768082bcb1ad00f831b4f0653c7e70d9cbc0f60df9f7d16a5f2da0886b3ce92b4cc458fbf03fea094e663cb397a76622de41305debbbb203dbcedff23a10d8a',
'0f17b11e84964b8df96c36e8aaa68bfa5655d3adf3bf7b4dc162a6aa0f7514f32903b3ceb53d223e74946052c233c466fc0f2cc18c8bf08aa5d0139f58157350',
'cf4f5338c0f2ccd3b7728d205bc52f0e2f607388ba361839bd6894c6fb8e267beb5b5bfe13b6e8cc5ab04c58b5619968615265141cc6a8a9cd5fd8cc48d837ec',
'1830a3dfe79e29d30441f8d736e2be7dbc3aa912f11abbffb91810efeef1f60426c31b6d666eadd83bbba2cc650d8f9a6393310b84e2ef02efa9fe161bf8f41d',
'3b46175f10fdb54c7941eca89cc813ddd8feb611ed3b331093a3948e3ab0c3b141ff6a7920f9a068ab0bf02d7ddaf2a52ef62d8fb3a6719cf25ec6f0061da791'
]
print("Dictionary: PasswordDictionary.txt")
print("Test hashes: " + str(testHashes))
print("First password: " + DictionaryCrack.dictionaryCrack(testHashes[0], 'sha512'))
print("Second password: " + DictionaryCrack.dictionaryCrack(testHashes[1], 'sha512'))
print("Third password: " + DictionaryCrack.dictionaryCrack(testHashes[2], 'sha512'))
print("Fourth password: " + DictionaryCrack.dictionaryCrack(testHashes[3], 'sha512'))
print("Fifth password: " + DictionaryCrack.dictionaryCrack(testHashes[4], 'sha512'))
print("Sixth password: " + DictionaryCrack.dictionaryCrack(testHashes[5], 'sha512'))
print("Seventh password: " + DictionaryCrack.dictionaryCrack(testHashes[6], 'sha512'))
print("Eighth password: " + DictionaryCrack.dictionaryCrack(testHashes[7], 'sha512'))
print("Ninth password: " + DictionaryCrack.dictionaryCrack(testHashes[8], 'sha512'))
print("Tenth password: " + DictionaryCrack.dictionaryCrack(testHashes[9], 'sha512'))
print("\n")

import DictSaltCrack

print("TESTING dictSaltCrack()")
testHashes = [('63328352350c9bd9611497d97fef965bda1d94ca15cc47d5053e164f4066f546828eee451cb5edd6f2bba1ea0a82278d0aa76c7003c79082d3a31b8c9bc1f58b',
'dbc3ab99'),
('86ed9024514f1e475378f395556d4d1c2bdb681617157e1d4c7d18fb1b992d0921684263d03dc4506783649ea49bc3c9c7acf020939f1b0daf44adbea6072be6',
'fa46510a'),
('16ac21a470fb5164b69fc9e4c5482e447f04f67227102107ff778ed76577b560f62a586a159ce826780e7749eadd083876b89de3506a95f51521774fff91497e',
'9e8dc114'),
('13ef55f6fdfc540bdedcfafb41d9fe5038a6c52736e5b421ea6caf47ba03025e8d4f83573147bc06f769f8aeba0abd0053ca2348ee2924ffa769e393afb7f8b5',
'c202aebb'),
('9602a9e9531bfb9e386c1565ee733a312bda7fd52b8acd0e51e2a0a13cce0f43551dfb3fe2fc5464d436491a832a23136c48f80b3ea00b7bfb29fedad86fc37a',
'd831c568'),
('799ed233b218c9073e8aa57f3dad50fbf2156b77436f9dd341615e128bb2cb31f2d4c0f7f8367d7cdeacc7f6e46bd53be9f7773204127e14020854d2a63c6c18',
'86d01e25'),
('7586ee7271f8ac620af8c00b60f2f4175529ce355d8f51b270128e8ad868b78af852a50174218a03135b5fc319c20fcdc38aa96cd10c6e974f909433c3e559aa',
'a3582e40'),
('8522d4954fae2a9ad9155025ebc6f2ccd97e540942379fd8f291f1a022e5fa683acd19cb8cde9bd891763a2837a4ceffc5e89d1a99b5c45ea458a60cb7510a73',
'6f966981'),
('6f5ad32136a430850add25317336847005e72a7cfe4e90ce9d86b89d87196ff6566322d11c13675906883c8072a66ebe87226e2bc834ea523adbbc88d2463ab3',
'894c88a4'),
('21a60bdd58abc97b1c3084ea8c89aeaef97d682c543ff6edd540040af20b5db228fbce66fac962bdb2b2492f40dd977a944f1c25bc8243a4061dfeeb02ab721e',
'4c8f1a45')
]
print("Dictionary: PasswordDictionary.txt")
print("Test hashes: " + str(testHashes))
print("First password: " + DictSaltCrack.dictSaltCrack(testHashes[0], 'sha512'))
print("Second password: " + DictSaltCrack.dictSaltCrack(testHashes[1], 'sha512'))
print("Third password: " + DictSaltCrack.dictSaltCrack(testHashes[2], 'sha512'))
print("Fourth password: " + DictSaltCrack.dictSaltCrack(testHashes[3], 'sha512'))
print("Fifth password: " + DictSaltCrack.dictSaltCrack(testHashes[4], 'sha512'))
print("Sixth password: " + DictSaltCrack.dictSaltCrack(testHashes[5], 'sha512'))
print("Seventh password: " + DictSaltCrack.dictSaltCrack(testHashes[6], 'sha512'))
print("Eighth password: " + DictSaltCrack.dictSaltCrack(testHashes[7], 'sha512'))
print("Ninth password: " + DictSaltCrack.dictSaltCrack(testHashes[8], 'sha512'))
print("Tenth password: " + DictSaltCrack.dictSaltCrack(testHashes[9], 'sha512'))
print("\n")

def __removeDuplicates(array):
    return list(set(array))

print("TESTING __removeDuplicates()")
testArray = ["password", "PassworD", "password", "1", 1]
print("Test array: " + str(testArray))
print("New array should be (in variable order): " + str(["password", "PassworD", "1", 1]))
print("New array: " + str(__removeDuplicates(testArray)))
print("\n")

import PasswordMangler

print("TESTING manglePassword()")
testDict = {
    "a":["@","4"],
    "o":[0] }
testPassword = "password"
print("Test Dictionary: " + str(testDict))
print("Test Password: " + str(testPassword))
print("New array should be (in variable order): " + str(["password", "p@ssword", "p4ssword", "passw0rd", "p@ssw0rd", "p4ssw0rd"]))
print("New array: " + str(PasswordMangler.manglePassword(testPassword, testDict)))
print("\n")

print("TESTING mangleDictionary()")
testDict = {
    "A":["@","4"],
    "a":["@","4"],
    "S":["$"],
    "s":["$"],
    "O":[0],
    "o":[0] }
testFile = "PasswordDictionary.txt"
print("Test Dictionary: " + str(testDict))
print("Test File: " + str(testFile))
PasswordMangler.mangleDictionary(testFile, testDict)
print("\n")