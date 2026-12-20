from datetime import *
import smtplib

connection = smtplib.SMTP("smtp.gmail.com")
connection.starttls()

sender_email = ""
sender_password = ""
connection.login(user=sender_email,password=sender_password)


now = datetime.now()
if now.weekday()==0 :
    try: 
        with open("qoute_num.csv","r") as qoute_num:
            email_num = int(qoute_num.readline())
    except(FileNotFoundError):
        with open("qoute_num.csv","w") as qoute_num:
            email_num = qoute_num.write(f"{0}")

    qoutes = open("quotes.txt")
    qoutes_list = qoutes.readlines()
    while True:
        try:
            connection.sendmail(from_addr=sender_email,
                                to_addrs="RECIEVER'S EMAIL",
                                msg=f"Subject: Your {email_num}st week Dose of motivation!\n\n{qoutes_list[email_num-1]}")
            break
        except(IndexError):
            with open("qoute_num.csv","w") as qoute_num:
                email_num = qoute_num.write(f"{0}")
                
    connection.close()
    email_num +=1
    with open("qoute_num.csv","w") as qoute_num:
        qoute_num.write(f"{email_num}")
