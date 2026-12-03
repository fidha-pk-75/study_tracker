import mysql.connector

mydb = mysql.connector.connect(
    host = 'localhost' ,user = 'root' , password = 'postgres' , database = 'study_tracker'
)

mycursor = mydb.cursor()

def display_subjects():
        mycursor.execute('select * from subjects')
        result = mycursor.fetchall()
        print("______SUBJECTS ARE_____")
        for i in result:
            print(i)

def display_study_session():
    mycursor.execute("select * from study_sessions")
    res = mycursor.fetchall()
    for i in res:
         print(i)

def add_session():
      subject_id = int(input("Enter Subject ID : "))
      study_date = input("Enter Study Date : ")
      start_time = input("Enter Start Time : ")
      end_time = input("Enter End Time : ")
      notes = input("Enter Notes:")
      sql = 'insert into study_sessions (Subject_ID, Study_date, Start_time, End_time, Notes) values (%s,%s,%s,%s,%s)'
      values = (subject_id,study_date,start_time,end_time,notes)

      mycursor.execute(sql,values)
      mydb.commit()

      print("____Values Inserted Successfully____")


def update_session():
    id = int(input("Enter Your Session ID : "))
    if id:
        subject_id = int(input("Enter Updates Subject ID : "))
        study_date = input("Enter Updates Study Date : ")
        start_time = input("Enter Updates Start Time : ")
        end_time = input("Enter Updates End Time : ")
        notes = input("Enter Updates Notes : ")
        sql = 'update study_sessions set Subject_ID = %s , Study_date = %s,Start_time = %s,End_time = %s ,Notes = %s where Session_ID = %s'
        values = (subject_id,study_date,start_time,end_time,notes,id)
        mycursor.execute(sql,values)
        # print(mycursor.rowcount)
        if mycursor.rowcount > 0:
            print("________Session updated successfully_______")
        else:
            print("___Session ID not found___")
        mydb.commit()

def delete_session():
     id = int(input("Enter ID To Be Deleted : "))
     if id:
        sql = 'delete from study_sessions where Session_ID = %s '
        val = (id,)
        mycursor.execute(sql,val)
        # print(mycursor.rowcount)
        if mycursor.rowcount > 0:
            print("____Session deleted successfully___")
        else:
            print("_____Session ID not found_____")
        mydb.commit()


def calculate_subjectWise_duration():
    sql = 'select subjects.subject_name,sum(timestampdiff(minute,Start_time, End_time)) AS total_minutes from study_sessions inner join subjects on subjects.subject_id = study_sessions.Subject_ID group by subjects.subject_name;'
    mycursor.execute(sql)
    res = mycursor.fetchall()
    for i in res:
         print(i)


def Overall_Study_Time():
    sql = 'select sum(timestampdiff(minute,Start_time,End_time))AS total_minutes from study_sessions'
    mycursor.execute(sql)
    res = mycursor.fetchone()
    print("____Total Study Time:",res[0]," minutes"____)
    


while True:
    print("1.Display Subjects\n2.Display Study Session Table \n3.Add Study Session\n4.Update Study Session\n" \
    "5.Delete Study Session\n6. Subject-wise Total Study Time\n7.Overall Study Time\n8.Exit ")
    choice = input("Enter Your Choice : ")


    if choice == '1':
        display_subjects()
    elif choice == '2':
        display_study_session()
        
    elif choice == '3':
        add_session()
    elif choice == '4' :
        update_session()
    elif choice == '5':
        delete_session()
    elif choice == '6':
        calculate_subjectWise_duration()
    elif choice == '7':
        Overall_Study_Time()
    elif choice == '8':
        print("_______Exiting______")
        break
    else:
        print("!!!Enter valid Choice!!!")
        
mycursor.close()
mydb.close()                                                                                                                                                                                                                                                                                                                                                                                                                                                                               