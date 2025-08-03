import sys, keyboard
bfArrayPve = [0, 0, 0] # Positive and 0
bfArrayMve = [None, 0, 0] # Negative
bfArrayPos = 0

code = open(str(sys.argv[1]), "r").read()

def changeCurrentNum(num):
    if bfArrayPos >= 0:
        bfArrayPve[bfArrayPos] += num
    else: 
        bfArrayMve[-bfArrayPos] += num

def setCurrentNum(num):
    if bfArrayPos >= 0:
        bfArrayPve[bfArrayPos] = num
    else: 
        bfArrayMve[-bfArrayPos] = num

def allocateNum():
    if bfArrayPos >= 0:
        if bfArrayPos >= len(bfArrayPve):
            bfArrayPve.append(0)
    elif -bfArrayPos >= len(bfArrayMve):
        bfArrayMve.append(0)

def getCurrentKeyPress():
    keys = keyboard._pressed_events
    if keys:
        for key_code in keys:
            try:
                return keyboard.key_to_name(key_code)
            except:
                pass
    return None

def executeChar(char: str):
    global bfArrayPos
    if char == '>':
        bfArrayPos += 1
        allocateNum()
    elif char == '<':
        bfArrayPos -= 1
        allocateNum()
    elif char == '+':
        changeCurrentNum(1)
    elif char == '-':
        changeCurrentNum(-1)
    elif char == ',':
        keyPressed = getCurrentKeyPress()
        if keyPressed == None:
            setCurrentNum(0)
        else:
            setCurrentNum(ord(keyPressed))
    
    # print(*bfArrayMve, *bfArrayPve)

for char in code:
    executeChar(char)