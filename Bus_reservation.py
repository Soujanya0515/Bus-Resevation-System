import mysql.connector as sql
con=sql.connect(host='localhost',password='1Pooshna*',user='root',database='bus_reservation')
if con.is_connected():
     print()

c=con.cursor()

#Creating a database
def create_dbase():
     q='create database bus_reservation;'
     c.execute(q)
     c.execute('use bus_reservation;')
     print('Database created')

#Creating buses table
def create_dbb():
    b='create table buses(bus_id int primary key auto_increment,b_from varchar(30),b_to varchar(30),s_time time,j_time time,a_time time,fare int);'
    c.execute(b)
    print('Table buses succesfully created')




#Creating users table
def create_dbu():
    u='create table user(user_id int primary key auto_increment,name varchar(30),email varchar(30),password varchar(30));'
    c.execute(u)
    print('Table user succesfully created')

#create admin user
'''ad='insert into user value(1,"admin","admin","admin");'
c.execute(ad)'''

#Creating bookings table
def create_dbbo():
    bo='create table bookings(book_id int primary key auto_increment,user_id int,bus_id int,j_date date,seat int);'
    c.execute(bo)
    print('Table bookings succesfully created')


#Creating availability table
def create_avail():
    avail='create table availability(bus_id int, j_date date,avl int);'
    c.execute(avail)
    print('Table availability succesfully created')


#### MAIN MODULES
#Signin
def signin():
     email=input("Enter email address: ")
     password=input("enter password: ")
     si='select * from user where email="{}" and password="{}"'.format(email,password)
     c.execute(si)
     res=c.fetchone()
     n=c.rowcount
     if n==-1:
          print("login failed! invalid cobination of email and password")
          return 0,0
     else:
          print("Login Successful")
          uid,uname=res[0],res[1]
          return uid,uname


#Register
def register():
     name=input("Enter name: ")
     email=input("Enter email address: ")
     password=input("enter a strong password: ")
     q='insert into user(name, email, password) values("{}","{}","{}")'.format(name,email,password)
     c.execute(q)
     print("Registration succesful")

#Admin
def admin():
     menu="""
     1. View booking for a bus
     2. Create a new bus route
     3. Delete a bus route
     4. View bookings on all routes for a date
     5. View bus routes
     6. Sign out
     """
     while True:
          print(menu)
          ch=int(input("Enter you choice: "))
          if ch==1:
               b_id= int(input(" Enter bus id: "))
               sql='select u.u_id, name, email, bus_id, j_date, seat from bookings b, user u where b.u_id=u.u_id and b.bus_id={}'.format(b_id)
               c.execute(sql)
               res=c.fetchall()
               print('{:<5}{:<20}{:<30}{:<7}{:<12}{:>7}'.format('UID','Passenger name','Email','Bus ID','Date','Seat'))
               if len(res)==0:
                    print("NO Booking found!")
               else:
                    for row in res:
                         print('{:<5}{:<20}{:<30}{:<7}{:<12}{:>7}'.format(row[0],row[1],row[2],row[3],str(row[4]),row[5]))
                         
                                                  
          elif ch==2:
               from_bus=input("From: ")
               to_bus=input("To: ")
               s=input("Start Time (hh:mm): ")
               j=input("Journey Time (hh:mm): ")
               a=input("Arrival Time (hh:mm): ")
               fare= int(input("Enter Fare: "))
               sql='insert into buses(b_from, b_to, s_time, j_time, a_time, fare) values("{}","{}","{}","{}","{}",{})'.format(from_bus,to_bus,s,j,a,fare)
               c.execute(sql)
               print("Route added")
               
               
          elif ch==3:
               b_id= int(input(" Enter bus id"))
               sql='delete from buses where bus_id={}'.format(b_id)
               c.execute(sql)
               print("Route deleted succesfully.")
               
          elif ch==4:
               j_date=input("Enter Date (YYYY-MM-DD): ")
               sql='select u.user_id, name, email, bus_id, j_date, seat from bookings b, user u where b.u_id=u.u_id and b.j_date={}'.format(j_date)
               c.execute(sql)
               res=c.fetchall()
               print('{:<5}{:<20}{:<30}{:<7}{:<12}{:>7}'.format('UID','Passenger name','Email','Bus ID','Date','Seat'))
               if len(res)==0:
                    print("NO Booking found!")
               else:
                    for row in res:
                         print('{:<5}{:<20}{:<30}{:<7}{:<12}{:>7}'.format(row[0],row[1],row[2],row[3],str(row[4]),row[5]))
                         
               
          elif ch==5:
               sql='select * from buses'
               c.execute(sql)
               res=c.fetchall()
               print('{:<5}{:<20}{:<20}{:<15}{:<15}{:<15}{:>6}'.format('BID','From','To','Start Time','Journey Time','Arrival Time','Fare'))
               if len(res)==0:
                    print("NO Booking found!")
               else:
                    for row in res:
                         print('{:<5}{:<20}{:<20}{:<15}{:<15}{:<15}{:>6}'.format(row[0],row[1],row[2],str(row[3]),str(row[4]),str(row[5]),row[6]))                         

          elif ch==6:
               print("\nSigned out")
               break
          else:
               print("Invalid choice")



