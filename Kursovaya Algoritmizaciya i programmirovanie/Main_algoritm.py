from tkinter import*
import webbrowser

FONT20 = ("Arial", 20)
FONT20B = ("Arial", 20, 'bold')
FONT13 = ("Arial", 13)
FONT11 = ("Arial", 11)
FONT10 = ("Arial", 10)
FONT10I = ("Arial", 10, 'italic') 
FONT11I = ("Arial", 11, 'italic')  
FONT13B = ("Arial", 13, 'bold') 
FONT15B = ("Arial", 15, 'bold') 
FONT8 = ("Arial", 8)
LIGHT_BG = "#ffffff"
DARK_BG = "#1a2323"
LIGHT_FG = "#000000"
DARK_FG = "#f8f9f9"  
BUTTON_HOVER_COLOR = "#BBBBBB"
contakt_L = '#c5c5c5' 
contakt_D='#000b0b' 
contakt_L2 = '#898989' 
contakt_D2='#1a2323'
befreeclr_D = bppmr1 = '#00d6e5'
befreeclr_L = '#00a8b4'
bppmr2 = '#66CBD2'
contakt_D3 = '#a1aaaa'
buttonshat='#f8f9f9'
buttonshat_В = '#2f4040'
clrmer = '#e3eaee'
lpc = '#ff0000'

def b1():
    W_2 = Toplevel()
    W_2.config(width=340, height=710, bg='')
    W_2.title('Регистрация')
    reg1 = PhotoImage(file="LK_L.png")
    reg2 = PhotoImage(file="LK_D.png")
    L0b2 = Label(W_2, bg=befreeclr_L, 
                anchor='n', 
                justify='center')
    L0b2.place(x='', y='', width=370, height=2)
    L1b2 = Label(W_2, image=reg1, 
                bg=LIGHT_BG, 
                anchor='n', 
                justify='center')
    L1b2.place(x='', y=2, width=340, height=710)
    lp = Label(W_2, text='от 8 символов , буквы Aa-Zz, цифры 0-9', 
                bg=LIGHT_BG, 
                font=FONT8, 
                fg=contakt_D3)
    lp.place(anchor=NW, x=90, y=472, height=13)
    e1 = Entry(W_2, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0,
                width=32, 
                font=FONT13, 
                fg=contakt_L2)
    e1.insert(0, "Иван")
    e1.place(anchor=NW, x=23, y=156)
    e2 = Entry(W_2, bg=LIGHT_BG,
                justify='left', 
                borderwidth=0,
                width=32, 
                font=FONT13, 
                fg=contakt_L2)
    e2.insert(0, "Иванов")
    e2.place(anchor=NW, x=23, y=214)
    e3 = Entry(W_2, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=32, 
                font=FONT13, 
                fg=contakt_L2)
    e3.insert(0, "ivanov.ivan@befree.ru")
    e3.place(anchor=NW, x=23, y=270)
    e4 = Entry(W_2, 
                bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=32, 
                font=FONT13, 
                fg=contakt_L2)
    e4.insert(0, "+7 (XXX) XXX-XX-XX")  
    e4.place(anchor=NW, x=23, y=327)
    gender_var = IntVar()
    e51 = Radiobutton(W_2, text='Мужский',
                variable=gender_var, 
                bg=LIGHT_BG, 
                font=FONT13, 
                fg=contakt_D2, value=1)
    e52 = Radiobutton(W_2, text='Женский',
                variable=gender_var, 
                bg=LIGHT_BG, 
                font=FONT13, 
                fg=contakt_D2, 
                value=2)
    e51.place(anchor=NW, x=50, y=380)
    e52.place(anchor=NW, x=180, y=380)
    e6 = Entry(W_2, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=32, 
                font=FONT13, 
                fg=contakt_L2)
    e6.insert(0, "дд/мм/гггг")
    e6.place(anchor=NW, x=23, y=439)
    e7 = Entry(W_2, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=32, 
                font=FONT13, 
                fg=contakt_D2)
    e7.place(anchor=NW, x=23, y=496)
    e8 = Entry(W_2, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=32, 
                font=FONT13, 
                fg=contakt_D2)
    e8.place(anchor=NW, x=23, y=552)
    B1b2 = Button(W_2, text='зарегистрироваться', 
                borderwidth=0, 
                bg=LIGHT_FG, 
                fg=LIGHT_BG, 
                font=FONT13B, 
                activebackground=bppmr1, 
                command=W_2.destroy)
    B1b2.place(x=19, y=604, width=303, height=42)
    B1b2.bind('<Enter>', lambda event: B1b2.config(bg=befreeclr_L))
    B1b2.bind('<Leave>', lambda event: B1b2.config(bg=LIGHT_FG))
    
    def on_focus_in(event):
        if event.widget == e1:
            if e1.get() == 'Иван':
                e1.delete(0, END)
                e1.config(fg='black')
        if event.widget == e2:
            if e2.get() == 'Иванов': 
                e2.config(fg='black')
                e2.delete(0, END)
        if event.widget == e3: 
            if e3.get() == 'ivanov.ivan@befree.ru':
                e3.config(fg='black')
                e3.delete(0, END)
        if event.widget == e4:
            if e4.get() == '+7 (XXX) XXX-XX-XX':
                e4.config(fg='black')
                e4.delete(0, END)
        if event.widget == e6:
            if e6.get() == 'дд/мм/гггг':
                e6.delete(0, END)
                e6.config(fg='black')
  
    def on_focus_out(event):
        if event.widget == e1:
            if not e1.get():
                e1.insert(0, 'Иван')
                e1.config(fg='grey')
        if event.widget == e2:
            if not e2.get():
                e2.insert(0, 'Иванов')
                e2.config(fg='grey')
        if event.widget == e3:
            if not e3.get():
                e3.insert(0, 'ivanov.ivan@befree.ru')
                e3.config(fg='grey')
        if event.widget == e4:
            if not e4.get():
                e4.insert(0, '+7 (XXX) XXX-XX-XX')
                e4.config(fg='grey')
        if event.widget == e6:
            if not e6.get():
                e6.insert(0, 'дд/мм/гггг')
                e6.config(fg='grey') 
                
    e1.bind('<FocusIn>', on_focus_in)
    e1.bind('<FocusOut>', on_focus_out)
    e2.bind('<FocusIn>', on_focus_in)
    e2.bind('<FocusOut>', on_focus_out)
    e3.bind('<FocusIn>', on_focus_in)
    e3.bind('<FocusOut>', on_focus_out)
    e4.bind('<FocusIn>', on_focus_in)
    e4.bind('<FocusOut>', on_focus_out)
    e6.bind('<FocusIn>', on_focus_in)
    e6.bind('<FocusOut>', on_focus_out)
    if W_main['bg'] == DARK_BG:
        L1b2['bg'] = contakt_D2
        L1b2['image'] = reg2
        B1b2['bg'] = befreeclr_D
        B1b2['fg'] = LIGHT_FG
        B1b2.bind('<Enter>', lambda event: B1b2.config(bg=bppmr2))
        B1b2.bind('<Leave>', lambda event: B1b2.config(bg=befreeclr_D))
        for i in (e1, e2, e3, e4, e51, e52, e6, e7, e8):
            i['bg'] = buttonshat_В
            i['fg'] = 'grey'
        lp['bg'] = contakt_D2
        e51['activebackground'] = e52['activebackground'] = buttonshat_В
        
    W_2.resizable(False, False)
    W_2.grab_set()
    W_2.mainloop()

