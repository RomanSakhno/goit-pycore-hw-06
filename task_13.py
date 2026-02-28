# Завдання 1

from collections import UserDict
import re

# =====================
# Базовий клас для полів
# =====================
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


# =====================
# Обов'язкове поле: ім'я
# =====================
class Name(Field):
    def __init__(self, value):
        if not value:
            raise ValueError("Name cannot be empty.")
        super().__init__(value)


# =====================
# Телефон з валідацією
# =====================
class Phone(Field):
    def __init__(self, value):
        # Перевірка, що номер складається з 10 цифр
        if not re.fullmatch(r"\d{10}", value):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)


# =====================
# Запис контакту
# =====================
class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone: str):
        """Додати новий телефон"""
        phone_obj = Phone(phone)
        self.phones.append(phone_obj)

    def remove_phone(self, phone: str):
        """Видалити телефон"""
        for p in self.phones:
            if p.value == phone:
                self.phones.remove(p)
                return True
        return False

    def edit_phone(self, old_phone: str, new_phone: str):
        """Змінити існуючий телефон"""
        for i, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[i] = Phone(new_phone)
                return True
        return False

    def find_phone(self, phone: str):
        """Знайти телефон у записі"""
        for p in self.phones:
            if p.value == phone:
                return p.value
        return None

    def __str__(self):
        phones_str = "; ".join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phones_str}"


# =====================
# Адресна книга
# =====================
class AddressBook(UserDict):
    def add_record(self, record: Record):
        """Додати запис до книги"""
        self.data[record.name.value] = record

    def find(self, name: str):
        """Знайти запис за ім'ям"""
        return self.data.get(name, None)

    def delete(self, name: str):
        """Видалити запис за ім'ям"""
        return self.data.pop(name, None)