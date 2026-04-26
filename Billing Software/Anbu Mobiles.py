current_bill_no = None
import tempfile
from tkinter import *
from tkinter import messagebox
import os,tempfile
import datetime
import webbrowser
import urllib.parse
import sqlite3
conn = sqlite3.connect("billing.db")
cursor = conn.cursor()

#function Part
cursor.execute("""
CREATE TABLE IF NOT EXISTS bills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    phone TEXT,
    gst TEXT,
    bill_text TEXT,
    total REAL,
    date TEXT
)
""")

conn.commit()
if not os.path.exists("billno.txt"):
    with open("billno.txt", "w") as f:
        f.write("1")
def get_bill_number():
    cursor.execute("SELECT MAX(id) FROM bills")
    result = cursor.fetchone()[0]
    return 1 if result is None else result + 1

def clear():
    global current_bill_no
    current_bill_no = None

    mcfEntry.delete(0,END)
    kmEntry.delete(0,END)
    chargerEntry.delete(0,END)
    AccessoiriesEntry.delete(0,END)
    mtEntry.delete(0,END)
    otherEntry.delete(0,END)

    mcfqtyEntry.delete(0,END)
    kmqtyEntry.delete(0, END)
    chargerqtyEntry.delete(0, END)
    AccessoiriesqtyEntry.delete(0, END)
    mtqtyEntry.delete(0, END)
    otherqtyEntry.delete(0, END)

    productpriceEntry.delete(0,END)
    productstaxEntry.delete(0,END)

    nameEntry.delete(0,END)
    phoneEntry.delete(0,END)
    billEntry.delete(0,END)
    gstEntry.delete(0,END)

    textarea.delete(1.0,END)

    mcfEntry.insert(0,"0")
    kmEntry.insert(0,"0")
    chargerEntry.insert(0,"0")
    AccessoiriesEntry.insert(0,"0")
    mtEntry.insert(0,"0")
    otherEntry.insert(0,"0")

    mcfqtyEntry.insert(0, "0")
    kmqtyEntry.insert(0, "0")
    chargerqtyEntry.insert(0, "0")
    AccessoiriesqtyEntry.insert(0, "0")
    mtqtyEntry.insert(0, "0")
    otherqtyEntry.insert(0, "0")

def send_whatsapp():
    if textarea.get(1.0, END) == '\n':
        messagebox.showerror('Error', 'Bill is Empty')
        return
    phone = phoneEntry.get()
    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror('Error', 'Enter valid 10 digit phone number')
        return
    phone = "91" + phone
    message = textarea.get(1.0, END)
    encoded_message = urllib.parse.quote(message)
    url = f"https://wa.me/{phone}?text={encoded_message}"
    webbrowser.open(url)

def print_bill():
    if textarea.get(1.0,END)=='\n':
        messagebox.showerror('Error','Bill is Empty')
    else:
        file=tempfile.mktemp('.txt')
        open(file,'w').write(textarea.get(1.0,END))
        os.startfile(file,'print')

def search_bill():
    bill_id = billEntry.get()
    cursor.execute("SELECT bill_text FROM bills WHERE id=?", (bill_id,))
    result = cursor.fetchone()
    if result:
        textarea.delete(1.0, END)
        textarea.insert(END, result[0])
    else:
        messagebox.showerror("Errror", "Bill not found")