def b2(): 
    W_2 = Toplevel()
    W_2.config(width=370, height=422, bg = '') 
    W_2.title('Корзина')
    korzina1 = PhotoImage(file="C:/Users/Danil/Desktop/New/korzina.png")
    korzina2 = PhotoImage(file="C:/Users/Danil/Desktop/New/korzina2.png")
    L0b2 = Label(W_2, bg=befreeclr_L, 
                anchor='n', 
                justify='center')
    L0b2.place(x='', y='', width=370, height=2)  
    L1b2 = Label(W_2, image=korzina1, 
                bg=LIGHT_BG, 
                anchor='n', 
                justify='center') 
    L1b2.place(x='', y=2, width=370, height=490)
    B1b2 = Button(W_2, text ='перейти в каталог', 
                borderwidth=0, 
                bg=LIGHT_FG, 
                fg =LIGHT_BG, 
                font=FONT13B, 
                activebackground=bppmr1, 
                command = lambda:(W_2.destroy(), b7()))
    B1b2.place(x=35,y=352,width=300,heigh=50)
    B1b2.bind('<Enter>', lambda event: B1b2.config(bg=befreeclr_L))
    B1b2.bind('<Leave>', lambda event: B1b2.config(bg=LIGHT_FG))
    if W_main['bg'] == DARK_BG:
        L1b2['bg'] = contakt_D2
        L1b2['image'] = korzina2
        B1b2['bg'] = befreeclr_D
        B1b2['fg'] = LIGHT_FG
        B1b2.bind('<Enter>', lambda event: B1b2.config(bg=bppmr2))
        B1b2.bind('<Leave>', lambda event: B1b2.config(bg=befreeclr_D)) 
    W_2.resizable(False, False)
    W_2.grab_set()
    W_2.mainloop()   

