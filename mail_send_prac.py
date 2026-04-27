import datetime as dt
import random
import smtplib

now = dt.datetime.now()
day = now.weekday()

my_mail = "tesing.emailprovider@gmail.com"
password = "uuokusjfalzwykqb"

yahoo_mail = "krdarshan@yahoo.com"

with open("quotes.txt","r") as file:
    data = file.readlines()
    data = [line.strip() for line in data]
    quote = random.choice(data)

    if day == 0:
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=my_mail,password=password)
            connection.sendmail(
                from_addr=my_mail,
                to_addrs=yahoo_mail,
                msg=f"Quote of the Day\n\n{quote}")