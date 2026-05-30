from tkinter import *
from tkinter import messagebox


class IceCreamStand:
    def __init__(self, restaurant_name, cuisine_type,flavors,types):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.flavors = flavors
        self.types = types

    def add_flavors(self,flavor):
        self.flavors.append(flavor)

    def delete_flavors(self,flavor):
        self.flavors.remove(flavor)

    def search_flavors(self,flavor):
        return flavor in self.flavors

    def show_type(self):
        return "\n".join(self.types)

    def add_type(self,type):
        self.types.append(type)

    def delete_type(self,type):
        self.types.remove(type)


restaurant = IceCreamStand("Мороженое\nРадуга","Кафе-мороженое",["Ванильное", "Шоколадное", "Клубничное"],["На палочке", "Мягкое"])


root = Tk()
root.title("Ice Cream Stand")
root.geometry("640x500")
root.resizable(width=False, height=False)

left_Frame = LabelFrame(root, text="Сорта мороженого (вкусы)")
left_Frame.place(x=10, y=10, width=250, height=480)

center_Frame = Frame(root)
center_Frame.place(x=260, y=10, width=250, height=480)

right_Frame = LabelFrame(root, text="Типы мороженого")
right_Frame.place(x=380, y=10, width=250, height=480)

listbox_left = Listbox(left_Frame)
listbox_left.place(x=10, y=10, width=220, height=380)

for item in restaurant.flavors:
    listbox_left.insert(END, item)

entry_left = Entry(left_Frame)
entry_left.place(x=50, y=400, width=120, height=20)

def add_flavors():
    text = entry_left.get()

    if text:
        restaurant.add_flavors(text)
        listbox_left.insert(END, text)
        entry_left.delete(0, END)

def del_flavors():
    selected = listbox_left.curselection()

    if selected:
        index = selected[0]
        value = listbox_left.get(index)

        restaurant.delete_flavors(value)
        listbox_left.delete(index)

def check_flavor():
    text = entry_left.get()

    if restaurant.search_flavors(text):
        messagebox.showinfo("Проверка", "Такой вкус найден")
    else:
        messagebox.showwarning("Проверка", "Такого вкуса нет")

def add_type():
    text = entry_right.get()

    if text:
        restaurant.add_type(text)
        listbox_right.insert(END, text)
        entry_right.delete(0, END)

def del_type():
    selected = listbox_right.curselection()

    if selected:
        index = selected[0]
        value = listbox_right.get(index)

        restaurant.delete_type(value)
        listbox_right.delete(index)

def show_type():
    all_types = restaurant.show_type()
    messagebox.showinfo("Типы мороженого", all_types)


button_add = Button(left_Frame, text="Добавить", font=("Arial", 7), command=add_flavors)
button_add.place(x=10, y=430, width=75, height=25)

button_del = Button(left_Frame, text="Удалить", font=("Arial", 7), command=del_flavors)
button_del.place(x=85, y=430, width=75, height=25)

button_check = Button(left_Frame, text="Проверить", font=("Arial", 7), command=check_flavor)
button_check.place(x=160, y=430, width=75, height=25)

info = Label(center_Frame, text=f"Название:\n{restaurant.restaurant_name}\nКухня:\n{restaurant.cuisine_type}", background="white",
             relief="solid", borderwidth=1, justify="left",anchor="nw")
info.place(x=10, y=340, width=100, height=100)

button_update = Button(center_Frame, text="Обновить информацию", font=("Arial", 7))
button_update.place(x=10, y=440, width=100, height=20)

button_done = Button(center_Frame, text="Готово", font=("Arial", 7))
button_done.place(x=10, y=460, width=100, height=20)

listbox_right = Listbox(right_Frame)
listbox_right.place(x=10, y=10, width=220, height=380)

for item in restaurant.types:
    listbox_right.insert(END, item)

entry_right = Entry(right_Frame)
entry_right.place(x=50, y=400, width=120, height=20)

button_add = Button(right_Frame, text="Добавить тип", font=("Arial", 7), command=add_type)
button_add.place(x=10, y=430, width=75, height=25)

button_del = Button(right_Frame, text="Удалить тип", font=("Arial", 7), command=del_type)
button_del.place(x=85, y=430, width=75, height=25)

button_check = Button(right_Frame, text="Список типов", font=("Arial", 7), command=show_type)
button_check.place(x=160, y=430, width=75, height=25)

root.mainloop()