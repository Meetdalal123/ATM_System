import sqlite3
db=sqlite3.connect("B.db")
cur=db.cursor()
cur.execute("create table if not exists accounts(acc_id int primary key,cust_name varchar(10),acc_type text,open_bal float)")
cur.execute("insert into accounts values(101,'Meet Dalal','Student',150000000)")
cur.execute("insert into accounts values(102,'Prakhar Patel','Student',9000000)")
cur.execute("insert into accounts values(103,'Rishil Chudasama','Student',75000000)")
cur.execute("insert into accounts values(104,'Rahul Sanklecha','Student',4500000)")
cur.execute("insert into accounts values(105,'Chinar Chabariya','Student',250000000)")
cur.execute("insert into accounts values(106,'Dharm Maniya','Student',10000000)")
print("Account Created...")

def display():
    try:
        cur.execute("Select * from accounts")
        print("------------------")
        for i in cur:
            print(i)
        print("------------------")
    except:
        print("Sorry!Try Again..")

def deposite():
        acno=eval(input("Enter your Account NO.: "))
        cur.execute("Select cust_name,open_bal from accounts where acc_id='"+str(acno)+"' ")
        ans=cur.fetchall()
        print("------------------")
        if ans:
            print("Welcome ",ans[0][0])
            Add_bal=eval(input("Enter the Amount of money to deposit: "))
            cur.execute("update accounts set open_bal=open_bal+? where acc_id=?",(Add_bal,acno))
            db.commit()
            print("Amount Deposited Successfully....")
        else:
            print("Invalid Account ID ")

        print("------------------")


def withdraw():

        acno=eval(input("Enter your Account NO.: "))
        cur.execute("Select cust_name,open_bal from accounts where acc_id='"+str(acno)+"' ")
        ans=cur.fetchall()
        print("------------------")
        if ans:
            print("Welcome ",ans[0][0])
            Remove_bal=int(input("Enter the Amount of money to deposit: "))
            if (ans[0][1] - Remove_bal) >= 1000:
                cur.execute("update accounts set open_bal=open_bal-? where acc_id=?",(Remove_bal,acno))
                db.commit()
                print("Amount Withdrawn Successfully....")
            else:
                print("Minimum Balance of 1000 must be maintained")
        else:
            print("Invalid Account ID ")
        print("------------------")

        
while True:
    print("------MENU------")
    print("1. Display")
    print("2. Deposite")
    print("3. Withdraw")
    print("4. Exit")
    print("----------------")
    ch=eval(input("Enter your choice: "))

    if ch==1:
        display()
    elif ch==2:
        deposite()
    elif ch==3:
        withdraw()
    elif ch==4:
        print("Thank You. Have a Good Day!!")
        db.close
        break
    else:
        print("Invalid Choice!")
    
