notebooks = int(input("How many notebooks?: "))
notebookinbox = int(input("How many notebooks can fit in one box?: "))
countbox = notebooks // notebookinbox
excess = notebooks % notebookinbox
if notebooks < notebookinbox:
    print("No full boxes")
    print(excess)
if notebookinbox < notebooks:
    print(countbox,"boxes are filled")
    print("and there are", excess,"extra notebooks placed in a seperate box")