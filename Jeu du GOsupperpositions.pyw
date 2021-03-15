# -*- coding: utf-8 -*-
"""
Created on Mon Jun 24 12:19:39 2019

@author: vanes
"""


from tkinter import *
global d, x, e, f, g, h, c, Lb, Lw, txt, Sb, Sw, textefin, end, Touslespions,\
    sommedestours, Asup
txt = 'Ne touche pas à ce bouton pour l\'instant'
x = 0
e = 0
f = 0
g = 0
h = 0
c = 0
global end
end = 0
Lb = []
Lw = []
Touslespions = []
sommedestours = -1
Asup = 0
n = -1
Sw = 0
Sb = 0
textefin = ' '
L1 = []
L2 = []
Lborder = []


def blanccommence():
    global c, feninit
    print('oui')
    c = 0
    feninit.destroy()


def noircommence():
    global c, feninit
    print('non')
    c = 1
    feninit.destroy()


feninit = Tk()
feninit.title('Initialisation')
feninit.geometry('250x100+500+300')

Boutonblanc = Button(feninit, text='Blanc', command=blanccommence)

Boutonblanc.pack(side = RIGHT, padx = 5, pady = 5)


Boutonnoir = Button(feninit, text='Noir', command=noircommence)
Boutonnoir.pack(side = LEFT, padx= 5, pady= 5)

Labelquestion = Label(feninit, text='Qui est ce qui commence ?', fg='blue', )
Labelquestion.pack(side = TOP)

feninit.mainloop()
#----------------------------------------------------
def handicap():
    global Lw
    Lw=Lw+[416]+[404]+[410]+[1004]+[1010]+[1016]+[1610]+[1604]+[1616]
    fenhandi.destroy()


fenhandi = Tk()

    


fenhandi.title('Handicap')
fenhandi.geometry('300x100+500+300')

Boutonoui = Button(fenhandi, text ='Oui', command = handicap)

Boutonoui.pack(side = RIGHT, padx = 5, pady = 5)


Boutonnon = Button(fenhandi, text ='Non', command = fenhandi.destroy)
Boutonnon.pack(side = LEFT, padx = 5, pady = 5)

Labelquestion = Label(fenhandi, text='Joueur blanc veux tu d\'un handicap ?', fg ='blue')
Labelquestion.pack(side = TOP)

fenhandi.mainloop()

#---------------------------------------------------------------------------------


fens=Tk()


textefin = StringVar()


def bords():
    global Lborder
    for border in range(20):
        Lborder = Lborder+[border]+[100*border]+[2000+border]+[100*border+20]


bords()


def gestion_clic(event):
    X = event.x
    Y = event.y
    global g, h, e, f, n, d
    e = -35
    f = -35
    g = 700
    h = 700
    while g >= 17.5:
        e = e+35
        g = X-e
    while h >= 17.5:
        f = f+35
        h = Y-f
    global c,d,Lw,Lb,end,coordo,Touslespions,sommedestours
    coordox=e/35
    coordoy=f/35
    coordo=round(100*coordox+coordoy,0)
    print('ENd=',end)
    if coordo in Lw:
        a='blip'
    elif coordo in Lb:
        a=a
    else:    
        if end==0:
            if c==0:
                d='ivory2'
                c=1
                Touslespions = Touslespions +[int(coordo)]
                Lw=Lw+[int(coordo)]
                n=n+1
                sommedestours=sommedestours + 1
            else:
                d='grey5'
                c=0
                Touslespions = Touslespions +[int(coordo)]
                Lb=Lb+[int(coordo)]
                sommedestours=sommedestours + 1
            can.create_oval(e+7,f+7 ,e-7 , f-7, outline = d, width = 7, fill=d)        
            Lb=list(set(Lb))
            Lw=list(set(Lw))
            vie_pion()
        else:
            global Sw,Sb,textefin
            if Sw!=0:
                textefin.set('Joueur blanc place les pions noirs')
                Sw=Sw-1
                texte()
                if Sw==0:
                    textefin.set('Joueur noir place les pions blancs')
                can.create_oval(e+7,f+7 ,e-7 , f-7, outline = 'grey5', width = 5, fill= 'grey5')
            else:
                if Sb!=0:
                    Sb=Sb-1
                    texte()
                    can.create_oval(e+7,f+7 ,e-7 , f-7, outline = 'ivory2', width = 5, fill='ivory2')
                else:
                    fens.destroy()
       
        


