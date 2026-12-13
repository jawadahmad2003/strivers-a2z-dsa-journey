# Python program to implement Introduction to Basic Traversal in Strings
class Solution:
    # Checks whether a character is a vowel.
    # Uppercase vowels are also handled by converting the character to lowercase.
    def isVowel(self, ch):
        ch = ch.lower()

        return ch in "aeiou"

    # Counts vowels and consonants in the string.
    # Only alphabet characters are considered because spaces, digits, and symbols
    # are neither vowels nor consonants.
    def countVowelsAndConsonants(self, s):
        vowels = 0
        consonants = 0

        for ch in s:
            # This check prevents spaces, digits, and symbols from being counted as consonants.
            if ch.isalpha():
                if self.isVowel(ch):
                    vowels += 1
                else:
                    consonants += 1

        return vowels, consonants

    # Searches for the first occurrence of the target character.
    # Returns the index if found, otherwise returns -1.
    def searchCharacter(self, s, target):
        for i in range(len(s)):
            # Return immediately because the first matching index is required.
            if s[i] == target:
                return i

        # -1 is used because it cannot be a valid string index.
        return -1

    # Counts how many times the target character appears in the string.
    # This comparison is case-sensitive, so 'A' and 'a' are treated differently.
    def characterFrequency(self, s, target):
        count = 0

        for ch in s:
            if ch == target:
                count += 1

        return count

    # Finds the first character that appears only once in the string.
    # It uses frequency counting first, then checks the string again to preserve order.
    def firstNonRepeatingCharacter(self, s):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        # Second traversal is needed because the answer depends on original string order.
        for ch in s:
            if freq[ch] == 1:
                return ch

        # None represents that no non-repeating character exists.
        return None

    # Reverses the given string by reading characters from the end.
    def reverseString(self, s):
        result = ""

        # The last character becomes the first character in the reversed string.
        for i in range(len(s) - 1, -1, -1):
            result += s[i]

        return result

    # Removes all normal spaces from the string.
    def removeSpaces(self, s):
        result = ""

        for ch in s:
            # Only non-space characters are copied into the result.
            if ch != " ":
                result += ch

        return result

    # Toggles the case of alphabet characters.
    # Lowercase becomes uppercase, uppercase becomes lowercase,
    # and digits, spaces, and symbols remain unchanged.
    def toggleCase(self, s):
        result = ""

        for ch in s:
            if ch.islower():
                result += ch.upper()
            elif ch.isupper():
                result += ch.lower()
            else:
                # Non-alphabet characters should not be changed.
                result += ch

        return result


s = "Take U Forward"
target = "a"

obj = Solution()

vowels, consonants = obj.countVowelsAndConsonants(s)

print("Vowels:", vowels)
print("Consonants:", consonants)
print("First index of target:", obj.searchCharacter(s, target))
print("Target frequency:", obj.characterFrequency(s, target))
print("First non-repeating character:", obj.firstNonRepeatingCharacter(s))
print("Reversed string:", obj.reverseString(s))
print("String without spaces:", obj.removeSpaces(s))
print("Toggle case string:", obj.toggleCase(s))