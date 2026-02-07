uinput= input("File name: ")

if uinput.endswith(".jpg") or uinput.endswith(".jpeg"):
    print("image/jpeg")
elif uinput.endswith(".gif"):
    print(f'image/{uinput[-3:]}')
elif uinput.endswith(".png"):
    print(f'image/{uinput[-3:]}')
elif uinput.endswith(".pdf"):
    print(f'image/{uinput[-3:]}')
elif uinput.endswith(".txt"):
    print(f'text/{uinput[-3:]}')
elif uinput.endswith(".zip"):
    print(f'archive/{uinput[-3:]}')
else:
    print("application/octet-stream")