# import pandas
# import datetime as dt
# import smtplib
#
# my_mail = "tesing.emailprovider@gmail.com"
# password = "uuokusjfalzwykqb"
#
# yahoo_mail = "krdarshan@yahoo.com"
#
# birthday_data = pandas.read_csv("birthdays.csv")
# birthday_data = birthday_data.to_dict(orient="records")
# # birth_day_to_wish = {}
# now = dt.datetime.now()
# day = now.day
#
# for item in birthday_data:
#     if item["day"] == day:
#         birth_day_to_wish = item
#
# # birth_day_to_wish = {item["name"]:item for item in birthday_data if item["day"] == day}
#
# with open("letter_templates/letter_1.txt") as file:
#     data = file.read()
#     data = data.replace("[NAME]",birth_day_to_wish["name"])
#
#     with smtplib.SMTP("smtp.gmail.com") as connection:
#         connection.starttls()
#         connection.login(user=my_mail,password=password)
#         connection.sendmail(from_addr=my_mail,to_addrs=yahoo_mail,msg=f"Subject:Birthday Wish\n\n{data}")

