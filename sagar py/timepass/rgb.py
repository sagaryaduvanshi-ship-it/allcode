from tkinter import*
# from PIL import Image,ImageTK

def make_color():
    r=priyanshu_red.get()
    g=priyanshu_green.get()
    b=priyanshu_blue.get()


    root.config(background=f'#{r:02X}{g:02X}{b:02x}')



root=Tk()
root.title("colour wali dukan")   

priyanshu_red=Scale(from_=0,to=255,orient='horizontal',label="Red")


priyanshu_green=Scale(from_=0,to=255,orient='horizontal',label="green")

priyanshu_blue=Scale(from_=0,to=255,orient='horizontal',label="blue")

sc=Button(root, text='ok',command=make_color() )
priyanshu_red.grid(row=0,column=1)

priyanshu_green.grid(row=0,column=2)


priyanshu_blue.grid(row=0,column=3)

sc.grid(row=3,column=2)





root.mainloop()
