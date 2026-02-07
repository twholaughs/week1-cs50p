uinput=input("Greeting: ").lower().strip()

if "hello" in uinput[0:5]:
    print("$0")

elif "h" in uinput[0]:
    print("$20")

else:
    print("$100")  