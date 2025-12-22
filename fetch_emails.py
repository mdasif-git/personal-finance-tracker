import imaplib
import getpass
import email
from email.message import Message
def fetch_emails():
    # passwd = getpass.getpass("Enter your email password: ")
    passwd = "***"
    try:
        mail = imaplib.IMAP4_SSL(host='imap.gmail.com')
        mail.login(user='mdasif.uem@gmail.com',password=passwd)
        (status,_) = mail.select('INBOX',readonly=True)
        print(status)
        (status,data) = mail.uid("search",'(SUBJECT "Daily Product Prep:")')
        print(data)
        print(data[0])
        uids = data[0].split()

        # uids = uid[0].split()
        # for u in uids:
        #     print(u)
        (status,msg) = mail.uid('fetch',uids[-1],'body.peek[]')
        message = email.message_from_bytes(msg[0][1])
        print(message)
    finally: 
        mail.close()
        mail.logout()
        del mail


fetch_emails()
