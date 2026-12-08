globalVar = 1

# кв 35
def printGlobal():
    print(globalVar)

# кв 36
def printLocal():
    local = 2
    print(globalVar)
    print(local)


printGlobal()
printLocal()