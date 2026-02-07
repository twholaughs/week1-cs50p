def main():
    uinput= convert(input("What time is it? "))
    if uinput>= 7 and uinput<=8:
        print("breakfast time")

    elif uinput>= 12 and uinput<=13:
        print("lunch time")
    
    elif uinput>= 18 and uinput<= 19:
        print("dinner time")


def convert(time):
    
    cal=time.split(":")

    r= float(cal[0])+ float(cal[1])/60

    return r




if __name__ == "__main__":
    main()