import imaplib
import getpass

def fetch_emails():
    # passwd = getpass.getpass("Enter your email password: ")
    mail = imaplib.IMAP4_SSL('imap.gmail.com',993)
    mail.login('mdasif.uem@gmail.com',passwd)
    mail.select('INBOX',1)
    typ, uid = mail.uid("SEARCH",None, "ALL")

    uids = uid[0].split()
    for u in uids:
        print(u)

    mail.close()
    mail.logout()
    del mail


fetch_emails()
