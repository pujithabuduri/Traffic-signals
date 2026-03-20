from tkinter import*
from tkinter import messagebox
tra_sig=Tk()
tra_sig.geometry("450x450")
def sig1():
    messagebox.showinfo("red","stop your vehicle")
def sig2():
    messagebox.showinfo("yellow","be ready to go")
def sig3():
    messagebox.showinfo("green","you can go")
f1=Frame(tra_sig,width=450,height=150,bg="red")
f1.pack()
f2=Frame(tra_sig,width=450,height=150,bg="yellow")
f2.pack()
f3=Frame(tra_sig,width=450,height=150,bg="green")
f3.pack()

b1=Button(f1,text="stop",fg="red",padx=15,pady=15,command=sig1)
b1.place(x=177,y=47)
b1=Button(f2,text="ready",fg="yellow",padx=15,pady=15,command=sig2)
b1.place(x=177,y=47)
b1=Button(f3,text="go",fg="green",padx=15,pady=15,command=sig3)
b1.place(x=182,y=47)
tra_sig.mainloop()