def b3(): 
    W_2 = Toplevel()
    W_2.config(width=949, height=700, bg = '') 
    W_2.title('О компании')
    mi1 = PhotoImage(file="C:/Users/Danil/Desktop/New/mi1.png")
    mi2 = PhotoImage(file="C:/Users/Danil/Desktop/New/mi2.png")
    L0b3 = Label(W_2,text='о компании', 
                bg=LIGHT_BG, 
                anchor='n', 
                justify='center', 
                font=FONT13B)
    L0b3.place(x='', y='', width=949, height=25)
    L1b3 = Label(W_2, image=mi1, 
                bg=LIGHT_BG, 
                anchor='n', 
                justify='center')
    L1b3.place(x='', y=25, width=949, height=690)
    if W_main['bg'] == DARK_BG:
        L1b3['bg'] = contakt_D2
        L1b3['image'] = mi2
        L0b3['bg'] = contakt_D2
        L0b3['fg'] = LIGHT_BG
    W_2.resizable(False, False)
    W_2.grab_set()
    W_2.mainloop()   

def b5():
    W_2 = Toplevel()
    W_2.config(width=580, height=384, bg='')
    W_2.title('Подписаться на рассылку')
    rassilka1 = PhotoImage(file="C:/Users/Danil/Desktop/New/rassilka1.png")
    rassilka2 = PhotoImage(file="C:/Users/Danil/Desktop/New/rassilka2.png")
    L1b5 = Label(W_2, image=rassilka1, 
                bg=LIGHT_BG, 
                anchor='n', 
                justify='center')
    L1b5.place(x='', y='', width=580, height=384)
    L2b5 = Label(W_2, text = 'Подписаться на рассылку', 
                font = FONT13B, 
                bg=LIGHT_BG, 
                anchor='center', 
                justify='center')
    L2b5.place(x=210, y=3, width=370, height=50)
    e1 = Entry(W_2, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=32, 
                font=FONT13, 
                fg=contakt_L2)
    e1.insert(0, 'ivanov.ivan@befree.ru')
    e1.place(anchor=NW, x=250, y=134)
    e2 = Entry(W_2, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0,  
                width=15, 
                font=FONT13, 
                fg=contakt_L2)
    e2. insert(0,'дд/мм/гггг')
    e2.place(anchor=NW, x=250, y=198)
    gender_var = IntVar()
    e51 = Radiobutton(W_2, text='Муж',
                variable=gender_var, 
                bg=LIGHT_BG, 
                font=FONT11I, 
                fg=contakt_D2, 
                value=1)
    e52 = Radiobutton(W_2, text='Жен',
                variable=gender_var, 
                bg=LIGHT_BG, 
                font=FONT11I, 
                fg=contakt_D2, 
                value=2)
    e51.place(anchor=NW, x=410, y=194)
    e52.place(anchor=NW, x=475, y=194)
    B1b5 = Button(W_2, text='подписаться', 
                borderwidth=0, 
                bg=LIGHT_FG, 
                fg=LIGHT_BG, 
                font=FONT13B,
                activebackground=bppmr1, 
                command=W_2.destroy)
    B1b5.place(x=245, y=250, width=300, height=40)
    B1b5.bind('<Enter>', lambda event: B1b5.config(bg=befreeclr_L))
    B1b5.bind('<Leave>', lambda event: B1b5.config(bg=LIGHT_FG))
    cbb5 = Checkbutton(W_2, bg=LIGHT_BG, 
                font=FONT10, 
                fg=contakt_D2,
                activebackground=LIGHT_BG, 
                justify='center', 
                borderwidth=0)        
    cbb5.place(anchor=NW, x=250, y=320)
    
    def on_focus_in(event): 
        if event.widget == e1:
            if e1.get() == 'ivanov.ivan@befree.ru':
                e1.delete(0, END)
                e1.config(fg='black')
        if event.widget == e2:
            if e2.get() == 'дд/мм/гггг': 
                e2.config(fg='black')
                e2.delete(0, END)
    def on_focus_out(event):
        if event.widget == e1:
            if not e1.get():
                e1.insert(0, 'ivanov.ivan@befree.ru')
                e1.config(fg='grey')
        if event.widget == e2: 
            if not e2.get():
                e2.insert(0, 'дд/мм/гггг')
                e2.config(fg='grey')
                
    e1.bind('<FocusIn>', on_focus_in)
    e1.bind('<FocusOut>', on_focus_out)
    e2.bind('<FocusIn>', on_focus_in)
    e2.bind('<FocusOut>', on_focus_out)
    if W_main['bg'] == DARK_BG:
        L1b5['bg'] = contakt_D2
        L2b5['bg'] = contakt_D2
        cbb5['bg'] = contakt_D2
        L1b5['image'] = rassilka2
        L2b5['fg'] = befreeclr_D
        B1b5['bg'] = befreeclr_D
        B1b5['fg'] = LIGHT_FG
        B1b5.bind('<Enter>', lambda event: B1b5.config(bg=bppmr2))
        B1b5.bind('<Leave>', lambda event: B1b5.config(bg=befreeclr_D))
        for i in (e1, e2, e51, e52):
            i['bg'] = buttonshat_В
            i['fg'] = 'grey'
        e51['bg'] = buttonshat_В
        e52['bg'] = buttonshat_В
        e51['activebackground'] = buttonshat_В
        e52['activebackground'] = buttonshat_В
        cbb5['activebackground'] = L1b5['bg'] 
    W_2.resizable(False, False)
    W_2.grab_set()
    W_2.mainloop()