#user
def user(uid,uname):
     menu='''
     1. Book a Ticket
     2. View your booking
     3. Cancel your ticket
     4. Sign out
     '''
     while True:
          print(menu)
          ch= int(input("Enter your choice"))
          if ch==1:
               f=input("From: ")
               t=input("To: ")
               sql='select * from buses where b_from="{}" and b_to="{}"'.format(f,t)
               c.execute(sql)
               res= c.fetchall()
               if c.rowcount==0:
                    print("Sorry! No buses are found on this route.")
               else:
                    d=input("Date(YYYY-MM-DD): ")
                    msg="Following buses are found in this route"
                    print(msg)
                    print('-'*len(msg))
                    print('{:<5}{:<20}{:<20}{:<15}{:<15}{:<15}{:>6}'.format('BID','From','To','Start Time','Journey Time','Arrival Time','Fare'))
                    for row in res:
                         print('{:<5}{:<20}{:<20}{:<15}{:<15}{:<15}{:>6}'.format(row[0],row[1],row[2],str(row[3]),str(row[4]),str(row[5]),row[6]))                         

                    u_b_id=int(input("\nEnter bus ID to book a ticket: "))
                    sql='select * from availability where bus_id={} and j_date="{}"'.format(u_b_id,d)
                    c.execute(sql)
                    res= c.fetchone()
                    if c.rowcount==0:
                         input("Press enter to pay...")
                         sql='insert into bookings(user_id, bus_id,j_date,seat)values({},{},"{}",1)'.format(uid,u_b_id,d)
                         c.execute(sql)
                         sql='insert into availability values({},"{}",39)'.format(u_b_id,d)
                         c.execute(sql)
                         print("Ticket booked Successfully! Your Seat number is 1. Go to my bookings for more details.")
                    else:
                         if res[2]==0:
                              print("Sorry, the bus is full.")
                         else:
                              seat= 40-res[2]+1
                              sql='insert into bookings(user_id, bus_id,j_date,seat)values({},{},"{}",{})'.format(uid,u_b_id,d,seat)
                              c.execute(sql)
                              sql='update availability set avl=avl-1 where bus_id={} and j_date="{}"'.format(u_b_id,d)
                              c.execute(sql)
                              print("Ticket booked Successfully! Your Seat number is ",seat,". Go to my bookings for more details.")
                         
                         
          elif ch==2:
               sql='select book_id, b1.bus_id, j_date,seat, b_from,b_to,s_time,a_time,fare from bookings b1, buses b2 where b1.bus_id=b2.bus_id and user_id={}'.format(uid)
               c.execute(sql)
               res= c. fetchall()
               if len(res)==0:
                    print("No data found!")
               else:
                    print("{:<9}{:<5}{:<13}{:<6}{:<20}{:<20}{:<10}{:<10}{:>8}".format('BOOKING_ID','BID','DATE','SEAT','FROM','TO','START TIME','ARRIVAL TIME','FARE'))
                    for row in res:
                         print("{:<9}{:<5}{:<13}{:<6}{:<20}{:<20}{:<10}{:<10}{:>8}".format(row[0],row[1],str(row[2]),row[3],row[4],row[5],str(row[6]),str(row[7]),row[8]))
                                                  

          elif ch==3:
               book_id=int(input("Enter BOOKING id: "))
               sql='select bus_id, j_date from bookings where book_id={}'.format(book_id)
               c.execute(sql)
               b,dt=c.fetchone()
               sql='update availability set avl=avl+1 where bus_id={} and j_date="{}"'.format(b,dt)
               c.execute(sql)
               sql='delete from bookings where book_id={}'.format(book_id)
               c.execute(sql)
               print("Bus ticket cancelled successfully and refund issued.")
               
          elif ch==4:
               print("\nSigned out")
               break
          else:
               print("Invalid choice!")          

#Login
def login():
     menu="""
     1.Sign in
     2.Register
     3.Exit
     """
     uid=0
     print(menu)
     ch=int(input("Enter your choice: "))
     if ch==1:
          uid,uname= signin()
     elif ch==2:
          if register():
               uid,uname= signin()
          else:
               pass
     elif ch==3:
          pass
     else:
          print("Invalid option")
     if uid==1:
          admin()
     elif uid==0:
          pass
     else:
          user(uid,uname)
     con.commit()
     con.close()



print('-'*100)
print('*'*34,'WELCOME TO JKS BUSES','*'*34)
print('-'*100)
print()
login()




    













