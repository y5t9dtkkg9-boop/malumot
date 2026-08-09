from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout, QMessageBox, QCheckBox

class mywindow(QWidget):
    def __init__(self):
        super().__init__()
        

        self.v_main_lay=QVBoxLayout()
        self.h_btn_lay=QHBoxLayout()

        self.lbl=QLabel("birinchi taom")

        self.c1=QCheckBox("borsh -> 50000")
        self.c2=QCheckBox("shurva -> 40000")
        self.c3=QCheckBox("lagmon -> 35000")
        self.c4=QCheckBox("mastava -> 30000")
        self.c5=QCheckBox("okroshka -> 40000")
        self.lst1=[self.c1,self.c2,self.c3,self.c4,self.c5]

        self.lbl1=QLabel("ikkinchi taom")

        self.c6=QCheckBox("osh -> 50000")
        self.c7=QCheckBox("manti -> 20000")
        self.c8=QCheckBox("jiz -> 100000")
        self.c9=QCheckBox("shashlik -> 15000")
        self.c10=QCheckBox("somsa -> 8000")
        self.lst2=[self.c6,self.c7,self.c8,self.c9,self.c10]


        self.lbl2=QLabel("ichimliklar")

        self.c11=QCheckBox("coca cola -> 15000")
        self.c12=QCheckBox("pepsi -> 15000")
        self.c13=QCheckBox("mohito-> 30000")
        self.c14=QCheckBox("ayron -> 20000")
        self.c15=QCheckBox("suv -> 5000")
        self.lst3=[self.c11,self.c12,self.c13,self.c14,self.c15]


        self.btn_ok = QPushButton("OK")
        self.btn_ok.clicked.connect(self.Ok)

        self.btn_back = QPushButton("Back")
        self.btn_back.clicked.connect(self.back)
        self.btn_back.hide()

        self.btn_buy = QPushButton("Buy")
        self.btn_buy.clicked.connect(self.Buy)
        self.btn_buy.hide()

        self.btn_exit = QPushButton("Exit")
        self.btn_exit.clicked.connect(exit)

        self.h_btn_lay.addWidget(self.btn_ok)
        self.h_btn_lay.addWidget(self.btn_back)
        self.h_btn_lay.addWidget(self.btn_buy)
        self.h_btn_lay.addWidget(self.btn_exit)

        self.v_main_lay.addWidget(self.lbl)
        for i in self.lst1:
            self.v_main_lay.addWidget(i)

        self.v_main_lay.addWidget(self.lbl1)
        for i in self.lst2:
            self.v_main_lay.addWidget(i)

        self.v_main_lay.addWidget(self.lbl2)

        for i in self.lst3:
            self.v_main_lay.addWidget(i)
        self.v_main_lay.addLayout(self.h_btn_lay)

        self.setLayout(self.v_main_lay)

    def Ok(self):
        self.btn_ok.hide()
        self.btn_buy.show()
        self.btn_back.show()
        sum1=0
        sum2=0
        sum3=0
        sum4=0
        
        for i in self.lst1:
            if i.isChecked():
                sum1 +=int(i.text().split(">")[1])
            else:
                i.hide()

        for i in self.lst2:
            if i.isChecked():
                sum2 +=int(i.text().split(">")[1])
            else:
                i.hide()

        for i in self.lst3:
            if i.isChecked():
                sum3 +=int(i.text().split(">")[1])
            else:
                i.hide()
        sum4=sum1+sum2+sum3
        self.lbl.setText(f"""jami:{sum4}
        birnchi taom: {sum1}
        ikkinchi taom: {sum2}
        ichimlik: {sum3}""")

    def back(self):
        self.lbl.setText("birinchi taom")
        for i in self.lst1:
            i.show()  
        self.lbl1.setText("ikkinchi taom")
        for i in self.lst2:
            i.show()
        self.lbl2.setText("ichimlik")
        for i in self.lst3:
            i.show()

        self.btn_back.hide()
        self.btn_buy.hide()
        self.btn_ok.show()


    def Buy(self):
        self.msg = QMessageBox()
        self.msg.setIcon(QMessageBox.Information)
        self.msg.setText("Haridingiz uchun rahmat")
        self.msg.buttonClicked.connect(self.qaytar)
        self.msg.exec_()
    def qaytar(self):
        self.lbl.setText("birinchi taom")
        for i in self.lst1:
            i.setchecked(False)
            i.show()  
        self.lbl1.setText("ikkinchi taom")
        for i in self.lst2:
            i.setchecked(False)
            i.show()
        self.lbl2.setText("ichimlik")
        for i in self.lst3:
            i.setchecked(False)
            i.show()

app = QApplication([])
win = mywindow()
win.show()
app.exec_()
        
        
        