def b11(): 
    W_2 = Toplevel()
    W_2.config(width=950, height=760, bg = '') 
    W_2.title('Служба поддержки')
    faq1 = PhotoImage(file="C:/Users/Danil/Desktop/New/faq1.png")
    faq2 = PhotoImage(file="C:/Users/Danil/Desktop/New/faq2.png")
    L0b3 = Label(W_2,text='Служба поддержки', 
                bg=LIGHT_BG, 
                anchor='s', 
                justify='center', 
                font=FONT13B)
    L0b3.place(x='', y='', width=950, height=25)
    L1b3 = Label(W_2, image=faq1, 
                bg=LIGHT_BG, 
                anchor='n', 
                justify='center')
    L1b3.place(x='', y=25, width=950, height=741)
    if W_main['bg'] == DARK_BG:
        W_2['bg'] = contakt_D2
        L1b3['bg'] = contakt_D2
        L1b3['image'] = faq2
        L0b3['bg'] = contakt_D2
        L0b3['fg'] = LIGHT_BG
    W_2.resizable(False, False)
    W_2.grab_set()
    W_2.mainloop()   
    
def calculate_size():
    og = int(entry_og.get())
    ot = int(entry_ot.get()) 
    ob = int(entry_ob.get())
    gender_val = gender.get()
    if gender_val == 'мужской':
        male_sizes = {
            'XS - RU44': {'ог': (90, 94), 'от': (75, 68), 'об': (90, 94)},
            'S - RU46': {'ог': (94, 98), 'от': (78, 82), 'об': (94, 98)},
            'M - RU48': {'ог': (98, 102), 'от': (82, 86), 'об': (98, 102)},
            'L - RU50': {'ог': (102, 106), 'от': (86, 90), 'об': (102, 106)},
            'XL - RU52': {'ог': (106, 110), 'от': (90, 94), 'об': (106, 110)}
        }
        for male_sizes, measurements in male_sizes.items():
            if (measurements['ог'][0] <= og < measurements['ог'][1]
                and measurements['от'][0] <= ot < measurements['от'][1]
                and measurements['об'][0] <= ob <= measurements['об'][1]):
                result_label.config(text=f'Ваш размер: {male_sizes}', font = FONT20, fg = befreeclr_D)
                return
    elif gender_val == 'женский':
        female_sizes = {
            'XS - RU42': {'ог': (82, 86), 'от': (62, 66), 'об': (90, 94)},
            'S - RU44': {'ог': (86, 92), 'от': (66, 72), 'об': (94, 100)},
            'M - RU46': {'ог': (92, 98), 'от': (72, 78), 'об': (100, 106)},
            'L - RU48': {'ог': (98, 104), 'от': (78, 84), 'об': (106, 112)},
            'XL - RU50': {'ог': (104, 108), 'от': (84, 88), 'об': (112, 116)}
        }
        for female_sizes, measurements in female_sizes.items():
            if (measurements['ог'][0] <= og < measurements['ог'][1]
                and measurements['от'][0] <= ot < measurements['от'][1]
                and measurements['об'][0] <= ob <= measurements['об'][1]):
                result_label.config(text=f'Ваш размер: {female_sizes}', font = FONT20, fg = befreeclr_D)
                return
    result_label.config(text='Не удалось определить размер', font = FONT15B, fg = lpc)

def change_gender():
    current_value = gender.get()
    new_value = 'женский' if current_value == 'мужской' else 'мужской'
    gender.set(new_value)
    
