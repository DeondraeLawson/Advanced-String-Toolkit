def analyze_text(s):
    rev = ""
    length = 0
    vowels = 0
    consonants = 0
    cleaned = ""       
    is_palindrome = True        #I want to abbreviate these so they aren't so long, but it helps to visualize. Set the palindrome as true here and then later in the function I'll have it check if false.


    for index in range(len(s) - 1, -1, -1):         #Reverse the string = - 1 Start at the last character index, -1 range will stop before it reaches -1 so 0, -1 going backwards 1 index at a time.
        ch = s[index]
        rev = rev + ch

    for index in range(len(s)):         #Loop to count length, vowels, and obtain a letters_only string
        ch = s[index]
        length = length + 1

        if ('A' <= ch <= 'Z') or ('a' <= ch <= 'z'):        #Filters out everything that isn't a letter
            ascii_code = ord(ch)        #Transforms the character to unicode format
            if 'A' <= ch <= 'Z':
                ch_lower = chr(ascii_code + 32)         #ch_lower captures the ascii code for the lowercase version of the letter. 32 count difference between the uppercase and lowercase forms.
            else:
                ch_lower = ch

            cleaned = cleaned + ch_lower          #Needed a string to do the palindrome check specifically


            if (ch_lower == 'a' or ch_lower == 'e' or ch_lower == 'i' or ch_lower == 'o' or ch_lower == 'u'):
                vowels = vowels + 1
            else:
                consonants = consonants + 1

    for index in range(len(cleaned) // 2):      #Compares by going left to right and right to left. Ex - Index 0 to Index 4, Index 1 to Index 3, Index 2 to Index 2 to see if it matches.
        left = cleaned[index]
        right = cleaned[len(cleaned) - 1 - index]

        if left != right:
            is_palindrome = False


    return rev, length, vowels, consonants, is_palindrome 

s = "A man, a plan, a canal: Panama!!!"
result = analyze_text(s)

print(result)
