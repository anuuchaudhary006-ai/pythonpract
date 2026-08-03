with open("xyz.txt","w") as f:
    f.write("hello this is the WIth Clause")



# project 
# details take from the user and save into a text file 
# Income tax -> save it to text file 
# Name Income Tax NetIncome using While and Functions 

def incomeTax(d):
    tax= 0
    if(d>0 and d<=250000):
        tax = d*0
    elif (d>250000 and d<500000):
        tax = 250000*0 + (d-250000)*10/100
    elif (d>500000 and d<1000000):
        tax = 250000*0 + 250000*10/100 + (d-500000)*20/100
    else:
        tax = 250000*0 + 250000*10/100 +  (500000)*20/100 + (d-1000000)*30/100

    return tax 

def saveRecords(data):
    f= opne("incometax.txt","w")
    f.write(data)



def IncomeTaxCalculator():
    name = input("Enter your Name : ")
    income = int(input("Enter your Income : "))
    tax = incomeTax(income)
    netIncome = income - tax
    print("Name : ",name, " Income : ",income, " Tax : ",tax, " Net Income : ",netIncome)
    # info = 
    


IncomeTaxCalculator()
