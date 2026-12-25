def is_strong_password(pwd):
    found = [char for char in pwd if char in [str(num) for num in range(10)]]
    return bool(found and len(pwd) >= 8)

def is_valid_email(email):
    return '@' in email and '.' in email

def is_positive_number(number):
    return number > 0

def pretty_validator(alist, func, arg_type):
    line = f"{"🔎 Checking "+arg_type:^33} \n{'-'*33}\n"
    for item in alist:
        line += f"{arg_type+":":<10}{item:<20} {"✅" if func(item) else "❌"} \n"
    return line

if __name__ == "__main__":
    test_emails = ['user@example.com', 'not-an-email', 'a@b.c']

    print(pretty_validator(test_emails, is_valid_email, 'Email'))