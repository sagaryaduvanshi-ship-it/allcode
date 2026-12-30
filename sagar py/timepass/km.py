from tkinter import *

def sagar():
    global S
    s=int(btn_log.get())
    c=0.62*s

    btn_9.config(text=f"{btn_log.get()}km is {c}miles")
    
    


root=Tk()
root.configure(background="#65356a")
root.geometry("400x250")

 

 
btn_9=Label(root, text='Enter km to covert into miles', fg="#c6bcea", bg='blue',font=('verdana',14) )
btn_9.pack(pady=10)
btn_9=Label(root, text='kr le time pass ', fg='white', bg='blue',font=('verdana',14) )
btn_9.pack(pady=10)

btn_log=Entry()
btn_log.pack()







sc=Button(root, text='ok',command=lambda:sagar() )
sc.pack(pady=10 )

root.mainloop()