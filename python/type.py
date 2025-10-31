users = {
    'Todd': {'phone': '555-1414', 'email': 'todd@mail.net'},
    'Helga': {'phone': '555-1618', 'email': 'helga@mail.net'},
    'Princess': {'phone': '555-3141', 'email': ''},
    'LJ': {'phone': '555-2718', 'email': 'lj@mail.net'}
}

print("Users whose phone number ends with 8:")
for name, info in users.items():
    if info['phone'].endswith('8'):
        print(name)


print("Users without an email address:")
for name, info in users.items():
    if not info['email']:  
        print(name)