def vie_pion():
    print(" ")

    global Lw,Lb,i,Lsupp,L1,L2,j,Lborder
    i=0
    
    if d=='grey5':
        L1=Lb+list(Lborder)
        L2=Lw
        
        
    else:
        L1=Lw+list(Lborder)
        L2=Lb
    print(L2)
        
    Lcheck=[]
    Lsupp=[]
    Lista=[]
    étape1()
    
def étape1():
    global L2,i,L1
    i=0
    L1=list(set(L1))
    L2=list(set(L2))
    for i in L2:
        if i+1 in L1:
            étape2()
        elif i+1 in L2:
            étape2()
    if Lsupp!=[]:
        étapecheck()
    
        
def étape2():
    global L2,L1,i
    print('étape 1 réalisée',i)
    if i+100 in L1:
        étape3()
    elif i+100 in L2:
        étape3()
    
def étape3():
    global L1,L2,i
    print('étape 2 réalisée',i)
    if i-1 in L1:
        étape4()
    elif i-1 in L2:
        étape4()
    
          
def étape4():
    global L1,L2,Lsupp,i
    print('étape 3 réailsée',i)
    
    if i-100 in L1:
        Lsupp = Lsupp + [i]
        Lsupp = list(set(Lsupp))
        print('Lsupp=',Lsupp)
        
    elif i-100 in L2:
        Lsupp = Lsupp + [i]
        Lsupp=list(set(Lsupp))
        print('Lsupp =',Lsupp)
        
        
          
def étapecheck():
    global L1,L2,Lsupp,i
    print('étape 4 réalisée')
    Lsupp=list(set(Lsupp))
    L2=list(set(L2))
    L1=list(set(L1))
    while Lsupp!=[]:
        Ltest=list(Lsupp)
        THEBIGSOLUTION()
        if Ltest==Lsupp:
            break
    print('THEBIGSOLUTION')
    étapesupp()
        
def étapesupp():
    global Sb,Sw,SUPP,i
    SUPP=0
    print('étape check réalisée')
    if d=='grey5':
        for SUPP in Lsupp:
            Sb=Sb+1
            Lw.remove(SUPP)
            print(SUPP,'à été supprimé des blancs    ',Lw)
    else:
        for SUPP in Lsupp:
            Sw=Sw+1
            Lb.remove(SUPP)
            print(SUPP,'à été supprimé des noirs     ',Lb)
    i=0
    texte()
    Nouvelécran()
    
def Nouvelécran():
    
    global can
    can.delete(ALL)
    points(4,4)
    points(4,10)
    points(4,16)
    points(10,4)
    points(10,10)
    points(10,16)
    points(16,4)
    points(16,10)
    points(16,16)
    
    for i in range(20):
        can.create_line(35*i, 35, 35*i, 35*19, fill='black', width =1)
    for j in range(20):
        can.create_line(35, 35*j, 35*19, 35*j, fill='black', width= 1)
    i=0
    
    for i in Lb:
        d='grey5'
        coordox=round(i/100,0)
        coordoy=i-coordox*100
        e=coordox*35
        f=coordoy*35
        can.create_oval(e+7,f+7 ,e-7 , f-7, outline = d, width = 7, fill=d)
        
    i=0
    for i in Lw:
        d='ivory2'
        coordox=round(i/100,0)
        coordoy=i-coordox*100
        e=coordox*35
        f=coordoy*35
        can.create_oval(e+7,f+7 ,e-7 , f-7, outline = d, width = 7, fill=d)
  

def THEBIGSOLUTION():
    
    global Lista,i,Lsupp,L1
    
    i=0
    for i in Lsupp:
        Lista=[]

        if i+1 in L1:
            BIGS2()
        elif i+1 in Lsupp:
            a=i
            answer='true'
            while answer=='true':
                Lista=Lista+[a]
                a=a+1
                if a+1 in L1:
                    answer='easy'
                elif a+1 in Lsupp:
                    answer='true'
                else:
                    answer='false'
            if answer == 'easy':
                BIGS2()
            elif answer =='false':
                raté()                   
        else:
            raté()

def raté():
    global Lista,Lsupp,i
    Lista=Lista+[i]
    Lista=list(set(Lista))
    for BLIP in Lista:
        Lsupp.remove(BLIP)
        try :
            Lsupp.remove(BLIP)
        except:
            Lsupp=Lsupp
        
           
def BIGS2():
    global Lista,i,Lsupp,L1
    print('BIGS1',i,Lista)
    
    Lista=list(set(Lista))
    if i-1 in L1:
        BIGS3()
    elif i-1 in Lsupp:
        a=i
        answer='true'
        while answer=='true':
            Lista=Lista+[a]
            a=a-1
            if a-1 in L1:
                answer='easy'
            elif a-1 in Lsupp:
                answer='true'
            else:
                answer='false'
                
        if answer == 'easy':
            BIGS3()
        else:
            raté()
                
    else:
        raté()
            


