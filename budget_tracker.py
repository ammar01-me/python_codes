budget = float(input("Enter the budget.. "))
d_o_b = dict()
while True:
    if budget<0:
        print("the expense is more than budget")
        break
    print("what you like to do\n1.show budget detail\n2.add expense\n3.exit")
    
    i1 = int(input("... "))
    if i1==1:
        print(f"the ramaning amount is..{budget}$")
        for keys,values in d_o_b.items():
            print(keys,"->",values,end="   ")
    elif i1==2:
        i2 = input("Enter the item type.. ")
        i3 = float(input("Enter the amount.. "))
        d_o_b[i2]= i3
        budget -= i3
    elif i1==3:
        break
    else:
        print("Enter the right number")

