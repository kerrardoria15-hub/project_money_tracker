import tkinter as tk

root = tk.Tk()
root.title("Money Tracker")
root.geometry("1000x800")
root.configure(bg= "#D8C3A5" )



#titre
frm_title = tk.Frame(
    root,
    bg ="white",
    padx = 25,
    pady = 8,
    highlightbackground = "#B89F7D",
    highlightthickness = 2
    )
frm_title.pack(pady = (25,15))

lbl_title = tk.Label(
    frm_title,
    text = "My Money Tracker",
        font = ("Georgia" , 30 , "bold"),
        fg = "#6B4632",
        bg = "white",
        )
lbl_title.pack(pady = (15,15))


total_budget = 0
current_currency = "DA"
activities = []

#first frame
frm_input = tk.Frame(
    root,
    bg = "white",
    padx = 40,
    pady = 20,
    highlightbackground = "#B89F7D",
    highlightthickness = 2
)
frm_input.pack( fill = "x" , padx=30 , pady=15)

#total
frm_total = tk.Frame(frm_input , bg = "white")
frm_total.pack(side = "left")

lbl_total = tk.Label(
    frm_total,
    text="TOTAL BALANCE",
    font = ("Georgia" , 16, "bold"),
    bg = "white",
    fg = "#8A7968",
)
lbl_total.pack(anchor ="w")


lbl_budget = tk.Label(
    frm_total,
    text=f" {total_budget:,.2f} DA",
    font = ("Georgia" , 32, "bold"),
    bg="white",
    fg = "#30251E",
    justify = "left")
lbl_budget.pack(anchor = "w" ,pady=10 )


# Convert Frame
frm_convert = tk.Frame(frm_input, bg="white")
frm_convert.pack(side = "right")

# Title
lbl_convert = tk.Label(
    frm_convert,
    text="CONVERT",
    font=("Georgia", 11, "bold"),
    bg="#EEEAE5",
    fg="#30251E",
    relief=tk.FLAT,
    padx = 15,
    pady = 8
)
lbl_convert.pack( pady = (0,12))


# Buttons
#euro
def convert_to_eur():
    global current_currency , total_budget
    amount = total_budget *0.0067
    lbl_budget.config(text = f" {amount:,.2f} EUR")
    current_currency = "EUR"
    refresh_activities()


btn_eur = tk.Button(frm_convert, text="EUR", font=("Georgia", 12, "bold"),
                    bg="#6B4632", fg="white" , command= convert_to_eur,
                    activebackground="#8A5A40", activeforeground="white",
                    relief="flat", bd=0, width=8, pady=4, cursor="hand2")
btn_eur.pack(side = "left" , padx = 5)


#dollar
def convert_to_usd():
    global current_currency , total_budget
    amount = total_budget *0.0072
    lbl_budget.config(text = f" {amount:,.2f} USD")
    current_currency = "USD"
    refresh_activities()

btn_usd = tk.Button(frm_convert, text="USD", font=("Georgia", 12, "bold"),
                    bg="#6B4632", fg="white" , command= convert_to_usd,
                    activebackground="#8A5A40", activeforeground="white",
                    relief="flat", bd=0, width=8, pady=4, cursor="hand2")
btn_usd.pack(side = "left" , padx = 5)


#dinar
def convert_to_da():
    global current_currency , total_budget
    amount = total_budget
    lbl_budget.config(text =f" {amount:,.2f} DA")
    current_currency = "DA"
    refresh_activities()

btn_da = tk.Button(frm_convert, text="DA", font=("Georgia", 12, "bold"),
                   bg="#6B4632", fg="white" , command= convert_to_da,
                   activebackground="#8A5A40", activeforeground="white",
                   relief="flat", bd=0, width=8, pady=4, cursor="hand2")
btn_da.pack(side = "left" , padx = 5)

#second frame
#bottom container 
frm_bottom = tk.Frame(root, bg="#D8C3A5")
frm_bottom.pack(fill="x", padx=30, pady=5)

frm_bottom.columnconfigure(0, weight=1, uniform="moitie")
frm_bottom.columnconfigure(1, weight=1, uniform="moitie")  


#incomes
#the frame
frm_income = tk.Frame(
    frm_bottom,
    bg = "white",
        padx = 40,
        pady = 20,
        highlightbackground = "#B89F7D",
        highlightthickness = 2
    )

frm_income.grid( row = 0 , column = 0 , sticky = "ew" , padx = (0,10))

#title
lbl_income = tk.Label(
    frm_income , text="INCOMES(DA)",
    font = ("Georgia" , 16, "bold"),
    bg = "white",
    fg = "#8A7968",)
lbl_income.pack(anchor = "w")


#entry
ent_incomes = tk.Entry(
    frm_income,
    width= 30,
    font = ("Georgia" , 11),
    bg = "white",
)
ent_incomes.pack(anchor = "w" ,pady=5)

