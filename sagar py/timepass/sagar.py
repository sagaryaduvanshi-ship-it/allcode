from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox

def handle_login():
    email=email_input.get()
    password=pass_input.get()

    if email=='raman@gmail.com' and password=='1234':
        messagebox.showinfo(message="Login successful!!")
    else:
        messagebox.showinfo(message="Chal nikal yaha se!!",icon='error')


root=Tk()
root.iconbitmap('icon.ico')
root.title("Flipkart login page")
root.geometry('300x400')
root.configure(background="#0096DC")

image=Image.open('flipkart-com-logo.png')
image_res=image.resize((70,70))
image_final=ImageTk.PhotoImage(image_res)

img_label=Label(root, image=image_final)
img_label.pack(pady=(10,10))

text_label=Label(root, text="Flipkart",fg='white',bg='#0096DC',font=('verdana',15))
text_label.pack(pady=(0,10))


email_label=Label(root, text="Enter your Email here",fg='white',bg='#0096DC',font=('verdana',12))
email_label.pack(pady=(0,10))

email_input=Entry(root,width=30)
email_input.pack()

pass_label=Label(root, text="Enter your Password here",fg='white',bg='#0096DC',font=('verdana',12))
pass_label.pack(pady=(0,10))

pass_input=Entry(root,width=30)
pass_input.pack()

login_button=Button(root, text="Login",bg='white',fg='black',font=('verdana',10),command=handle_login)
login_button.pack(pady=(10,10))



root.mainloop()