from tkinter import *
import math
root=Tk()
root.title("GUI CALCULATOR")
entry=Entry(root,bg="#000000",fg="#FFFFFF",justify=RIGHT,borderwidth=10,relief=SUNKEN,font=("Helvetica", 22, "bold"))

entry.grid(row=0,column=0,columnspan=4,padx=5,pady=5,sticky="nsew")
buttons=["7","8","9","<-",
         "4","5","6","+",
         "1","2","3","-",
         "0",".","Ac","/",
         "=","(",")","*"]
rows=1
col=0
def click(value):
  try:
   if(value=="="):
    result=eval(entry.get())
    entry.delete(0,END)
    entry.insert(0,result)
   elif value == "<-":
    entry.delete(len(entry.get()) - 1)
  
   elif(value=="Ac"):
    entry.delete(0,END)
 
   else:entry.insert(END,value)

  except Exception as e:
     entry.delete(0,END)
     entry.insert(0,"error!")

for button in buttons:
    if(rows==5 and col!=3 ):
     Button(root,bg="#767272",fg="white",text=button,height=1,width=1,borderwidth=10,relief="groove", bd=8,font=("Consolas",24),command=lambda b=button:click(b)).grid(row=rows,column=col,sticky="nsew")
       
    elif(col==3):

     Button(root,bg="#EB7B43",fg="white",text=button,height=1,width=1,borderwidth=10,relief="groove", bd=8,   font=("Segoe UI", 16, "bold"),command=lambda b=button:click(b)).grid(row=rows,column=col,sticky="nsew")
    else:
       
     Button(root,bg="#3D3B3A",fg="white",text=button,height=1,width=1,borderwidth=10,relief="groove", bd=8,font=("Consolas", 24),command=lambda b=button:click(b)).grid(row=rows,column=col,sticky="nsew")
    col+=1
    if(col==4):
        rows+=1
        col=0
for i in range(5):
    root.rowconfigure(i, weight=1)

for i in range(4):
    root.columnconfigure(i, weight=1)
root.mainloop()