def b12():
    global result_label, gender, entry_og, entry_ot, entry_ob
    W_12 = Toplevel()
    W_12.title('Снять мерки')
    W_12.config(width=820, height=485, bg = '')
    gender = StringVar(value='мужской')
    wm1 = PhotoImage(file="C:/Users/Danil/Desktop/New/wm_1.png")
    wm3 = PhotoImage(file="C:/Users/Danil/Desktop/New/wm_3.png")
    Wm = Label(W_12, image=wm1, 
                bg=LIGHT_BG, 
                anchor='n', 
                justify='center')
    Wm.place(x='', y='', width=820, height=485)
    button_change_gender = Button(W_12, textvariable=gender, 
                bg=befreeclr_D,
                activebackground=befreeclr_D,
                activeforeground=buttonshat_В,
                fg=LIGHT_BG, 
                borderwidth=0, 
                font = FONT13B, 
                command=change_gender)
    button_change_gender.place(x=430, y=116, width=180, height=32)
    button_change_gender.bind('<Enter>', lambda event: button_change_gender.config(fg=buttonshat_В)) 
    button_change_gender.bind('<Leave>', lambda event: button_change_gender.config(fg=LIGHT_BG))
    cgl = Label(W_12, text = '< ВАШ ПОЛ', 
                font = FONT13, 
                bg=clrmer, 
                fg=contakt_L2, 
                anchor='center', 
                justify='center')
    cgl.place(x=618, y=117, width=170, height=32)
    entry_ob = Entry(W_12, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=17, 
                font=FONT13, 
                fg=contakt_D2)
    entry_ob.place(x=617, y=219)
    entry_og = Entry(W_12, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=17, 
                font=FONT13, 
                fg=contakt_D2)
    entry_og.place(x=617, y=269)
    entry_ot = Entry(W_12, bg=LIGHT_BG, 
                justify='left', 
                borderwidth=0, 
                width=17, 
                font=FONT13, 
                fg=contakt_D2)
    entry_ot.place(x=617, y=319)
    button_calculate = Button(W_12, text="рассчитать размер", 
                font= FONT20B,
                activebackground=befreeclr_D, 
                activeforeground=LIGHT_BG,
                borderwidth=0, 
                command=calculate_size)
    button_calculate.place(x=428, y=405, width=358, height=50)
    button_calculate.bind('<Enter>', lambda event: button_calculate.config(bg=befreeclr_D, fg = LIGHT_BG))
    button_calculate.bind('<Leave>', lambda event: button_calculate.config(bg=clrmer, fg = buttonshat_В))
    result_label = Label(W_12, text="", 
                font=FONT20, 
                bg = LIGHT_BG)
    result_label.place(x=428, y=360, width=358)
    if W_main['bg'] == DARK_BG:
        W_12['bg'] = contakt_D2
        Wm['bg'] = contakt_D2
        Wm['image'] = wm3
        cgl['bg'] = buttonshat_В
        entry_og['bg'] = buttonshat_В
        entry_ot['bg'] = buttonshat_В
        entry_ob['bg'] = buttonshat_В
        entry_og['fg'] = LIGHT_BG
        entry_ot['fg'] = LIGHT_BG
        entry_ob['fg'] = LIGHT_BG
        result_label['bg'] = contakt_D2
        result_label['fg'] = LIGHT_BG
        button_calculate['bg'] = befreeclr_D
        button_calculate['fg'] = LIGHT_FG
        button_calculate.bind('<Enter>', lambda event: button_calculate.config(bg=bppmr2))
        button_calculate.bind('<Leave>', lambda event: button_calculate.config(bg=befreeclr_D))
    W_12.resizable(False, False)
    W_12.grab_set()
    W_12.mainloop()
    
def tg():
    webbrowser.open_new(r'https://t.me/befree_community')   
    
def vk():
    webbrowser.open_new(r'https://vk.com/befree_fashion')   
    
def tt():
    webbrowser.open_new(r'https://www.tiktok.com/@befree.fashion')   
    
def yt():
    webbrowser.open_new(r'https://www.youtube.com/user/befreenewsite')  
     
def akt():
    webbrowser.open_new(r'https://befree.ru/akit')   
    
def b7():
    webbrowser.open_new(r'https://befree.ru/zhenskaya/zen-odezda')   
    
