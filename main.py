import random
from pyscript import document


class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject


    def introduce(self):
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."


names_data = ["Alonso", "Victor", "Enzo", "Mara", "Rad", "Sophie", "Javi", "Kyler", "Cade", "Luis", "Ethan", "Soleil", "Briana", "Curt", "Ara", "Yanna", "Charlotte", "Kleiser", "AC", "Zyan", "Jaedin", "Athena", "Zoe", "Jared", "KC", "Max", "Inigo", "Kayla"]
sections = ["Amethyst", "Topaz", "Emerald", "Sapphire"]
subjects = ["Math", "Science", "English", "History", "ICT"]

class_list = []


for n in names_data:
    obj = Classmate(n, random.choice(sections), random.choice(subjects))
    class_list.append(obj)


def show_list(event=None):
    display = document.querySelector("#output-list")
    output_text = ""
    for student in class_list:
        output_text += student.introduce() + "\n"
    display.innerText = output_text


def add_classmate(event):
    n_in = document.querySelector("#name")
    s_in = document.querySelector("#section")
    j_in = document.querySelector("#subject")
    
    if n_in.value.strip():

        new_obj = Classmate(n_in.value, s_in.value, j_in.value)
        class_list.append(new_obj)
        

        n_in.value = ""
        s_in.value = ""
        j_in.value = ""
        

        document.querySelector("#output-list").innerText = "Classmate added to the bottom! Press Show List to view."