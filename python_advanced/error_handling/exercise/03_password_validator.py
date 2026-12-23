class PasswordTooShortError(Exception):
    pass

class PasswordTooCommonError(Exception):
    pass

class PasswordNoSpecialCharactersError(Exception):
    pass

class PasswordContainsSpacesError(Exception):
    pass

special_chars = '@*&%'

while True:
    password = input()
    if password == 'Done':
        break
    if len(password) < 8:
        raise PasswordTooShortError('Password must contain at least 8 characters')
    # a generator next (last in brackets)
    if password.isnumeric() or password.isalpha() or all(char in special_chars for char in password):
        raise PasswordTooCommonError('Password must be a combination of digits, letters, and special characters')
    if not any(char in special_chars for char in password):
        raise PasswordNoSpecialCharactersError('Password must contain at least 1 special character')
    if any(char.isspace() for char in password):
        raise PasswordContainsSpacesError('Password must not contain empty spaces')
    print('Password is valid')