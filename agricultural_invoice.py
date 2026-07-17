import tkinter as tk 
from tkinter import ttk, messagebox
from datetime import datetime
BG = "lightgreen" # سبز ملایم 
FG = "darkgreen" # سبز تیره 
BTN = "cyan" # دکمه سبز روشن 
invoice_number = 1001
invoice_date = datetime.now().strftime("%Y/%m/%d")
root = tk.Tk()
root.title("سیستم فاکتور فروش محصولات کشاورزی 🌾")
root.geometry("950x600") 
root.configure(bg=BG)
lbl_invoice = tk.Label(
    root,
    text=f"شماره فاکتور: {invoice_number}    تاریخ: {invoice_date}",
    bg=BG,
    fg=FG,
    font=("tahoma", 12, "bold")
)

lbl_invoice.pack(pady=5)

 #فرم اطلاعات مشتری 
frame_customer = tk.LabelFrame(root, text=" اطلاعات مشتری 🧑‍🌾 ",
                               bg=BG, fg=FG, font=("tahoma", 12, "bold")) 
frame_customer.pack(fill="x", padx=10, pady=10)
tk.Label(frame_customer, text="نام:", bg=BG).grid(row=0, column=0, padx=5, pady=5)
tk.Label(frame_customer, text="شماره تماس:", bg=BG).grid(row=0, column=2, padx=5, pady=5)
tk.Label(frame_customer, text="آدرس:", bg=BG).grid(row=1, column=0, padx=5, pady=5) 
tk.Label(frame_customer, text="استان:", bg=BG).grid(row=1, column=2, padx=5, pady=5)
entry_name = tk.Entry(frame_customer)
entry_name.grid(row = 0 , column = 1)
entry_phone = tk.Entry(frame_customer)
entry_phone.grid(row=0, column=3)
entry_address = tk.Entry(frame_customer)
entry_address.grid(row=1, column=1)
entry_state = tk.Entry(frame_customer)
entry_state.grid(row=1, column=3)

# فرم جدول اقلام 
frame_items = tk.LabelFrame(root, text=" اقلام فاکتور 🌽 ", bg=BG, fg=FG, font=("tahoma", 12, "bold"))
frame_items.pack(fill="both", expand=True, padx=10, pady=10)
columns = ("name", "count", "price", "total") 
tree = ttk.Treeview(frame_items, columns=columns, show="headings", height=10)
tree.heading("name", text="نام کالا") 
tree.heading("count", text="تعداد")
tree.heading("price", text="قیمت واحد")
tree.heading("total", text="مبلغ کل")
tree.column("name", width=200) 
tree.column("count", width=80)
tree.column("price", width=120)
tree.column("total", width=120)
tree.pack(fill="both", expand=True)
# فرم اضافه و ویرایش  قلم 
frame_add = tk.Frame(root, bg=BG) 
frame_add.pack(fill="x", padx=10)
tk.Label(frame_add, text="کالا:", bg=BG).grid(row=0, column=0)
entry_item = tk.Entry(frame_add, width=20)
entry_item.grid(row=0, column=1)
tk.Label(frame_add, text="تعداد:", bg=BG).grid(row=0, column=2)
entry_count = tk.Entry(frame_add, width=10)
entry_count.grid(row=0, column=3)
tk.Label(frame_add, text="قیمت:", bg=BG).grid(row=0, column=4) 
entry_price = tk.Entry(frame_add, width=10)
entry_price.grid(row=0, column=5)
# محاسبات 
lbl_subtotal = tk.Label(root, text="جمع کل: 0", bg=BG, fg=FG, font=("tahoma", 12))
lbl_tax = tk.Label(root, text="مالیات (9%): 0", bg=BG, fg=FG, font=("tahoma", 12)) 
lbl_final = tk.Label(root, text="مبلغ نهایی: 0", bg=BG, fg=FG, font=("tahoma", 12, "bold"))
lbl_subtotal.pack()
lbl_tax.pack()
lbl_final.pack()
def update_totals():
    subtotal = 0 
    for child in tree.get_children():
        subtotal += int(tree.item(child)["values"][3])
    tax = int(subtotal * 0.09)
    final = subtotal + tax
    lbl_subtotal.config(text=f"جمع کل: {subtotal}")
    lbl_tax.config(text=f"مالیات (9%): {tax}") 
    lbl_final.config(text=f"مبلغ نهایی: {final}")
