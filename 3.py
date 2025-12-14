def finder_unique_symb(s):
    for i, char in enumerate(s):
        if s.find(char) == s.rfind(char):
            return i
    return -1
exp = finder_unique_symb("ДАНДА")
print(exp)