# import smtplib
#
# my_mail = "tesing.emailprovider@gmail.com"
# password = "uuokusjfalzwykqb"
#
# yahoo_mail = "krdarshan@yahoo.com"
#
#
#
# import datetime as dt
# import random
#
# with open("quotes.txt") as file:
#     data = file.readlines()
#     data = [line.strip() for line in data]
#
#     msg = random.choice(data)
#     # print(msg)
#     now = dt.datetime.now()
#     # week_day = day.today()
#     month = now.month
#     year = now.year
#     day = now.weekday()
#
#     if day == 0:
#         with smtplib.SMTP("smtp.gmail.com") as connection:
#             connection.starttls()
#             connection.login(user=my_mail, password=password)
#             connection.sendmail(
#                 from_addr=my_mail,
#                 to_addrs=yahoo_mail,
#                 msg=f"Subject:Quotes\n\n{msg}")