# دکمه ها : افزودن و ویرایش و حذف 
def add_item():
    try: 
        name = entry_item.get()
        count_str = entry_count.get()
        price_str= entry_price.get()
        if not name : 
            messagebox.showerror("خطلا"," نام کالا نمی تواند خالی باشد")
        
            return
        if not count_str.isdigit():
            messagebox.showerror("خطا یک عدد صحیح و مثبت باشد ")
            return 
        count = int(count_str)
        price = int (price_str)
    
        total = count * price
        #اضافه کردن ایتم به جدول 
        tree.insert("", tk.END, values=(name, count, price, total))
        update_totals() 
        entry_item.delete(0 ,tk.END)
        entry_count.delete(0 ,tk.END)
        entry_price.delete(0 ,tk.END)
        
    except  Exception as e :
        messagebox.showerror("خطا", f"خطایی زخ داده {e}")   
def delete_item():
    selected = tree.selection()
    if selected:
        tree.delete(selected)
        update_totals()
def edit_item():
    selected = tree.selection() 
    if not selected:
        return
    values = tree.item(selected)["values"]
    entry_item.delete(0, tk.END) 
    entry_count.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_item.insert(0, values[0]) 
    entry_count.insert(0, values[1])
    entry_price.insert(0, values[2])
    tree.delete(selected) 
    update_totals()
tk.Button(frame_add, text="➕ افزودن", bg=BTN, command=add_item).grid(row=0, column=6, padx=10)
tk.Button(frame_add, text="✏️ ویرایش", bg=BTN, command=edit_item).grid(row=0, column=7, padx=10)
tk.Button(frame_add, text="🗑️ حذف", bg=BTN, command=delete_item).grid(row=0, column=8, padx=10)

# دکمه های اصلی 
frame_buttons = tk.Frame(root, bg=BG)
frame_buttons.pack(pady=10) 
def new_invoice():
    entry_name.delete(0, tk.END) 
    entry_phone.delete(0, tk.END) 
    entry_address.delete(0, tk.END) 
    entry_state.delete(0, tk.END) 
    for i in tree.get_children():
        tree.delete(i)
        update_totals()
def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")

def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")

def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")

    return filename

def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")

    return filename

def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")

    return filename

def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")
def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")

    return filename

def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")

    return filename

def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی\n")
        file.write("=" * 40 + "\n")
        file.write(f"شماره فاکتور: {invoice_number}\n")
        file.write(f"تاریخ: {invoice_date}\n\n")

        file.write(f"نام مشتری: {entry_name.get()}\n")
        file.write(f"شماره تماس: {entry_phone.get()}\n")
        file.write(f"آدرس: {entry_address.get()}\n")
        file.write(f"استان: {entry_state.get()}\n\n")

        file.write("اقلام:\n")
        file.write("-" * 40 + "\n")

        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا: {values[0]} | تعداد: {values[1]} | قیمت: {values[2]} | مبلغ: {values[3]}\n"
            )

        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n")
        file.write(lbl_tax.cget("text") + "\n")
        file.write(lbl_final.cget("text") + "\n")
def save_invoice():
    filename = f"Invoice_{invoice_number}.txt"
    with open(filename,"w",encoding="utf-8") as file:
        file.write("سیستم فاکتور فروش محصولات کشاورزی \n")
        file.write('=' * 40 + "\n")
        file.write(f"شماره فاکتور : {invoice_number}\n")
        file.write(f"تاریخ :{invoice_date}\n\n")
        
        file.write(f"نام مشتری :{entry_name.get()}\n")
        file.write(f"شماره تماس :{entry_phone.get()}\n")
        file.write(f"آدرس :{entry_address.get()}\n")
        file.write(f"استان :{entry_state.get()}\n\n")
        file.write("اقلام : \n")
        file.write("-" * 40 + "\n")
        
        for child in tree.get_children():
            values = tree.item(child)["values"]
            file.write(
                f"کالا : {values[0]} | تعداد : {values[1]} | قیمت : {values[2]} | مبلغ : {values[3]}\n"
                )
        file.write("\n")
        file.write(lbl_subtotal.cget("text") + "\n") 
        file.write(lbl_tax.cget("text") + "\n") 
        file.write(lbl_final.cget("text") + "\n") 
    return filename

def print_invoice():
    print("دکمه چاپ اجرا شد ")
    filename = save_invoice()
    messagebox.showinfo(
        "ذخیره فاکتور",
        f"فاکتور با موفقیت ذخیره شد.\n\nنام فایل:\n{filename}"
    )
    
tk.Button(frame_buttons, text="فاکتور جدید", bg=BTN, width=12, command=new_invoice).grid(row=0, column=0, padx=10) 
tk.Button(frame_buttons, text="چاپ فاکتور", bg=BTN, width=12, command=print_invoice).grid(row=0, column=1, padx=10)
tk.Button(frame_buttons, text="خروج", bg="#ef5350", width=12, command=root.quit).grid(row=0, column=2, padx=10)
root.mainloop()  
    
           