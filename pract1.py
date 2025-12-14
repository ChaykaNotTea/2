s = '(({}]]'
char_open = '({['
char_close = ")}]"
counter1 =0
counter2 =0
counter3 =0

for i in s:
    if i in char_open:
        if i == '(':
            counter1 +=1
        elif i == "{":
            counter2 +=1
        else:
            counter3 +=1
    elif i in char_close:
        if i == ')' and counter1 != 1:
            counter1 -=1
        elif i == "}":
            counter2 -=1
        else:
            counter3 -=1
if counter1 == 0 and counter2 == 0 and counter3 == 0:
    print("Строка валидна")
else:
    print("строка не валидна")
