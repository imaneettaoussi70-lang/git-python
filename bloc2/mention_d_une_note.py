note=float(input("Note : "))
if note<0 or note>20:
    print(f"Note invalid")
elif note>=16:
    print(f"Note trés bien")
elif note>=14:
    print(f"Note bien")
elif note>=12:
    print(f"Note assez bien")
elif note>=10:
    print(f"Note admis")
else:
    print(f"Note non admis")