import json
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QRadioButton, QComboBox

class mywindow(QWidget):
    def __init__(self):
        super().__init__()

        self.v_main_lay = QVBoxLayout()
        self.h_edit_lay1 = QHBoxLayout()
        self.h_edit_lay2 = QHBoxLayout()
        self.h_edit_lay3 = QHBoxLayout()
        self.h_btn_lay = QHBoxLayout()

        self.edit_name = QLineEdit()
        self.edit_name.setPlaceholderText("name...")
        self.edit_second = QLineEdit()
        self.edit_second.setPlaceholderText("familiya...")
        self.edit_age = QLineEdit()
        self.edit_age.setPlaceholderText("yosh...")

        self.lbl1 = QLabel("jinsi ")
        self.c1 = QRadioButton("M")
        self.c2 = QRadioButton("F")
        self.h_edit_lay1.addWidget(self.lbl1)
        self.h_edit_lay1.addWidget(self.c1)
        self.h_edit_lay1.addWidget(self.c2)

        self.lbl2 = QLabel("viloyat ")
        self.cmb_viloyat = QComboBox()
        self.cmb_viloyat.addItems(["Toshkent", "Qashqadaryo", "Samarqand"])
        self.cmb_viloyat.currentIndexChanged.connect(self.update_shahar)
        self.h_edit_lay2.addWidget(self.lbl2)
        self.h_edit_lay2.addWidget(self.cmb_viloyat)

        self.lbl3 = QLabel("shahar ")
        self.cmb_shahar = QComboBox()
        self.h_edit_lay3.addWidget(self.lbl3)
        self.h_edit_lay3.addWidget(self.cmb_shahar)

        self.btn_submit = QPushButton("submit")
        self.btn_submit.clicked.connect(self.submit)
        self.btn_exit = QPushButton("exit")
        self.btn_exit.clicked.connect(exit)
        self.h_btn_lay.addWidget(self.btn_submit)
        self.h_btn_lay.addWidget(self.btn_exit)

        self.v_main_lay.addWidget(self.edit_name)
        self.v_main_lay.addWidget(self.edit_second)
        self.v_main_lay.addWidget(self.edit_age)
        self.v_main_lay.addLayout(self.h_edit_lay1)
        self.v_main_lay.addLayout(self.h_edit_lay2)
        self.v_main_lay.addLayout(self.h_edit_lay3)
        self.v_main_lay.addLayout(self.h_btn_lay)

        self.setLayout(self.v_main_lay)
        self.update_shahar()

    def update_shahar(self):
        viloyat = self.cmb_viloyat.currentText()
        self.cmb_shahar.clear()
        shaharlar = {
            "Toshkent": ["Chilonzor", "Yunusobod", "Bektemir"],
            "Qashqadaryo": ["Qarshi", "Shahrisabz", "Kitob"],
            "Samarqand": ["Registon", "Siab", "Afrosiyob"]
        }
        self.cmb_shahar.addItems(shaharlar.get(viloyat, []))

    def submit(self):
        data = {
            "name": self.edit_name.text(),
            "familiya": self.edit_second.text(),
            "yosh": self.edit_age.text(),
            "jinsi": "M" if self.c1.isChecked() else "F" if self.c2.isChecked() else "",
            "viloyat": self.cmb_viloyat.currentText(),
            "shahar": self.cmb_shahar.currentText()
        }
        with open("test.json", "w") as f:
            json.dump(data, f, indent=4)
        print("Ma'lumotlar JSON faylga yozildi!")

        self.edit_name.clear()
        self.edit_second.clear()
        self.edit_age.clear()
        self.c1.setChecked(False)
        self.c2.setChecked(False)
        self.cmb_viloyat.setCurrentIndex(0)
        self.cmb_shahar.clear()

app = QApplication([])
win = mywindow()
win.show()
app.exec_()
