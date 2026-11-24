current_user=int(input("enter number of current user"))
new_user=50
minutes=2
total_user=current_user+(new_user*minutes)
if total_user>1000:
    print("launch new server")
else:
    print("server stable")


    ####### Electricity bill calculation ######

    units=int(input("enter number of units used:"))
    if units<=100:
        bill=units*4.5
    elif units<=200:
        bill=100*1+(units-100)*2
    else:
        bill=100*1+100*2+(units-200)*5
    print("electricity bill is:$",bill)