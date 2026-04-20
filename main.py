class FormValidator:
    def __init__(self, data):
        self.data = data

    def validate_name(self):
        if not self.data['name']:
            return False
        if not self.data['name'].isalpha():
            return False
        return True

    def validate_email(self):
        if not self.data['email']:
            return False
        if '@' not in self.data['email']:
            return False
        return True

    def validate_phone(self):
        if not self.data['phone']:
            return False
        if not self.data['phone'].isdigit():
            return False
        return True

    def validate_password(self):
        if not self.data['password']:
            return False
        if len(self.data['password']) < 8:
            return False
        return True

    def validate_form(self):
        if not self.validate_name():
            return False
        if not self.validate_email():
            return False
        if not self.validate_phone():
            return False
        if not self.validate_password():
            return False
        return True

data = {
    'name': 'John Doe',
    'email': 'john@example.com',
    'phone': '1234567890',
    'password': 'password123'
}

validator = FormValidator(data)
if validator.validate_form():
    print('Form is valid')
else:
    print('Form is not valid')
```

```python
class FormValidator:
    def __init__(self, data):
        self.data = data

    def validate_name(self):
        return bool(self.data.get('name') and self.data['name'].isalpha())

    def validate_email(self):
        return bool(self.data.get('email') and '@' in self.data['email'])

    def validate_phone(self):
        return bool(self.data.get('phone') and self.data['phone'].isdigit())

    def validate_password(self):
        return bool(self.data.get('password') and len(self.data['password']) >= 8)

    def validate_form(self):
        return all([self.validate_name(), self.validate_email(), self.validate_phone(), self.validate_password()])

data = {
    'name': 'John Doe',
    'email': 'john@example.com',
    'phone': '1234567890',
    'password': 'password123'
}

validator = FormValidator(data)
if validator.validate_form():
    print('Form is valid')
else:
    print('Form is not valid')
