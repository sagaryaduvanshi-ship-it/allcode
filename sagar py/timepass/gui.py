 
from tkinter import *
import math
 
first_number = 0
 
def get_digit(digit):
    global current
    
    current= (res_label['text'])
    new=str(current) + str(digit)
    res_label.config(text=new)

def clear():
    res_label.config(text='')

def get_operator(op):
    global first_number, operator
    first_number=float(res_label['text'])
    operator=op
    res_label.config(text='')

def get_result():
    global first_number, second_number,operator
    if  operator=='+' or  operator=='-' or operator=='x' or operator=='÷' :
 
      second_number=float
      (res_label['text'])
    else:
         pass  

    if operator=='+':
        res_label.config(text=str(first_number+second_number))
    elif operator=='-':
            res_label.config(text=str(first_number-second_number))
    elif operator=='x':
                res_label.config(text=str(first_number*second_number))
    elif operator=='÷':
      if second_number==0:
       res_label.config(text="Error")    
      else: res_label.config(text=str(round(first_number/second_number,2)))
                   
    elif operator=='√':
           
          res_label.config(text=str(round(first_number**0.5,4)))
         
    elif  operator=='x2':
          res_label.config(text=str(round(first_number**2)))

    elif  operator=='x-1':
             res_label.config(text=str(round(1/first_number,6 )))    

    elif  operator== 'x!' :
           s=1
           for i in range(1,first_number+1):
                        s=s*i
           res_label.config(text=str((s)))  

    elif  operator=='sin':
                 res_label.config(text=str(round(math.sin(math.radians( first_number) ),5))) 

    elif  operator=='cos':
                     res_label.config(text=str(round(math.cos(math.radians( first_number) ) ,5))) 
                                               
    elif  operator=='tan':
                    res_label.config(text=str(round(math.tan(math.radians( first_number) ),5 ))) 
                                                            






 

root=Tk()


root.title("Calculator")
root.geometry('290x438')
 
root.configure(background="#0B1721")

res_label=Label(root, text='',bg='#0B1721',fg='white',font=('verdana',20,'bold'))
res_label.grid(row=0, column=0,pady=(55,30),columnspan=10,sticky='w')

btn_xy=Button(root, text='x',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_operator("x"))
btn_xy.grid(row=1,column=0)

btn_7=Button(root, text='7',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(7))
btn_7.grid(row=1,column=1)

btn_8=Button(root, text='8',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(8))
btn_8.grid(row=1,column=2)

btn_9=Button(root, text='9',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(9))
btn_9.grid(row=1,column=3)

btn_add=Button(root, text='+',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_operator("+"))
btn_add.grid(row=1,column=4)

btn_root=Button(root, text='√',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_operator('√'))
btn_root.grid(row=2,column=0)

btn_4=Button(root, text='4',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(4))
btn_4.grid(row=2,column=1)

btn_5=Button(root, text='5',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(5))
btn_5.grid(row=2,column=2)

btn_6=Button(root, text='6',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(6))
btn_6.grid(row=2,column=3)

btn_sub=Button(root, text='-',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_operator('-'))
btn_sub.grid(row=2,column=4)

btn_sin=Button(root, text='sin',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_operator('sin'))
btn_sin.grid(row=3,column=0)

btn_cos=Button(root, text='cos',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_operator('cos'))
btn_cos.grid(row=4,column=0)

btn_1=Button(root, text='1',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(1))
btn_1.grid(row=3,column=1)

btn_2=Button(root, text='2',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(2))
btn_2.grid(row=3,column=2)

btn_3=Button(root, text='3',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_digit(3))
btn_3.grid(row=3,column=3)

btn_div=Button(root, text='÷',height=2, width=4,fg='white', bg='#16324F',font=('verdana',14),command=lambda:get_operator('÷'))
btn_div.grid(row=3,column=4)

btn_c=Button(root, text='c',height=2, width=4,fg='#B0E0E6', bg="#8D0B12",font=('arial',14),command=lambda:clear())
btn_c.grid(row=4,column=1)

btn_0=Button(root, text='0',height=2, width=4,fg='white', bg="#16324F",font=('verdana',14),command=lambda:get_digit(0))
btn_0.grid(row=4,column=2)

btn_=Button(root, text='=',height=2, width=4,fg='white', bg="#16324F",font=('verdana',14),command=lambda:get_result ( ))
btn_.grid(row=4,column=3)

btn_pi=Button(root, text='.',height=2, width=4,fg='white', bg="#16324F",font=('verdana',14),command=lambda:get_digit('.'))
btn_pi.grid(row=4,column=4)

btn_tan=Button(root, text=' tan ',height=2, width=4,fg='white', bg="#16324F",font=('verdana',14),command=lambda:get_operator('tan'))
btn_tan.grid(row=5,column=0)

btn_log=Button(root, text='log',height=2, width=4,fg='white', bg="#16324F",font=('verdana',14),command=lambda:get_operator('log'))
btn_log.grid(row=5,column=1)

btn_log=Button(root, text='x²',height=2, width=4,fg='white', bg="#16324F",font=('verdana',14),command=lambda:get_operator('x2'))
btn_log.grid(row=5,column=2)

btn_log=Button(root, text='x⁻¹',height=2, width=4,fg='white', bg="#16324F",font=('verdana',14),command=lambda:get_operator('x-1'))
btn_log.grid(row=5,column=3)

btn_log=Button(root, text='x!',height=2, width=4,fg='white', bg="#16324F",font=('verdana',14),command=lambda:get_operator('x!'))
btn_log.grid(row=5,column=4)








root.mainloop()





 