def light():
    W_main['bg'] = DARK_BG
    B1['image'] = Profile_L
    B2['image'] = Bag_L
    Lcart['image'] = carts  
    L2['image'] = pict
    Btg['image'] = tg1
    Bvk['image'] = vk1
    Btt['image'] = tt1
    Byt['image'] = yt1
    Bth['image'] = lun 
    Bth.bind('<Enter>', lambda event: Bth.config(image = lun_g))
    Bth.bind('<Leave>', lambda event: Bth.config(image = lun))
    B1.bind('<Leave>', lambda event: B1.config(image = Profile_L))
    B2.bind('<Leave>', lambda event: B2.config(image = Bag_L))
    Btg.bind('<Leave>', lambda event: Btg.config(image = tg1))
    Bvk.bind('<Leave>', lambda event: Bvk.config(image = vk1))
    Btt.bind('<Leave>', lambda event: Btt.config(image = tt1))
    Byt.bind('<Leave>', lambda event: Byt.config(image = yt1))
    B7.bind('<Enter>', lambda event: B7.config(bg=bppmr1))
    B7.bind('<Leave>', lambda event: B7.config(bg=buttonshat_В)) 
    B9.bind('<Enter>', lambda event: B9.config(bg=bppmr1))
    B9.bind('<Leave>', lambda event: B9.config(bg=buttonshat_В)) 
    B10.bind('<Enter>', lambda event: B10.config(bg=bppmr1))
    B10.bind('<Leave>', lambda event: B10.config(bg=buttonshat_В)) 
    B11.bind('<Enter>', lambda event: B11.config(bg=bppmr1))
    B11.bind('<Leave>', lambda event: B11.config(bg=buttonshat_В)) 
    L1['bg'] = DARK_BG 
    L1['fg'] = befreeclr_D 
    L2['bg'] = contakt_D2
    L3['bg'] = contakt_D
    Bakit['bg'] = contakt_D
    Btg['bg'] = contakt_D2
    Bvk['bg'] = contakt_D2
    Btt['bg'] = contakt_D2
    Byt['bg'] = contakt_D2
    Bth['bg'] = contakt_D2
    B7['bg'] = buttonshat_В
    B9['bg'] = buttonshat_В
    B10['bg'] = buttonshat_В
    B11['bg'] = buttonshat_В
    B7['fg'] = LIGHT_BG
    B9['fg'] = LIGHT_BG
    B10['fg'] = LIGHT_BG
    B11['fg'] = LIGHT_BG
    Btg['activebackground'] = contakt_D2
    Bvk['activebackground'] = contakt_D2
    Btt['activebackground'] = contakt_D2
    Byt['activebackground'] = contakt_D2
    Bth['activebackground']= contakt_D2
    L4['bg'] = contakt_D2
    Lcart['bg'] = contakt_D2
    L5['bg'] = contakt_D2
    L5['fg'] = contakt_D3
    L6['bg'] = contakt_D 
    L6['fg'] = contakt_L2
    B1['bg'] = DARK_BG
    B2['bg'] = DARK_BG
    B1['activebackground'] = DARK_BG
    B2['activebackground'] = DARK_BG
    Bakit['activebackground'] = contakt_D
    Bth['command'] = dark
    
def dark():
    W_main['bg'] = LIGHT_BG
    B1['image'] = Profile_B
    B2['image'] = Bag_B 
    Lcart['image'] = carts_D
    L2['image'] = pict_D
    Btg['image'] = tg3
    Bvk['image'] = vk3
    Btt['image'] = tt3
    Byt['image'] = yt3
    Bth['image'] = sun
    Bth.bind('<Enter>', lambda event: Bth.config(image = sun_g))
    Bth.bind('<Leave>', lambda event: Bth.config(image = sun))
    B1.bind('<Leave>', lambda event: B1.config(image = Profile_B))
    B2.bind('<Leave>', lambda event: B2.config(image = Bag_B))
    Btg.bind('<Leave>', lambda event: Btg.config(image = tg3))
    Bvk.bind('<Leave>', lambda event: Bvk.config(image = vk3))
    Btt.bind('<Leave>', lambda event: Btt.config(image = tt3))
    Byt.bind('<Leave>', lambda event: Byt.config(image = yt3))
    B7.bind('<Enter>', lambda event: B7.config(bg=bppmr2))
    B7.bind('<Leave>', lambda event: B7.config(bg=buttonshat))
    B9.bind('<Enter>', lambda event: B9.config(bg=bppmr2))
    B9.bind('<Leave>', lambda event: B9.config(bg=buttonshat))
    B10.bind('<Enter>', lambda event: B10.config(bg=bppmr2))
    B10.bind('<Leave>', lambda event: B10.config(bg=buttonshat))
    B11.bind('<Enter>', lambda event: B11.config(bg=bppmr2))
    B11.bind('<Leave>', lambda event: B11.config(bg=buttonshat))
    L1['bg'] = LIGHT_BG 
    L1['fg'] = befreeclr_L
    L2['bg'] = LIGHT_BG
    L3['bg'] = contakt_L
    Bakit['bg'] = contakt_L
    Btg['bg'] = LIGHT_BG
    Bvk['bg'] = LIGHT_BG
    Btt['bg'] = LIGHT_BG
    Byt['bg'] = LIGHT_BG
    Bth['bg'] = LIGHT_BG
    B7['bg'] = buttonshat
    B9['bg'] = buttonshat
    B10['bg'] = buttonshat
    B11['bg'] = buttonshat
    B7['fg'] = contakt_D2
    B9['fg'] = contakt_D2
    B10['fg'] = contakt_D2
    B11['fg'] = contakt_D2
    Btg['activebackground'] = LIGHT_BG
    Bvk['activebackground'] = LIGHT_BG
    Btt['activebackground'] = LIGHT_BG
    Byt['activebackground'] = LIGHT_BG
    Bth['activebackground'] = LIGHT_BG
    L4['bg'] = contakt_L2
    Lcart['bg'] = contakt_L2
    L5['bg'] = contakt_L2
    L5['fg'] = contakt_D2
    L6['bg'] = contakt_L
    L6['fg'] = contakt_D2
    B1['bg'] = LIGHT_BG
    B2['bg'] = LIGHT_BG
    B1['activebackground'] = LIGHT_BG
    B2['activebackground']  = LIGHT_BG
    Bakit['activebackground'] = contakt_L
    Bth['command'] = light

