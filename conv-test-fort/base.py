from PyQt5.uic import*
from PyQt5.QtWidgets import*
from pickle import dump,load






def ajouter():
    f1=open("nombre.txt","a")
    n=int(f.nb.txt)
    msg=QMessageBox()
    if (n<10)or(n>200):
        msg.critical(f,"Erreur","valeur doit etre entre 10 et 200")
    else:
        f1.write(str(n)+"\n")
    f1.close()
    
            
            
            
            
        











app=QApplication([])
fen=loadUi("InterfaceFort.ui")
fen.show()
fen.bt.clicked.connect(ajouter)
app.exec_()