from pprint import pprint
# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

def find_doubles(list):
    i = 0
    numbers = []
    while i < len(list):
        for index, item in enumerate(list):
            if list[i][0] == item[0] and list[i][1] == item[1] and i != index:
                x = (i , index)
                numbers.append(x)
        i = i + 1
    #unique_list = set(numbers)
    new = []
    for item in numbers:
        new.append(sorted(item))
    i = 0
    while i < len(new):
        for index, item in enumerate(new):
            if new[i] == item and i != index:
                new.pop(i)
        i = i + 1
    #print(new)
    return(new)

def del_doubles(numbers, list):
    #for item0 in numbers:
    for index, item in enumerate(list[numbers[0]]):
        if item == '':
            list[numbers[0]][index] = list[numbers[1]][index]
    list.pop(numbers[1])
    #pprint(list)
    return list


with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
#pprint(contacts_list)
phones = []
phone_pattern = r"(\+7|8)?[-\s]*\(?(\d{3})\)?[-\s]*(\d{3})[-\s]*(\d{2})[-\s]*(\d{2})([\s]*)\(?(доб\.)?[\s]*(\d+)?\)?"
replacement_pattern = r"+7(\2)\3-\4-\5\6\7\8"
for item in contacts_list:
    fio = " ".join(item[:3])
    #print(fio)
    text = fio.split()
    #print(text)
    if text[0]:
        item[0] = text[0]
    if len(text) > 1:
        item[1] = text[1]
    if len(text) > 2:
        item[2] = text[2]
for item in contacts_list:
    if item[5]!='':
        item[5] = re.sub(phone_pattern, replacement_pattern, item[5])

#pprint(contacts_list)
new_list = find_doubles(contacts_list)

for item in new_list:
    contact_list = del_doubles(new_list[0], contacts_list)
    new_list = find_doubles(contacts_list)

with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts_list)

