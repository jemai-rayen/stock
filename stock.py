from PyQt5.uic import loadUi
from PyQt5.QtWidgets import*
from pickle import *
app=QApplication([])
w=loadUi("stock.ui")
def alpha(ch):
    i=0
    while i<len(ch) and (ch[i]==" " or "A"<=ch[i].upper()<="Z"):
        i=i+1
    return i==len(ch)
def ajout():
    c=w.code.text()
    t=w.com.currentText()
    lib=w.lib.text()
    q=w.qu.text()
    if len(c)==0:
        QMessageBox.critical(w,"error","saisir le code")
    elif len(c)<13 or not(c.isdigit()):
        QMessageBox.critical(w,"error","code doit etre 13 chiffre")
    elif len(lib)==0:
        QMessageBox.critical(w,"error","saisir libelle")
    elif not(alpha(lib)):
        QMessageBox.critical(w,"error","libelle doit etre forme des lettres alphabitique et espace")
    elif len(q)==0:
        QMessageBox.critical(w,"error","saisir le quantite")
    elif not(q.isdigit()) or int(q)<0:
        QMessageBox.critical(w,"error","quantite doit etre positive")
    elif t=="":
        QMessageBox.critical(w,"error","vous douver choisir un type")
    else:
        f=open("produit.dat","ab")
        e=dict()
        e["code"]=c
        e["libelle"]=lib
        e["quantité"]=q
        e["type"]=t
        if not(w.local.isChecked()) and not(w.importe.isChecked()):
            QMessageBox.critical(w,"error","vous douver cocher la nature")
        elif w.local.isChecked():
            e["nature"]="local"
        else:
            e["nature"]="importe"
        dump(e,f)
        QMessageBox.information(w,"validation","ajouter avec succes")
        f.close()
def affiche():
    f=open("produit.dat","rb")
    test=False
    i=0
    w.tb.setRowCount(0)
    while not test:
        try:
            e=load(f)
            w.tb.insertRow(i)
            w.tb.setItem(i,0,QTableWidgetItem(e["code"]))
            w.tb.setItem(i,1,QTableWidgetItem(e["libelle"]))
            w.tb.setItem(i,2,QTableWidgetItem(str(e["quantité"])))
            w.tb.setItem(i,3,QTableWidgetItem(e["type"]))
            w.tb.setItem(i,4,QTableWidgetItem(e["nature"]))
            i=i+1
        except:
            test=True
    f.close()
def ean13(c):
    q=c[:-1]
    cc=int(len(c)-1)
    s=0
    for i in range(len(q)):
        if i%2==0:
            s=s+int(q[i])
        else:
            s=s+int(q[i])*3
    r=s%10
    p=10-r
    return p==cc
def imitation():
    f1=open("produit.dat","rb")
    f2=open("imitation.txt","w")
    test=False
    while not test:
        try:
            e=load(f1)
            if e["nature"]=="importe" and not(ean13(e["code"])):
                f2.write(e["code"]+" "+e["libelle"])
        except:
            test=True
    f1.close()
    f2.close()
    f2=open("imitation.txt","r")
    ch=f2.readline()
    while ch!="":
        w.ls.clear()
        w.ls.addItem(ch)
        ch=f2.readline()
    f2.close()
w.affp.clicked.connect(imitation) 
w.ajp.clicked.connect(ajout)       
w.affs.clicked.connect(affiche)
w.show()
app.exec_()