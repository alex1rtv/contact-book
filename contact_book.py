#Напишите класс Contact и класс ContactBook.

#Contact хранит имя, телефон и email.
#Метод __str__ возвращает читаемую строку, например
# Анна, +972501234567, anna@mail.com.

#ContactBook хранит список контактов и умеет: добавить контакт,
#найти по части имени (без учёта регистра), удалить по имени,
#сохранить всё в JSON-файл и загрузить обратно.
#Если контакт с таким именем уже есть, add должен сообщать об этом,
#а не создавать дубль.
#Внизу файла напишите короткий пример использования, который это всё демонстрирует.


import json


class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"{self.name}, {self.phone}, {self.email}"

class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self, new_contact):
        contact_exists = False
        for contact in self.contacts:
            if contact.name.lower() == new_contact.name.lower():
                contact_exists = True
                break
        if not contact_exists:
            self.contacts.append(new_contact)
        else:
            print("The contact exists in the list of your contacts")

    def find_contact(self, name):
        result = []
        for contact in self.contacts:
            if name.lower() in contact.name.lower():
                result.append(contact)
        return result

    def delete_contact(self, name):
        contact_found = False
        for i, contact in enumerate(self.contacts):
            if contact.name.lower() == name.lower():
                contact_found = True
                del self.contacts[i]
                break
        if contact_found:
            print("Contact is deleted")
        else:
            print("The contact does not exists in the list of your contacts")

    def show_contacts(self):
        for contact in self.contacts:
            print(contact)


    def save_json_file(self):
        # convert to list of dicts
        lst = []
        for x in self.contacts:
            lst.append({"name": x.name, "phone": x.phone, "email": x.email})

        # save to json
        with open("contacts.json", "w", encoding="utf-8") as f:
            json.dump(lst, f, ensure_ascii=False, indent=2)
        print("file saved ok")
    
    def load_json_file(self):
        try:
            with open("contacts.json", "r", encoding="utf-8") as f:
                contacts_dicts = json.load(f)
            self.contacts = []
            for d in contacts_dicts:
                self.contacts.append(Contact(d["name"], d["phone"], d["email"]))
            print("file loaded ok")
        except FileNotFoundError:
            print("No file 'contacts.json'")


# main

cbook = ContactBook()

# add
c1 = Contact("Kate", "999", "k@mail.ru")
c2 = Contact("Bob", "222", "b@mail.ru")
c3 = Contact("Sam", "555", "s@mail.ru")
c4 = Contact("Tom", "777", "t@mail.ru")
cbook.add_contact(c1)
cbook.add_contact(c2)
cbook.add_contact(c3)
cbook.add_contact(c4)
cbook.show_contacts()
print()

# find
name = "o"
c_lst = cbook.find_contact(name)
if c_lst:
    for x in c_lst:
        print(x)
else:
    print("The contact does not exists in the list of your contacts")
print()

# delete
name = "Bob"
cbook.delete_contact(name)
cbook.show_contacts()
print()

# save
cbook.save_json_file()
print()

# load
cbook = ContactBook()
cbook.load_json_file()
cbook.show_contacts()
print()

    
