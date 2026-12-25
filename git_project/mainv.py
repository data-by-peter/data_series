from validator import (is_strong_password, is_valid_email, 
                       pretty_validator, is_positive_number)

test_emails = ['user@example.com', 'not-an-email', 'a@b.c']
test_passwords = ['abc', 'password1', 'Secure99']
test_numbers = [-5, 0, 42]

print()
print(pretty_validator(test_emails, is_valid_email, 'Email'))
print(pretty_validator(test_passwords, is_strong_password, 'Password'))
print(pretty_validator(test_numbers, is_positive_number, 'Number'))
