import pandas
import datetime as dt
import random

now = dt.datetime.now()
today_tuple = (now.month,now.day)

birthday_data = pandas.read_csv("birthdays.csv")

birthday_dict = {
    (data_row["month"], data_row["day"]): data_row
    for data_row in birthday_data.iterrows()
}

if today_tuple in birthday_dict:
    birthday_person = birthday_dict[today_tuple]
    file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
    with open(file_path) as file:
        letter = file.read()
        letter.replace("[NAME]",birthday_person["name"])

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_mail,password=password)
        connection.sendmail(
            from_addr=my_mail,
            to_addrs=yahoo_mail,
            msg=f"Subject:Birthday Wish\n\n{data}"
        )