lbl_error = tk.Label(
    frm_income,
    text="",
    font = ("Georgia" , 11),
    bg = "white",
    fg = "#B00020",
)
lbl_error.pack(anchor="w")


#function
def refresh_display():
    if current_currency == "EUR":
        convert_to_eur()
    elif current_currency == "USD":
        convert_to_usd()
    else:
        convert_to_da()


def add_income():
    global total_budget

    try:
        montant = float(ent_incomes.get().replace("," , "."))
    except ValueError:
        lbl_error.config(text="Enter a value")
        return                     

    if montant <= 0:
        lbl_error.config(text="The value needs to be positif")
        return

    total_budget += montant         
    lbl_error.config(text="")  
    ent_incomes.delete(0,tk.END)
    activities.insert(0, ("+", montant))
    refresh_display()

#button
btn_income = tk.Button(
    frm_income,
    text="ADD",
    font = ("Georgia" , 12, "bold"),
    bg = "#6B4632",
    fg = "white",
    activebackground = "#8A5A40",
    activeforeground = "white",
    relief = "flat",
    bd = 0,
    width = 8,
    pady = 4,
    cursor = "hand2",
    command = add_income,
)
btn_income.pack(anchor="w", pady=5)


#expenses 
#frame
frm_expenses = tk.Frame(
    frm_bottom,
    bg = "white",
    padx = 40,
    pady = 20,
    highlightbackground = "#B89F7D",
    highlightthickness = 2
    )
frm_expenses.grid(row=1, column=0, sticky="ew", padx=(0,10), pady=(10,0))


#title
lbl_expenses = tk.Label(
    frm_expenses,
    text="EXPENSES(DA)",
    font = ("Georgia" , 16, "bold"),
    bg = "white",
    fg = "#8A7968",)
lbl_expenses.pack(anchor="w")


#entry
ent_expenses = tk.Entry(
    frm_expenses,
    width= 30,
    font = ("Georgia" , 11),
    bg = "white",
)
ent_expenses.pack( anchor = "w" , pady=5)


lbl_errorr = tk.Label(
    frm_expenses,
    text="",
    font = ("Georgia" , 11),
    bg = "white",
    fg = "#B00020",
)
lbl_errorr.pack(anchor="w")


#function
def rem_expenses():
    global total_budget

    try:
        montant = float(ent_expenses.get().replace(",", "."))
    except ValueError:
        lbl_errorr.config(text="Enter a value")
        return                     

    if montant <= 0:
        lbl_errorr.config(text="The value needs to be positive")
        return

    total_budget -= montant         
    lbl_errorr.config(text="")  
    ent_expenses.delete(0, tk.END) 
    activities.insert(0, ("-", montant))         
    refresh_display()    


#button
btn_expenses = tk.Button(
    frm_expenses,
    text="REMOVE",
    font = ("Georgia" , 12, "bold"),
    bg = "#6B4632",
    fg = "white",
    activebackground = "#8A5A40",
    activeforeground = "white",
    relief = "flat",
    bd = 0,
    width = 8,
    pady = 4,
    cursor = "hand2",
    command = rem_expenses,
)
btn_expenses.pack(anchor="w", pady=5)  


#recent activities
#the frame
frm_activity = tk.Frame(
    frm_bottom,
    bg = "white",
    padx = 30,
    pady = 20,
    highlightbackground = "#B89F7D",
    highlightthickness = 2
    )
frm_activity.grid(row=0, column=1, rowspan=2, sticky="nsew", padx=(10,0))

#title
lbl_activity = tk.Label(
    frm_activity,
    text="RECENT ACTIVITIES",
    font = ("Georgia" , 16, "bold"),
    bg = "white",
    fg = "#8A7968",)
lbl_activity.pack(anchor="w", pady=(0,10))

#scrollable list
frm_list = tk.Frame(frm_activity, bg="white")
frm_list.pack(fill="both", expand=True)

canvas = tk.Canvas(frm_list, bg="white", highlightthickness=0, height=100)
scrollbar = tk.Scrollbar(frm_list, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

frm_rows = tk.Frame(canvas, bg="white")
canvas_window = canvas.create_window((0,0), window=frm_rows, anchor="nw")

frm_rows.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.bind("<Configure>", lambda e: canvas.itemconfig(canvas_window, width=e.width))
canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-e.delta/120), "units"))


#function
RATES = {"DA": 1, "EUR": 0.0067, "USD": 0.0072}

def refresh_activities():
    for w in frm_rows.winfo_children():     
        w.destroy()

    for sign, amount_da in activities:
        amount = amount_da * RATES[current_currency]     
        color = "#2E7D32" if sign == "+" else "#B00020"  
        tk.Label(
            frm_rows,
            text=f"{sign} {amount:,.2f} {current_currency}",
            font = ("Georgia" , 14, "bold"),
            bg = "white",
            fg = color,
        ).pack(anchor="w", pady=3)
    
root.mainloop()