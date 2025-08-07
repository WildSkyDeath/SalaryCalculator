print ("Aleng Nena's Carinderia, Inc. Payroll System")
input ("Employee's Name: ")
input ("ID Number: ")
input ("Branch: ")
list="Positions: M as Manager(1000),C as Cashier(655), MC as Master Chef(895), D as Dishwasher(695), S as Server(655), SB as Supply Buyer(500)"
print(list)
pos=input ("What is your position?(Initial only): ")
print()
while pos:
    if pos=="M":
        pos1=int(input("Total Hours of you've worked this month: "))
        s=pos1*1000/8
        print("Your gross salary is: "+str(s))
        if s>20000:
            rate=10
        if s>15000 and s<=19999:
            rate=5
        if s<14999:
            rate=0
        print("Tax rate is: ",rate,'%')
        rate1=rate/100
        deduc=s*rate1
        print("Tax deduction: ",deduc)
        total=s-deduc
        print("Total salary after tax: ", total)
        
    if pos=="C":
        pos1=int(input("Total Hours of you've worked this month: "))
        s=pos1*655/8
        print("Your gross salary is: "+str(s))
        if s>20000:
            rate=10
        if s>15000 and s<=19999:
            rate=5
        if s<14999:
            rate=0
        print("Tax rate is: ",rate,'%')
        rate1=rate/100
        deduc=s*rate1
        print("Tax deduction: ",deduc)
        total=s-deduc
        print("Total salary after tax: ", total)
        
    if pos=="MC":
        pos1=int(input("Total Hours of you've worked this month: "))
        s=pos1*895/8
        print("Your gross salary is: "+str(s))
        if s>20000:
            rate=10
        if s>15000 and s<=19999:
            rate=5
        if s<14999:
            rate=0
        print("Tax rate is: ",rate,'%')
        rate1=rate/100
        deduc=s*rate1
        print("Tax deduction: ",deduc)
        total=s-deduc
        print("Total salary after tax: ", total)
        
    if pos=="D":
        pos1=int(input("Total Hours of you've worked this month: "))
        s=pos1*695/8
        print("Your gross salary is: "+str(s))
        if s>20000:
            rate=10
        if s>15000 and s<=19999:
            rate=5
        if s<14999:
            rate=0
        print("Tax rate is: ",rate,'%')
        rate1=rate/100
        deduc=s*rate1
        print("Tax deduction: ",deduc)
        total=s-deduc
        print("Total salary after tax: ", total)
        
    if pos=="S":
        pos1=int(input("Total Hours of you've worked this month: "))
        s=pos1*655/8
        print("Your gross salary is: "+str(s))
        if s>20000:
            rate=10
        if s>15000 and s<=19999:
            rate=5
        if s<14999:
            rate=0
        print("Tax rate is: ",rate,'%')
        rate1=rate/100
        deduc=s*rate1
        print("Tax deduction: ",deduc)
        total=s-deduc
        print("Total salary after tax: ", total)
        
    if pos=="SB":
        pos1=int(input("Total Hours of you've worked this month: "))
        s=pos1*500/8
        print("Your gross salary is: "+str(s))
        if s>20000:
            rate=10
        if s>15000 and s<=19999:
            rate=5
        if s<14999:
            rate=0
        print("Tax rate is: ",rate,'%')
        rate1=rate/100
        deduc=s*rate1
        print("Tax deduction: ",deduc)
        total=s-deduc
        print("Total salary after tax: ", total)
    else:
        print("Incorrect input, Please try again")
        break
