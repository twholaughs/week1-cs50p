uinput=input("Expression: ")
chars=uinput.split(" ")

if chars[1]=="+":
    r=float(chars[0])+float(chars[2])
    print(round(r,1))
elif chars[1]=="-":
    r=float(chars[0])-float(chars[2])
    print(round(r,1))
elif chars[1]=="*":
    r=float(chars[0])*float(chars[2])
    print(round(r,1))
elif chars[1]=="/":
    r=float(chars[0])/float(chars[2])
    print(round(r,1))