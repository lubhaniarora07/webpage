from tkinter import*
from tkinter import ttk
from tkinter.messagebox import*
from tkcalendar import DateEntry
import mysql.connector
win=Tk()
win.minsize(500,600)
win.maxsize(500,600)

def getData():
    j=sroll.get()
    a=sname.get()
    b=sgender.get()
    c=fname.get()
    d=mname.get()
    e=sphone.get()
    f=semail.get()
    g=sdob2.get_date()
    h=sadd.get()
    i=scity.get()
    #result=a+b+c+d+f+g+h+i
    #showinfo(title="registration",message=result)
    #mydb=mysql.connector.connect(host='localhost',user='root',password='password',database='stdrecord')
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",  # Replace with your actual password
        database="stdrecord",
        auth_plugin='mysql_native_password'
    )


    cur=mydb.cursor()
    savequery="INSERT INTO std_record (srollno,sname,sgender,fname,mname,sphone,semail,sdob,sadd,scity) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
    data=(j,a,b,c,d,e,f,g,h,i)
    cur.execute(savequery,data)
    mydb.commit()

def modifyData():
    j=sroll.get()
    a=sname.get()
    b=sgender.get()
    c=fname.get()
    d=mname.get()
    e=sphone.get()
    f=semail.get()
    g=sdob2.get_date()
    h=sadd.get()
    i=scity.get()
    mydb3 = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",  # Replace with your actual password
        database="stdrecord",
        auth_plugin='mysql_native_password'
    )


    cur3=mydb3.cursor()
    updatequery="update std_record set sname=%s,sgender=%s,fname=%s,mname=%s,sphone=%s,semail=%s,sdob=%s,sadd=%s,scity=%s where srollno=%s"
    data3=ssroll.get()
    data4=(a,b,c,d,e,f,g,h,i,data3)
    cur3.execute(updatequery,(data4))
    mydb3.commit()
    


def showData():
    mydb2 = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",  # Replace with your actual password
        database="stdrecord",
        auth_plugin='mysql_native_password'
    )


    cur2=mydb2.cursor()
    studentroll=ssroll.get()
    #print(studentroll)
    searchdata="select * from std_record where srollno=%s"
    cur2.execute(searchdata,(studentroll,))
    data2=cur2.fetchone()
    sroll.set(value=data2[0])
    sname.set(value=data2[1])
    sgender.set(value=data2[2])
    fname.set(value=data2[3])
    mname.set(value=data2[4])
    sphone.set(value=data2[5])
    semail.set(value=data2[6])
    #sdob2.set(value=data2[7])
    sadd.set(value=data2[8])
    scity.set(value=data2[9])           


def deleteData():
    mydb5 = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",  # Replace with your actual password
        database="stdrecord",
        auth_plugin='mysql_native_password'
    )


    cur5=mydb5.cursor()
    studentroll=ssroll.get()
    print(studentroll)
    deletedata="delete from std_record where srollno=%s"
    cur5.execute(deletedata,(studentroll,))
    mydb5.commit()
    
    
    



sroll=IntVar(value='')
sname=StringVar()
sgender=StringVar()
fname=StringVar()
mname=StringVar()
sphone=IntVar(value='')
semail=StringVar()
#sdob=StringVar()
sadd=StringVar()
scity=StringVar()

ename1=Label(win,text="STUDENT INFORMATION",font=(80),bg="Blue")
ename1.place(x=50,y=5,width=340,height=30)

ssroll1=Label(win,text="SEARCH STUDENT'S ROLL NUMBER")
ssroll1.place(x=20,y=50)

mydb1 = mysql.connector.connect(
        host="localhost",
        user="root",
        database="stdrecrds",
    )


cur1=mydb1.cursor()
cur1.execute("select srollno from std_record")
data1=cur1.fetchall()
ssroll=IntVar()

ssroll2=ttk.Combobox(win,value=data1,textvariable=ssroll)
ssroll2.set("SELECT ROLL NO")
ssroll2.place(x=220,y=50)

searchbtn=Button(win,text="SEARCH",command=showData)
searchbtn.place(x=400,y=50)


sroll1=Label(win,text="STUDENT ROLL NUMBER")
sroll1.place(x=20,y=90)
sroll2=Entry(win,textvariable=sroll)
sroll2.place(x=180,y=90)

sname1=Label(win,text="STUDENT NAME")
sname1.place(x=20,y=130)
sname2=Entry(win,textvariable=sname)
sname2.place(x=150,y=130)
gender=Label(win,text="Select Gender")
gender.place(x=20,y=170)
sgender1=Radiobutton(win,value="Male",text="Male",variable=sgender)
sgender.set("FeMale")
sgender1.place(x=150,y=170)
sgender2=Radiobutton(win,value="FeMale",text="Female",variable=sgender)
sgender2.place(x=200,y=170)
fname1=Label(win,text="FATHER'S NAME")
fname1.place(x=20,y=210)
fname2=Entry(win,textvariable=fname)
fname2.place(x=150,y=210)
mname1=Label(win,text="MOTHER'S NAME")
mname1.place(x=20,y=250)
mname2=Entry(win,textvariable=mname)
mname2.place(x=150,y=250)
sphone1=Label(win,text="PHONE NUMBER")
sphone1.place(x=20,y=290)
sphone2=Entry(win,textvariable=sphone)
sphone2.place(x=150,y=290)
semail1=Label(win,text="E-MAIL ADDRESS")
semail1.place(x=20,y=330)
semail2=Entry(win,textvariable=semail)
semail2.place(x=150,y=330)
sdob1=Label(win,text="DATE OF BIRTH")
sdob1.place(x=20,y=370)
sdob2 = DateEntry(win,width=12,date_pattern='dd-mm-yyyy')
sdob2.place(x=150,y=370)
sadd1=Label(win,text="ADDRESS")
sadd1.place(x=20,y=410)
sadd2=Entry(win,textvariable=sadd)
sadd2.place(x=150,y=410)
scity1=Label(win,text="Select City")
scity1.place(x=20,y=450)
list=["Delhi","Bombay","Faridabad"]
scity2=ttk.Combobox(win,value=list,textvariable=scity)
scity2.set("Select City")
scity2.place(x=150,y=450)
savebtn=Button(win,text="SAVE",command=getData)
savebtn.place(x=50,y=500)
updatebtn=Button(win,text="UPDATE",command=modifyData)
updatebtn.place(x=200,y=500)
deletebtn=Button(win,text="DELETE",command=deleteData)
deletebtn.place(x=300,y=500)

win.mainloop()
