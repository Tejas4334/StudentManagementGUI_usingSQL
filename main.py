import sys
from tkinter.filedialog import dialogstates

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QDropEvent, QIcon

from PyQt6.QtWidgets import QGridLayout, QLabel, QLineEdit, QApplication, \
    QWidget, QPushButton, QMainWindow, QTableWidget, QTableWidgetItem, QDialog, \
    QVBoxLayout, QComboBox, QToolBar, QStatusBar, QMessageBox

import sqlite3


class MainWindow(QMainWindow):
    def load_data(self):
        connection = sqlite3.connect("database.db")
        result = list(connection.execute("SELECT * FROM students"))
        self.table.setRowCount(0)
        
        for row_number , row_data in enumerate(result):
            self.table.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.table.setItem(row_number, column_number,QTableWidgetItem(str(data)))
                
        connection.close()
    
    def insert(self):
        dialog = InsertDialog()
        dialog.exec()

    def search(self):
        dialog = SearchDialog()
        dialog.exec()

    def edit(self):
        dialog = Edit_Dialog()
        dialog.exec()
        
    def delete(self):
        dialog = Delete_Dialog()
        dialog.exec()
    
    def cell_clicked(self):
        edit_button = QPushButton("Edit Selection")
        edit_button.clicked.connect(self.edit)
        
        delete_button = QPushButton("delete Selection")
        delete_button.clicked.connect(self.delete)
        
        children = self.findChildren(QPushButton)
        if children:
            for child in children:
                self.statusBar.removeWidget(child)
        
        self.statusBar.addWidget(edit_button)
        self.statusBar.addWidget(delete_button)
    
    def about(self):
        dialog = AboutDialog()
        dialog.exec()
        
        
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("SQL Student Management System")
        self.setMinimumSize(500,500)
        
        
        file_menu = self.menuBar().addMenu("&File")
        help_menu = self.menuBar().addMenu("&Help")
        
        add_student_action = QAction(QIcon("icons/add.png"),"Add Student",self)
        add_student_action.triggered.connect(self.insert)
        file_menu.addAction(add_student_action)
        
        search_student_action = QAction(QIcon("icons/search.png"),"Search", self)
        search_student_action.triggered.connect(self.search)
        file_menu.addAction(search_student_action)
        
        about_action = QAction("About",self)
        help_menu.addAction(about_action)
        about_action.setMenuRole(QAction.MenuRole.NoRole)
        about_action.triggered.connect(self.about)
        
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("ID","Name","Course","Mobile No."))
        self.table.verticalHeader().setVisible(False)
        self.setCentralWidget(self.table)
    
        toolbar = QToolBar()
        toolbar.setMovable(True)
        
        toolbar.addAction(add_student_action)
        toolbar.addAction(search_student_action)
        self.addToolBar(toolbar)
        
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        
        self.table.cellClicked.connect(self.cell_clicked)
        
    

class AboutDialog(QMessageBox):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("About this project")
        content = """
            This is an Student Database management system Project,
            Developed in Python for the DBMS Project
            Developed By:
                Tejas Mahajan   (TECC124)
                Krushna Garde   (TECC114)
                Aditya Bharate  (TECCC101)
        """
        self.setText(content)


class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Add Student Data")
        self.setFixedWidth(300)
        self.setFixedHeight(300)
        
        layout = QVBoxLayout()
        
        
        
#Add student name widget ======================================================
        
        self.stuName= QLineEdit()
        self.stuName.setPlaceholderText("Enter Name of Student")
        layout.addWidget(self.stuName)

#Add student course widget ====================================================
        
        self.stuCourse = QComboBox()
        courses = ["Biology","Math","Astronomy","Physics"]
        self.stuCourse.addItems(courses)
        layout.addWidget(self.stuCourse)
        
#Add Mobile Widget ============================================================
        self.stuMobile = QLineEdit()
        self.stuMobile.setPlaceholderText("Mobile Number")
        layout.addWidget(self.stuMobile)
        
# Add submit button ===========================================================
        submit = QPushButton("register")
        submit.clicked.connect(self.add_student)
        
        layout.addWidget(submit)
        
# Setting the layout ==========================================================
        self.setLayout(layout)
    
    def add_student(self):
        name =self.stuName.text()
        course = self.stuCourse.itemText(self.stuCourse.currentIndex())
        mobile = self.stuMobile.text()
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        cursor.execute("INSERT INTO students (name,course,mobile) VALUES(?,?,?)",
                       (name , course, mobile))
        connection.commit()
        cursor.close()
        connection.close()
        
        student_manage.load_data()
        self.close()


class SearchDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search Student")
        self.setFixedWidth(300)
        self.setFixedHeight(300)
        
        layout = QVBoxLayout()

        self.search_field = QLineEdit()
        self.search_field.setPlaceholderText("Name to search:")
        
        layout.addWidget(self.search_field)
        
        button = QPushButton("Search Name")
        button.clicked.connect(self.search)
        layout.addWidget(button)
        
        self.setLayout(layout)
        
    def search(self):
        name = self.search_field.text().strip()
        if not name:
            return
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        
        cursor.execute("SELECT * FROM students WHERE name LIKE ?", (name,))
        rows = cursor.fetchall()

        connection.close()
        # cursor.close()

        print("search result: ",rows)
        
        student_manage.table.clearSelection()
        
        items = student_manage.table.findItems(name, Qt.MatchFlag.MatchContains)
        
        if not items:
            print("No match Found")
            return
        
        for item in items:
            print(item)
            row = item.row()
            if student_manage.table.item(row, 1) is not None:
                student_manage.table.item(row,1).setSelected(True)


    
    # def search(self):
    #     name = self.search_field.text().strip()
    #     if not name:
    #         return
    #
    #     # optional: also verify DB record
    #     connection = sqlite3.connect("database.db")
    #     cursor = connection.cursor()
    #     cursor.execute("SELECT * FROM students WHERE name LIKE ?", (name,))
    #     rows = cursor.fetchall()
    #     connection.close()
    #
    #     print("Search results:", rows)
    #
    #     # clear current selection
    #     student_manage.table.clearSelection()
    #
    #     # find matching cells
    #     items = student_manage.table.findItems(name, Qt.MatchFlag.MatchContains)
    #
    #     if not items:
    #         print("No matches found in table")
    #         return
    #
    #     # safely select matching rows
    #     for item in items:
    #         row = item.row()
    #         if student_manage.table.item(row, 1) is not None:
    #             student_manage.table.selectRow(row)
    #
    #     # keep dialog open (remove next line if you want to close it)
    #     # self.close()
    

class Delete_Dialog(QDialog):
    # pass
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Delete Student Data")
        self.setFixedWidth(300)
        self.setFixedHeight(300)
        
        layout = QGridLayout()
        
        confirmation_text = QLabel("Are You sure you want to delete this ? ")
        layout.addWidget(confirmation_text)
        
        yes_button = QPushButton("Yes",self)
        yes_button.clicked.connect(self.delete)
        layout.addWidget(yes_button)
        
        no_button = QPushButton("No",self)
        no_button.clicked.connect(self.close)
        layout.addWidget(no_button)
        
        self.setLayout(layout)
    
    def delete(self):
        index = student_manage.table.currentRow()
        stu_id = student_manage.table.item(index,0).text()
        
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        cursor.execute("DELETE FROM students WHERE id = ?", (stu_id,))
        
        connection.commit()
        cursor.close()
        connection.close()
        
        student_manage.load_data()
        
        self.close()
        
        
        
        confirmation_widget = QMessageBox()
        confirmation_widget.setWindowTitle("Success!!")
        confirmation_widget.setText("Successfully Deleted the Record")
        confirmation_widget.exec()
        
    
class Edit_Dialog(QDialog):
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Update Student Data")
        self.setMinimumSize(300,300)
        

        layout = QVBoxLayout()
        
        index = student_manage.table.currentRow()
        
        self.student_id = student_manage.table.item(index,0).text()
        # Add student name widget ======================================================
        
        student_name = student_manage.table.item(index,1).text()
        
        self.stuName = QLineEdit(student_name)
        self.stuName.setPlaceholderText("Enter Name of Student")
        layout.addWidget(self.stuName)

        # Add student course widget ====================================================
        
        student_course = student_manage.table.item(index, 2).text()
        
        self.stuCourse = QComboBox()
        courses = ["Biology", "Math", "Astronomy", "Physics"]
        self.stuCourse.addItems(courses)
        self.stuCourse.setCurrentText(student_course)
        layout.addWidget(self.stuCourse)

        # Add Mobile Widget ============================================================
        student_moblie = student_manage.table.item(index, 3).text()
        
        self.stuMobile = QLineEdit(student_moblie)
        self.stuMobile.setPlaceholderText("Mobile Number")
        layout.addWidget(self.stuMobile)

        # Add submit button ===========================================================
        submit = QPushButton("Update")
        submit.clicked.connect(self.update)

        layout.addWidget(submit)

        # Setting the layout ==========================================================
        self.setLayout(layout)
        
    def update(self):
        # pass
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()
        cursor.execute("UPDATE students SET name = ?, course = ?, mobile = ? WHERE id = ?",
                       (self.stuName.text(),
                        self.stuCourse.itemText(self.stuCourse.currentIndex()),
                        self.stuMobile.text(),
                        self.student_id))
        
        connection.commit()
        cursor.close()
        connection.close()
        
        student_manage.load_data()
        
        
app = QApplication(sys.argv)
student_manage = MainWindow()
student_manage.show()
student_manage.load_data()
sys.exit(app.exec())


#
#
#