def save_bill():
    global current_bill_no, textarea
    bill_no = current_bill_no
    folder = "E:/MyBills"
    if not os.path.exists(folder):
        os.mkdir(folder)
    file = open(f"{folder}/{bill_no}.txt", "w")
    file.write(textarea.get(1.0, END))
    file.close()
    current_bill_no = None
    
    bill_content = textarea.get(1.0, END)
    if not os.path.exists("bills"):
        os.mkdir("bills")
    file = open(f'bills/{bill_no}.txt', 'w')
    file.write(bill_content)
    file.close()
    messagebox.showinfo("Saved", f'Bill {bill_no} saved automatically')

    name = nameEntry.get()
    phone = phoneEntry.get()
    gst = gstEntry.get()
    total = productpriceEntry.get()
    date = now.strftime("%d-%m-%Y %H:%M")
    total = float(total.replace(" Rs", ""))

    cursor.execute("""
    INSERT INTO bills (customer_name, phone, gst, bill_text, total, date)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, phone, gst, bill_content, total, date))

    conn.commit()
    messagebox.showinfo("Success", "Bill saved successfully!")

billnumber= get_bill_number()
now=datetime.datetime.now()
current_bill_no = None
def billarea():
    global textarea, current_bill_no
    if current_bill_no is None:
        current_bill_no = get_bill_number()
    if nameEntry.get()==''or phoneEntry.get()=='':
        messagebox.showerror('Error', "Customer Details Are Required")
    elif phoneEntry.get()=='':
        messagebox.showerror('Error', "Invalid Phone Number")
    elif productpriceEntry.get()=='':
        messagebox.showerror('Error', "No Products are Selected")
    elif productpriceEntry.get()=='0 Rs':
        messagebox.showerror('Error', "No Products are Selected")
    else:
        textarea.delete(1.0,END)

        textarea.insert(END,"\t\t\t\t**Welcome To Anbu Mobile's**\n")
        textarea.insert(END, "\t\t\t     Madurai Main Road, Sempatty-624707\n")
        textarea.insert(END,"\t\t\t\t    **Call: 7811086070**\n")
        textarea.insert(END,f'\nBill Number: {current_bill_no}\t\t\t\t\t{now.strftime("Date: %d-%m-%Y %H:%M")}')
        textarea.insert(END,f'\nCustomer Name: {nameEntry.get()}')
        textarea.insert(END,f'\nCustomer Phone Number: {phoneEntry.get()}')
        textarea.insert(END,'\n================================================================================')
        textarea.insert(END,"\n  Product\t\t\tPer Rate\tQty\t\tTotal Amount")
        textarea.insert(END,'\n================================================================================\n')
        if mcfEntry.get()!='0':
            textarea.insert(END,f' Mobile Combo+Frame\t\t{mcfEntry.get()}\t\t{mcfqtyEntry.get()}\t\t{mcfprice} Rs\n')
        if kmEntry.get()!='0':
            textarea.insert(END, f' Keypad Mobile\t\t\t{kmEntry.get()}\t\t{kmqtyEntry.get()}\t\t{kmprice} Rs\n')
        if chargerEntry.get()!='0':
            textarea.insert(END, f' Charger\t\t\t{chargerEntry.get()}\t\t{chargerqtyEntry.get()}\t\t{chargerprice} Rs\n')
        if AccessoiriesEntry.get()!='0':
            textarea.insert(END, f' Accessoiries\t\t\t{AccessoiriesEntry.get()}\t\t{AccessoiriesqtyEntry.get()}'
                                 f'\t\t{Accessoiriesprice} Rs\n')
        if mtEntry.get()!='0':
            textarea.insert(END, f' Money Transfer\t\t\t{mtEntry.get()}\t\t{mtqtyEntry.get()}\t\t{mtprice} Rs\n')
            textarea.insert(END, f' Service Charge\t\t\t\t\t\t\t{mtcharge} Rs\n')
        if otherEntry.get() != '0':
            textarea.insert(END, f' Others\t\t\t\t{otherEntry.get()}\t\t{otherqtyEntry.get()}\t\t{otherprice} Rs\n')
        textarea.insert(END,'\n--------------------------------------------------------------------------------\n')

        if productstaxEntry.get()!='0 Rs':
            textarea.insert(END, f"\t\t\t\tTotal Bill\t\t\t{totalbills} Rs")
        textarea.insert(END,'\n--------------------------------------------------------------------------------')

        textarea.insert(END,"\n\n\n\t Customer's Sign\t\t\t\tAuthorised Signature")

        save_bill()

def gstbillarea():
    global textarea, current_bill_no
    if nameEntry.get() == '' or phoneEntry.get() == '':
        messagebox.showerror('Error', "Customer Details Are Required")
    elif phoneEntry.get() == '':
        messagebox.showerror('Error', "Invalid Phone Number")
    elif productpriceEntry.get() == '':
        messagebox.showerror('Error', "No Products are Selected")
    elif productpriceEntry.get() == '0 Rs':
        messagebox.showerror('Error', "No Products are Selected")
    else:
        if current_bill_no is None:
            current_bill_no = get_bill_number()
        textarea.delete(1.0, END)

        textarea.insert(END,"\t\t\t\t**Welcome To Anbu Mobile's**\n")
        textarea.insert(END, "\t\t\t     Madurai Main Road, Sempatty-624707\n")
        textarea.insert(END,"\t\t\t\t    **Call: 7811086070**\n")
        textarea.insert(END,"\t\t\t\t   GSTNO.: 33ERTPR3340QIZX")
        textarea.insert(END,f'\nBill Number: {current_bill_no}\t\t\t\t\t{now.strftime("Date: %d-%m-%Y %H:%M")}')
        textarea.insert(END,f'\nCustomer Name: {nameEntry.get()}')
        textarea.insert(END,f'\nCustomer Phone Number: {phoneEntry.get()}\t\t\tGSTIN: {gstEntry.get()}')
        textarea.insert(END,'\n================================================================================')
        textarea.insert(END,"\n  Product\t\t\tPer Rate\tQty\t\tTotal Amount")
        textarea.insert(END,'\n================================================================================\n')
        if mcfEntry.get()!='0':
            textarea.insert(END,
                            f' Mobile Combo+Frame\t\t{mcfEntry.get()}\t\t{mcfqtyEntry.get()}\t\t{mcfprice} Rs\n')
        if kmEntry.get() != '0':
            textarea.insert(END, f' Keypad Mobile\t\t\t{kmEntry.get()}\t\t{kmqtyEntry.get()}\t\t{kmprice} Rs\n')
        if chargerEntry.get() != '0':
            textarea.insert(END,
                            f' Charger\t\t\t{chargerEntry.get()}\t\t{chargerqtyEntry.get()}\t\t{chargerprice} Rs\n')
        if AccessoiriesEntry.get() != '0':
            textarea.insert(END, f' Accessoiries\t\t\t{AccessoiriesEntry.get()}\t\t{AccessoiriesqtyEntry.get()}'
                                 f'\t\t{Accessoiriesprice} Rs\n')
        if mtEntry.get() != '0':
            textarea.insert(END, f' Money Transfer\t\t\t{mtEntry.get()}\t\t{mtqtyEntry.get()}\t\t{mtprice} Rs\n')
        if otherEntry.get() != '0':
            textarea.insert(END, f' Others\t\t\t\t{otherEntry.get()}\t\t{otherqtyEntry.get()}\t\t{otherprice} Rs\n')

        textarea.insert(END, '\n--------------------------------------------------------------------------------')

        if productstaxEntry.get() != '0 Rs':
            textarea.insert(END,f'\n\t\t\t\t\tTotal Amount\t\t{finalbill} Rs')
            textarea.insert(END,f'\n\t\t\t\t           SGST %\t\t18%')
            textarea.insert(END,f'\n\t\t\t\t           CGST %\t\t18%\n')
            textarea.insert(END, '................................................................................\n')
            textarea.insert(END, f"\t\t\t\t\tGrand Total\t\t{gstbill} Rs")
        textarea.insert(END, '\n--------------------------------------------------------------------------------')
        textarea.insert(END,"\n\n\n\t Customer's Sign\t\t\t\tAuthorised Signature")


        save_bill()

def total():
    global mcfprice,kmprice,chargerprice,Accessoiriesprice,mtprice,otherprice,mtcharge
    global gsttotalbills,totalbills,gstbill,finalbill

    mcfprice=int(mcfEntry.get())*int(mcfqtyEntry.get())
    kmprice=int(kmEntry.get())*int(kmqtyEntry.get())
    chargerprice=int(chargerEntry.get())*int(chargerqtyEntry.get())
    Accessoiriesprice=int(AccessoiriesEntry.get())*int(AccessoiriesqtyEntry.get())
    mtprice=int(mtEntry.get())*int(mtqtyEntry.get())
    mtcharge=int(mtEntry.get())/100*2
    otherprice=int(otherEntry.get())*int(otherqtyEntry.get())

    totalproductprice=mcfprice+kmprice+chargerprice+Accessoiriesprice+mtprice+otherprice+mtcharge
    productpriceEntry.delete(0,END)
    productpriceEntry.insert(0,f"{totalproductprice} Rs")

    productstax=totalproductprice*0.18
    finaltax=round(productstax)
    productstaxEntry.delete(0,END)
    productstaxEntry.insert(0,str(finaltax)+' Rs')

    gsttotalbills=totalproductprice+productstax
    gstbill=round(gsttotalbills)
    totalbills=totalproductprice
    finalbill=round(totalbills)

#GUI Part
#root= Sample Name
root=Tk()
root.title("Anbu Mobiles Billing Software") #title of the Program
root.geometry("1922x1080") #Program Size
try:
    root.iconbitmap('logo.ico')
except:
    pass
headinglabel=Label(root,text="md;G nkhigy;]; nrk;gl;b",#tamil
                   font=("baamini",30,'bold','underline'),bg="gray20",fg="gold",bd=12,relief=GROOVE)
headinglabel.pack(fill=X)

#Customer Details
customer_details_frame=LabelFrame(root,text="Customer Details",font=("Times New Roman",15,'bold'),
                                  fg="gold",bd=8,relief=RIDGE,bg="gray20")
customer_details_frame.pack(fill=X)

namelabel=Label(customer_details_frame,text="Name",font=("Arial Black",15),fg="white",bg="gray20")
namelabel.grid(row=0,column=0,padx=20,pady=2)

nameEntry=Entry(customer_details_frame,font=("Cambria",15),bd=7,width=18)
nameEntry.grid(row=0,column=1,padx=8)

phonelabel=Label(customer_details_frame,text="Phone No.",font=("Arial Black",15),fg="white",bg="gray20")
phonelabel.grid(row=0,column=2,padx=20,pady=2)

phoneEntry=Entry(customer_details_frame,font=("Cambria",15),bd=7,width=18)
phoneEntry.grid(row=0,column=3,padx=8)

#Bill Details
billlabel=Label(customer_details_frame,text="Bill No.",font=("Arial Black",15),fg="white",bg="gray20")
billlabel.grid(row=0,column=4,padx=20,pady=2)

billEntry=Entry(customer_details_frame,font=("Cambria",15),bd=7,width=18)
billEntry.grid(row=0,column=5,padx=8)

searchButton=Button(customer_details_frame,text="SEARCH",font=("Arial Black",15,'bold'),bd=7,command=search_bill)
searchButton.grid(row=0,column=6,padx=20,pady=8)

#GST Button
gstlabel=Label(customer_details_frame,text="GST No.",font=("Arial Black",15),fg="white",bg="gray20")
gstlabel.grid(row=1,column=2,padx=20,pady=2)

gstEntry=Entry(customer_details_frame,font=("Cambria",15),bd=7,width=35)
gstEntry.grid(row=1,column=3,padx=8)

#Product Details
productsFrame=Frame(root)
productsFrame.pack(pady=5)

listFrame=LabelFrame(productsFrame,text="List",font=("Times New Roman",15,'bold'),
                                  fg="gold",bd=8,relief=RIDGE,bg="gray20")
listFrame.grid(row=0,column=0)

mcflabel=Label(listFrame, text="Mobile Combo+Frame",font=("Arial Black",15),fg="white",bg="gray20")
mcflabel.grid(row=0,column=0,pady=15,padx=10,sticky='w')

mcfEntry=Entry(listFrame,font=("Cambria",15),width=10,bd=5)
mcfEntry.grid(row=0,column=1,pady=15,padx=10)
mcfEntry.insert(0,0)

kmlabel=Label(listFrame, text="Keypad Mobile's",font=("Arial Black",15),fg="white",bg="gray20")
kmlabel.grid(row=1,column=0,pady=15,padx=10,sticky='w')

kmEntry=Entry(listFrame,font=("Cambria",15),width=10,bd=5)
kmEntry.grid(row=1,column=1,pady=15,padx=10)
kmEntry.insert(0,0)

chargerlabel=Label(listFrame, text="Charger",font=("Arial Black",15),fg="white",bg="gray20")
chargerlabel.grid(row=2,column=0,pady=15,padx=10,sticky='w')

chargerEntry=Entry(listFrame,font=("Cambria",15),width=10,bd=5)
chargerEntry.grid(row=2,column=1,pady=15,padx=10)
chargerEntry.insert(0,0)

Accessoirieslabel=Label(listFrame, text="Mobile Accessoires",font=("Arial Black",15),fg="white",bg="gray20")
Accessoirieslabel.grid(row=3,column=0,pady=15,padx=10,sticky='w')

AccessoiriesEntry=Entry(listFrame,font=("Cambria",15),width=10,bd=5)
AccessoiriesEntry.grid(row=3,column=1,pady=15,padx=10)
AccessoiriesEntry.insert(0,0)

mtlabel=Label(listFrame, text="Money Transfer",font=("Arial Black",15),fg="white",bg="gray20")
mtlabel.grid(row=4,column=0,pady=15,padx=10,sticky='w')

mtEntry=Entry(listFrame,font=("Cambria",15),width=10,bd=5)
mtEntry.grid(row=4,column=1,pady=15,padx=10)
mtEntry.insert(0,0)

otherlabel=Label(listFrame, text="Others",font=("Arial Black",15),fg="white",bg="gray20")
otherlabel.grid(row=5,column=0,pady=15,padx=10,sticky='w')

otherEntry=Entry(listFrame,font=("Cambria",15),width=10,bd=5)
otherEntry.grid(row=5,column=1,pady=15,padx=10)
otherEntry.insert(0,0)

#====================Quantity Frame=====================================
qtyFrame=LabelFrame(productsFrame,text="Quantity",font=("Times New Roman",15,'bold'),
                                  fg="gold",bd=8,relief=RIDGE,bg="gray20")
qtyFrame.grid(row=0,column=2,pady=10)

mcfqtylabel=Label(qtyFrame, text=" ",font=("Arial Black",15),fg="white",bg="gray20")
mcfqtylabel.grid(row=0,column=2,pady=15,padx=10,sticky='w')

mcfqtyEntry=Entry(qtyFrame,font=("Cambria",15),width=10,bd=5)
mcfqtyEntry.grid(row=0,column=3,pady=15,padx=10)
mcfqtyEntry.insert(0,0)

kmqtylabel=Label(qtyFrame, text=" ",font=("Arial Black",15),fg="white",bg="gray20")
kmqtylabel.grid(row=1,column=2,pady=15,padx=10,sticky='w')

kmqtyEntry=Entry(qtyFrame,font=("Cambria",15),width=10,bd=5)
kmqtyEntry.grid(row=1,column=3,pady=15,padx=10)
kmqtyEntry.insert(0,0)

chargerqtylabel=Label(qtyFrame, text=" ",font=("Arial Black",15),fg="white",bg="gray20")
chargerqtylabel.grid(row=2,column=2,pady=15,padx=10,sticky='w')

chargerqtyEntry=Entry(qtyFrame,font=("Cambria",15),width=10,bd=5)
chargerqtyEntry.grid(row=2,column=3,pady=15,padx=10)
chargerqtyEntry.insert(0,0)

Accessoiriesqtylabel=Label(qtyFrame, text=" ",font=("Arial Black",15),fg="white",bg="gray20")
Accessoiriesqtylabel.grid(row=3,column=2,pady=15,padx=10,sticky='w')

AccessoiriesqtyEntry=Entry(qtyFrame,font=("Cambria",15),width=10,bd=5)
AccessoiriesqtyEntry.grid(row=3,column=3,pady=15,padx=10)
AccessoiriesqtyEntry.insert(0,0)

mtqtylabel=Label(qtyFrame, text=" ",font=("Arial Black",15),fg="white",bg="gray20")
mtqtylabel.grid(row=4,column=2,pady=15,padx=10,sticky='w')

mtqtyEntry=Entry(qtyFrame,font=("Cambria",15),width=10,bd=5)
mtqtyEntry.grid(row=4,column=3,pady=15,padx=10)
mtqtyEntry.insert(0,0)

otherqtylabel=Label(qtyFrame, text=" ",font=("Arial Black",15),fg="white",bg="gray20")
otherqtylabel.grid(row=5,column=2,pady=15,padx=10,sticky='w')

otherqtyEntry=Entry(qtyFrame,font=("Cambria",15),width=10,bd=5)
otherqtyEntry.grid(row=5,column=3,pady=15,padx=10)
otherqtyEntry.insert(0,0)


#====================Billing Frame=====================================
billFrame=Frame(productsFrame,bd=8,relief=GROOVE)
billFrame.grid(row=0,column=4,padx=10)
billarealabel=Label(billFrame,text="Bill Area",font=("Times New Roman",30,'bold'),bd=7,relief=RIDGE)
billarealabel.pack(fill=X)

Scrollbar=Scrollbar(billFrame,orient=VERTICAL)
Scrollbar.pack(side=RIGHT,fill=Y)
textarea=Text(billFrame,height=21,width=90,yscrollcommand=Scrollbar.set)
textarea.pack()
Scrollbar.config(command=textarea.yview)

#=======================================Bill Menu========================================
billmenuFrame=LabelFrame(root,text="Bill Menu",font=("Times New Roman",15,'bold'),
                                  fg="gold",bd=8,relief=RIDGE,bg="gray20")
billmenuFrame.pack()

productpricelabel=Label(billmenuFrame, text="Product Price",font=("Arial Black",15),fg="white",bg="gray20")
productpricelabel.grid(row=0,column=0,pady=12,padx=18,sticky='w')

productpriceEntry=Entry(billmenuFrame,font=("Cambria",15),width=10,bd=5)
productpriceEntry.grid(row=0,column=1,pady=12,padx=18,sticky='w')

productstaxlabel=Label(billmenuFrame, text="Product Tax",font=("Arial Black",15),fg="white",bg="gray20")
productstaxlabel.grid(row=2,column=0,pady=12,padx=18,sticky='w')

productstaxEntry=Entry(billmenuFrame,font=("Cambria",15),width=10,bd=5)
productstaxEntry.grid(row=2,column=1,pady=12,padx=18,sticky='w')

buttonFrame=Frame(billmenuFrame,bd=8,relief=GROOVE)
buttonFrame.grid(row=0,column=4,rowspan=3)

#GST Total
totalbutton=Button(buttonFrame,text="Total",font=("Arial Black",15,'bold'),bg="gray20",fg="white",
                   bd=5,width=10,pady=8,command=total)
totalbutton.grid(row=0,column=0,pady=20,padx=5)

#Without GST Total
gstbillbutton=Button(buttonFrame,text="GST Bill",font=("Arial Black",15,'bold'),bg="gray20",fg="white",
                   bd=5,width=10,pady=8,command=gstbillarea)
gstbillbutton.grid(row=0,column=1,pady=20,padx=5)

#Bill Button
billbutton=Button(buttonFrame,text="Bill",font=("Arial Black",15,'bold'),bg="gray20",fg="white",
                  bd=5,width=10,pady=8,command=billarea)
billbutton.grid(row=0,column=2,pady=20,padx=5)

whatsappbutton = Button(buttonFrame, text="WhatsApp", font=("Arial Black",15,'bold'),bg="gray20",fg="white",
                   bd=5,width=10,pady=8,command=send_whatsapp)
whatsappbutton.grid(row=0,column=3,pady=20,padx=5)

printbutton=Button(buttonFrame,text="Print",font=("Arial Black",15,'bold'),bg="gray20",fg="white",
                   bd=5,width=10,pady=8,command=print_bill)
printbutton.grid(row=0,column=4,pady=20,padx=5)

clearbutton=Button(buttonFrame,text="Clear",font=("Arial Black",15,'bold'),bg="gray20",fg="white",
                   bd=5,width=10,pady=8,command=clear)
clearbutton.grid(row=0,column=6,pady=20,padx=5)

root.mainloop()
