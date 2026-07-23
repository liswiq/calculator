# Créé par alisa.savchenko, le 21/04/2026 en Python 3.7
import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msg
from PIL import Image as img
from PIL import ImageTk


resul="0"
def enlevezerogauche():
    global resul
    while resul[0]=="0":
        resul=resul[1:]


def  touche(x,appli):
    global resul,vartext
    if x==11:
        resul=resul+"+"
        enlevezerogauche()
    elif x==12:
        resul=resul+"-"
        enlevezerogauche()
    elif x==13:
        resul=resul+"x"
        enlevezerogauche()
    elif x==14:
        resul=resul+"/"
        enlevezerogauche()
    elif x==15: # =
        if resul[0]=="-":
            moins= True
            resul=resul[1:]
        else:
            moins=False

        for i in resul:
            if i=="+":
                nombre1=float(resul[0:resul.index("+")])
                nombre2=float(resul[resul.index("+")+1:])
                if moins:
                    resul=str(-nombre1+nombre2)
                else:
                    resul=str(nombre1+nombre2)
            elif i=="-":
                nombre1=float(resul[0:resul.index("-")])
                nombre2=float(resul[resul.index("-")+1:])
                if moins:
                    resul=str(-nombre1-nombre2)
                else:
                    resul=str(nombre1-nombre2)
            elif i=="x":
                nombre1=float(resul[0:resul.index("x")])
                nombre2=float(resul[resul.index("x")+1:])
                if moins:
                    resul=str(-nombre1*nombre2)
                else:
                    resul=str(nombre1*nombre2)
            elif i=="/":
                nombre1=float(resul[0:resul.index("/")])
                nombre2=float(resul[resul.index("/")+1:])
                if moins:
                    resul=str(-nombre1/nombre2)
                else:
                    resul=str(nombre1/nombre2)

    elif x==16: # effaceer
            resul="0"
    else:
        resul=resul+str(x)
    texte.set(resul)

appli=tk.Tk()#ouverture de la fenêtre
appli.title("calculatrice")
appli.geometry("700x800")#fenetre de 500 pixels de large par 1400 pixels de haut
appli.config(bg="#3B5959")
#zone affichage du resultat
texte=tk.StringVar()
texte.set("0")
resultat=tk.Label(appli,textvariable=texte)#70 caractères par ligne et 1 lignes
resultat.config(font=("Impact",40),bg="#547D7D",fg="#F0F5F5")
resultat.place(relx=0.1,rely=0)
#resultat.insert("insert +1 chars","\n"+"0"+"\n")

#affichage bouttons
un=tk.Button(appli,text="1",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=1:touche(x,appli))
un.place(relx=0.15,rely=0.2)
deux=tk.Button(appli,text="2",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=2:touche(x,appli))
deux.place(relx=0.30,rely=0.2)
trois=tk.Button(appli,text="3",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=3:touche(x,appli))
trois.place(relx=0.45,rely=0.2)
quatre=tk.Button(appli,text="4",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=4:touche(x,appli))
quatre.place(relx=0.15,rely=0.3)
cinq=tk.Button(appli,text="5",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=5:touche(x,appli))
cinq.place(relx=0.30,rely=0.3)
six=tk.Button(appli,text="6",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=6:touche(x,appli))
six.place(relx=0.45,rely=0.3)
sept=tk.Button(appli,text="7",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=7:touche(x,appli))
sept.place(relx=0.15,rely=0.4)
huit=tk.Button(appli,text="8",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=8:touche(x,appli))
huit.place(relx=0.30,rely=0.4)
neuf=tk.Button(appli,text="9",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=9:touche(x,appli))
neuf.place(relx=0.45,rely=0.4)
zero=tk.Button(appli,text="0",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=0:touche(x,appli))
zero.place(relx=0.30,rely=0.5)

plus=tk.Button(appli,text="+",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=11:touche(x,appli))
plus.place(relx=0.7,rely=0.2)
moins=tk.Button(appli,text="-",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=12:touche(x,appli))
moins.place(relx=0.85,rely=0.2)
multiplier=tk.Button(appli,text="*",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=13:touche(x,appli))
multiplier.place(relx=0.7,rely=0.3)
diviser=tk.Button(appli,text="/",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=14:touche(x,appli))
diviser.place(relx=0.85,rely=0.3)
egal=tk.Button(appli,text="=",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=15:touche(x,appli))
egal.place(relx=0.775,rely=0.5)
efface=tk.Button(appli,text="C",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=16:touche(x,appli))
efface.place(relx=0.85,rely=0.4)
point=tk.Button(appli,text=".",bg="#82ABAB",fg="#F0F5F5",font=("Impact",19),width=5,command=lambda x=".":touche(x,appli))
point.place(relx=0.7,rely=0.4)
appli.mainloop()

