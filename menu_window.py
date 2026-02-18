from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout, QListWidget
from helper import questions


class MenuWindow(QWidget):
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setWindowTitle("Меню")
        self.resize(400, 300)

        # ---------- Заголовок ----------
        self.lb_title = QLabel("📚 Меню")
        self.lb_title.setAlignment(Qt.AlignCenter)
        self.lb_title.setStyleSheet("font-size: 20px;")

        # ---------- Статистика ----------
        self.lb_stats = QLabel()
        self.update_stats()

        # ---------- Список питань ----------
        self.list_questions = QListWidget()
        self.update_question_list()

        # ---------- Кнопка повернення ----------
        self.btn_back = QPushButton("🔙 Назад до гри")
        self.btn_back.clicked.connect(self.back_to_main)

        # ---------- Layout ----------
        layout = QVBoxLayout()

        layout.addWidget(self.lb_title)
        layout.addWidget(self.lb_stats)
        layout.addWidget(QLabel("📋 Список питань:"))
        layout.addWidget(self.list_questions)

        layout.addStretch()
        layout.addWidget(self.btn_back)

        self.setLayout(layout)

    def update_stats(self):
        total_asked = 0
        for q in questions:
            total_asked += q.count_asked

        total_right = 0
        for q in questions:
            total_right += q.count_right
        
        self.lb_stats.setText(f"📊 Статистика:\nВсього відповідей: {total_asked}\nПравильних: {total_right}")
        
    def update_question_list(self):
        self.list_questions.clear()
        for q in questions:
            self.list_questions.addItem(q.question)

    def back_to_main(self):
        self.close()
        self.main_window.show()
