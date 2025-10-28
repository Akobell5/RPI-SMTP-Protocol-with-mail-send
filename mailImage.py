from subprocess import call
import time
import os
import glob
import smtplib
import base64
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.MIMEText import MIMEText
import subprocess
import sys
import abeeb
gmail_user = abeeb
gmail_pwd = abeeb
FROM = akoredeabeeb.b@gmail.com

TO = ['akoredeabeeb.b@gmail.com'] #must be a list
message = "Please find the attachment below"
time.sleep(1)
msg = MIMEMultipart()
time.sleep(1)
msg['Subject'] ="Welcome message"
body=message
msg.attach(MIMEText(body,'plain'))
time.sleep(1)


fp = open("image.png", 'rb')
time.sleep(1)
img = MIMEImage(fp.read())
time.sleep(1)
fp.close()
time.sleep(1)
msg.attach(img)
time.sleep(1)

try:
        server = smtplib.SMTP("smtp.gmail.com", 587) #or port 465 doesn't seem to work!
        print ("smtp.gmail")
        server.ehlo()
        print ("ehlo")
        server.starttls()
        print ("starttls")
        server.login(gmail_user, gmail_pwd)
        print ("reading mail & password")
        server.sendmail(FROM, TO, msg.as_string())
        print ("from")
        server.close()
        print ('successfully sent the mail')
except:
        print ("failed to send mail")