W_main = Tk()
W_main.config(width=1099, height=700-50, bg=LIGHT_BG) 
W_main.title("Befree")
W_main.resizable(False, False)
pict = PhotoImage(file='C:/Users/Danil/Desktop/New/picture1.png')
pict_D = PhotoImage(file='C:/Users/Danil/Desktop/New/picture.png')
carts = PhotoImage(file = 'C:/Users/Danil/Desktop/New/carts.png') 
carts_D = PhotoImage(file = 'C:/Users/Danil/Desktop/New/carts_D.png') 
LHat = Label(W_main, 
                bg='black',
                anchor='n', 
                justify='center')
LHat.place(x=0, y=0, width=1100, height=1)
L1 = Label(W_main, text = 'Befree', 
                bg=LIGHT_BG, 
               fg=befreeclr_L, 
                font=FONT20, 
                anchor='n', 
                justify='center') 
L1.place(x=0, y=5, width=1100, height=35)
L2_2 = Label(W_main, bg=befreeclr_L, 
                anchor='n', 
                justify='center')
L2_2.place(x=-1, y=45, width=1100, height=2)
L2 = Label(W_main, image=pict_D, 
                bg=LIGHT_BG, 
                anchor='n', 
                justify='center')
L2.place(x=-1, y=45+25, width=1100, height=495)
L3 = Label(W_main, text = '', 
                bg=contakt_L, 
                font=FONT20, 
                anchor='n', 
                justify='center') 
L3.place(x=0, y=530, width=1100, height=255)
L4 = Label(W_main, bg=contakt_L2,
                anchor='center', 
                justify='center')
L4.place(x=-1, y=640-50, width=1101, height=30)
L5 = Label(W_main,text='8 (800) 250-01-02   |   info@befree.ru   |   Екатеринбург', 
                bg=contakt_L2, 
                fg=contakt_D2, 
                anchor='center', 
                justify='center', 
                font = FONT11I)
L5.place(x=10, y=642-50, width=380, height=28)
L6 = Label(W_main, text='© 2024 befree все права защищены', 
                bg=contakt_L, 
                fg=contakt_D2, 
                anchor='center', 
                justify='center', 
                font = FONT10)
L6.place(x=30, y=673-50, width=220, height=25)
Lcart = Label(W_main, image=carts_D, 
                bg=contakt_L2, 
                anchor='center', 
                justify='center')
Lcart.place(x=870, y=640-50, width=220, height=30)
Profile_B = PhotoImage(file = 'C:/Users/Danil/Desktop/New/Profile_B.png')
Profile_G = PhotoImage(file = 'C:/Users/Danil/Desktop/New/Profile_G.png')
Profile_L = PhotoImage(file = 'C:/Users/Danil/Desktop/New/Profile_L.png')
B1 = Button(W_main, image=Profile_B, 
                borderwidth=0, 
                bg=LIGHT_BG, 
                activebackground=LIGHT_BG, 
                command=b1)
B1.place(x=960,y=5,width=40,heigh=40)
B1.bind('<Enter>', lambda event: B1.config(image = Profile_G))
B1.bind('<Leave>', lambda event: B1.config(image = Profile_B))
Bag_B = PhotoImage(file = 'C:/Users/Danil/Desktop/New/Bag_B.png')
Bag_G = PhotoImage(file = 'C:/Users/Danil/Desktop/New/Bag_G.png') 
Bag_L = PhotoImage(file = 'C:/Users/Danil/Desktop/New/Bag_L.png')
B2 = Button(W_main, 
                image=Bag_B, 
                borderwidth=0, 
                bg=LIGHT_BG, 
                activebackground=LIGHT_BG, 
                command=b2)
B2.place(x=1003,y=5,width=40,heigh=40)
B2.bind('<Enter>', lambda event: B2.config(image = Bag_G))
B2.bind('<Leave>', lambda event: B2.config(image = Bag_B))
B7 = Button(W_main, text ='О нас', 
                borderwidth=0, 
                bg=buttonshat, 
                fg = LIGHT_FG, 
                font=FONT10, 
                activebackground=bppmr1, 
                command=b3)
