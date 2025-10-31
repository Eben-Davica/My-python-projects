admin = 'tom'
adminpass = '1234'
user = 'jerry'
userpass = '1212'

username = input('Enter Username')
password = input('Enter Password')
if username == admin and password == adminpass:
    to = int(input('Welcome admin enter number of pins to generate'))
    import secrets
    for i in range(to):
        code = secrets.randbelow (900000) + 100000
        print (code)
elif username == sub and password == subpass:
    print('Welcome jerry your a guest user')
else:
    print('failed')