def BIGS3():
    global Lista,i,Lsupp,a,L1
    print('BIGS2',i,Lista)
    Lista = list(set(Lista))
    if i+100 in L1:
        BIGS4()
    elif i+100 in Lsupp:
           a=i
           answer='true'
           while answer=='true':
               Lista=Lista+[a]
               a=a+100
               if a+100 in L1:
                   answer='easy'
               elif a+100 in Lsupp:
                   answer='true'
               else:
                   answer='false'
           if answer == 'easy':
               BIGS4()
           else:
               raté()
    else:
        raté()
               
def BIGS4():
    global Lista,i,Lsupp,a,L1
    print('BIGS3',i,Lista)
    
    Lista=list(set(Lista))
    if i-100 in L1:
        
        
        print('BIGS4')
    elif i-100 in Lsupp:
        a=i
        answer='true'
        while answer=='true':
            Lista=Lista+[a]
            a=a-100
            if a-100 in L1:
                answer='easy'
            elif a-100 in Lsupp:
                answer='true'
            else:
                answer='false'
        if answer == 'easy':
            
            print('BIGS4')
        else:
            raté()
            
    else:
        raté()
           
def texte():
    global Sw,Sb
    texte1.set('Score '+str(Sw))
    texte2.set('Score '+str(Sb))           
 
def retour():
    global Touslespions,sommedestours,Asup,Lb,Lw,c
    Asup= Touslespions[sommedestours]
    if Asup in Lb:
        Lb.remove(Asup)
          
    elif Asup in Lw:
        Lw.remove(Asup)
        c=1
    Touslespions.remove(Asup)
    sommedestours = sommedestours - 1
    Asup= Touslespions[sommedestours]
    if Asup in Lb:
        Lb.remove(Asup)
        c=0
    elif Asup in Lw:
        Lw.remove(Asup)
        c=1
    Touslespions.remove(Asup)
    sommedestours = sommedestours - 1
    Nouvelécran()
    
    
def points(a,b):
    can.create_oval(a*35-2,b*35-2 ,a*35+2 , b*35+2, outline = 'black', width = 3)
global can
can = Canvas(fens,bg='tan2',height=700,width=700)
can.pack(side=LEFT)
for i in range(20):
    can.create_line(35*i, 35, 35*i, 35*19, fill='black', width =1)
for j in range(20):
    can.create_line(35, 35*j, 35*19, 35*j, fill='black', width= 1)

points(4,4)
points(4,10)
points(4,16)
points(10,4)
points(10,10)
points(10,16)
points(16,4)
points(16,10)
points(16,16)

Nouvelécran()

fens.title('Jeu du Go')

texte1 = StringVar()
texte2 = StringVar()
textefin = StringVar()

fens.bind("<Button-1>", gestion_clic)

def ende():
    global end
    BoutonEnd.destroy()
    end=end+1
    print('end=',end)
    textefin.set('Joueur blanc place les pions noirs')

texte()

labelcom = Label(fens, textvariable = textefin, fg='red')
labelcom.pack(side=TOP, padx=20,pady=30)

BoutonEnd = Button(fens, text='Fini', command = ende)
BoutonEnd.pack(padx=20,pady=20)

Boutonretour = Button(fens, text='Annuler dernier mouvement', command = retour)
Boutonretour.pack(padx=20,pady=20)

ResultatN= Label(fens, textvariable = texte1, fg ='black', bg='white')
ResultatN.pack(side= RIGHT, padx = 5, pady = 5)
resultatB=Label(fens, textvariable = texte2, fg ='white', bg='black')
resultatB.pack(side = RIGHT, padx=5, pady=5)

fens.mainloop()

#-----------------------------------------------------------------------------

fenEND = Tk()

def restart():
    exec(open("./Jeu du GOsupperpositions.pyw").read())

    


fenEND.title('Fin du jeu ?')
fenEND.geometry('300x100+500+300')

Boutonoui = Button(fenEND, text ='Recommencer', command = restart)

Boutonoui.pack(side = RIGHT, padx = 5, pady = 5)


Boutonnon = Button(fenEND, text ='Quitter', command = fenEND.destroy)
Boutonnon.pack(side = LEFT, padx = 5, pady = 5)

Labelquestion = Label(fenEND, text='Que voulez-vous faire', fg ='blue')
Labelquestion.pack(side = TOP)

fenEND.mainloop()