B7.place(x=0,y=47,width=274,heigh=25)
B7.bind('<Enter>', lambda event: B7.config(bg=bppmr2))
B7.bind('<Leave>', lambda event: B7.config(bg=buttonshat)) 
B9 = Button(W_main, text ='Снять мерки NEW!', 
                borderwidth=0, bg=buttonshat, 
                fg = LIGHT_FG, 
                font=FONT10, 
                activebackground=bppmr1, 
                command=b12)
B9.place(x=275,y=47,width=275,heigh=25)
B9.bind('<Enter>', lambda event: B9.config(bg=bppmr2))
B9.bind('<Leave>', lambda event: B9.config(bg=buttonshat)) 
B10 = Button(W_main, text ='Рассылка', 
                borderwidth=0, 
                bg=buttonshat, 
                fg = LIGHT_FG, 
                font=FONT10, 
                activebackground=bppmr1, 
                command=b5)
B10.place(x=551,y=47,width=275,heigh=25)
B10.bind('<Enter>', lambda event: B10.config(bg=bppmr2))
B10.bind('<Leave>', lambda event: B10.config(bg=buttonshat)) 
B11 = Button(W_main, text ='Служба поддержки', 
                borderwidth=0, 
                bg=buttonshat, 
                fg = LIGHT_FG, 
                font=FONT10, 
                activebackground=bppmr1, 
                command=b11)
B11.place(x=827,y=47,width=274,heigh=25)
B11.bind('<Enter>', lambda event: B11.config(bg=bppmr2))
B11.bind('<Leave>', lambda event: B11.config(bg=buttonshat)) 
tg1 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/tg.png')
tg2 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/tg_2.png')
tg3 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/tg_3.png')

vk1 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/vk.png')
vk2 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/vk_2.png')
vk3 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/vk_3.png')

tt1 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/tt.png')
tt2 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/tt_2.png')
tt3 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/tt_3.png')
 
yt1 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/yt.png')
yt2 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/yt_2.png')
yt3 = PhotoImage(file = 'C:/Users/Danil/Desktop/New/yt_3.png')
akit = PhotoImage(file = 'C:/Users/Danil/Desktop/New/akit.png')
Btg = Button(W_main, image=tg3, 
                borderwidth=0, 
                bg=LIGHT_BG,
                activebackground=LIGHT_BG, 
                command=tg)
Btg.place(x=10,y=7,width=32,heigh=32)
Btg.bind('<Enter>', lambda event: Btg.config(image = tg2))
Btg.bind('<Leave>', lambda event: Btg.config(image = tg3))
Bvk = Button(W_main, image=vk3, 
                borderwidth=0, 
                bg=LIGHT_BG,
                activebackground=LIGHT_BG, 
                command=vk)
Bvk.place(x=50,y=7,width=32,heigh=32)
Bvk.bind('<Enter>', lambda event: Bvk.config(image = vk2))
Bvk.bind('<Leave>', lambda event: Bvk.config(image = vk3))
Btt = Button(W_main, image=tt3, 
                borderwidth=0, 
                bg=LIGHT_BG,
                activebackground=LIGHT_BG, 
                command=tt)
Btt.place(x=90,y=7,width=32,heigh=32)
Btt.bind('<Enter>', lambda event: Btt.config(image = tt2))
Btt.bind('<Leave>', lambda event: Btt.config(image = tt3))
Byt = Button(W_main, image=yt3, 
                borderwidth=0, 
                bg=LIGHT_BG,
                activebackground=LIGHT_BG, 
                command=yt)
Byt.place(x=130,y=7,width=32,heigh=32)
Byt.bind('<Enter>', lambda event: Byt.config(image = yt2))
Byt.bind('<Leave>', lambda event: Byt.config(image = yt3)) 
Bakit = Button(W_main, image=akit, 
                borderwidth=0, 
                 bg=contakt_L,
                 activebackground=contakt_L, 
                 command=akt)
Bakit.place(x=7,y=675-50,width=20,heigh=20)
sun = PhotoImage(file = 'C:/Users/Danil/Desktop/New/DN.png')
sun_g = PhotoImage(file = 'DN_S.png')
lun = PhotoImage(file = 'ND.png')
lun_g = PhotoImage(file = 'ND_L.png')
Bth = Button(W_main, image=sun, 
                 borderwidth=0, 
                 bg=LIGHT_BG, 
                 activebackground=LIGHT_BG, 
                command=light)
Bth.place(x=1050,y=4,width=40,heigh=40) 
Bth.bind('<Enter>', lambda event: Bth.config(image = sun_g))
Bth.bind('<Leave>', lambda event: Bth.config(image = sun))

W_main.mainloop()