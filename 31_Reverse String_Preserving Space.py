# s = "Anjali  Gupta"
# result = list(s)
# letters = [ch for ch in s if ch != ' '][::-1]
#
# j = 0
# for i in range(len(s)):
#     if s[i] != ' ':
#         result[i] = letters[j]
#         j += 1
#
# print(''.join(result))


s = "Anjali Gupta"
result = list(s)
letters = [ch for ch in s if ch != ' '][::-1]

j = 0
for i in range(len(s)):
    if s[i] != ' ':
        result[i] = letters[j]
        j += 1

print(''.join(result))


string = "Anjali Gupta"
reverse_string = string[::-1]
print(reverse_string)
