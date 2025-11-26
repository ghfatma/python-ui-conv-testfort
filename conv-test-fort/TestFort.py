from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication



def fact(n):
    if n==0:
        return 1
    else:
        return(n*fact(n-1))
    
def Fort(ch):
    s=0
    for i in range(len(ch)):
        s=s+fact(int(ch[i]))
    if s==int(ch):
        return True
    else:
        return False
       
        
def Verif_Fort(ch):
    if not(ch.isdecimal()) or int(ch)<=1:
        msg="Verifier la saisie"
    elif Fort(ch):
        msg="Le nombre est fort"
    else:
        msg="Le nombre n'est pas fort"
    return msg

def play():
    n=fen.val.text()
    fen.res.setText(Verif_Fort(n))
    
    
    
app=QApplication([])
fen=loadUi("InterfaceFort.ui")
fen.show()
fen.bt.clicked.connect(play)
app.exec_()
    
    
    
    
    
    
    
    
    
    
    