import random
user=int(input("user number:"))
if user>2 or user<0:
    print("u enter wrong number")
else:
    com=random.randint(0,2)
    print("computer number:")
    print(com)                                                                
    if user==com:
        print("tie")
    elif user==0 and com==2:
        print("user wins")
    elif com==0 and user==2:
        print("user lose")
    elif user>com:
        print("user wins")
    # elif com>user:
    else:
        print("user loose")
