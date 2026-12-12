import csv
from PyQt6.QtWidgets import QMainWindow
from gui import Ui_MainWindow
from grades import Grades


class Logic(QMainWindow, Ui_MainWindow):

    def __init__(self) -> None:
        """Initialize the grades application."""
        super().__init__()
        self.setupUi(self)
        self.setFixedSize(self.size())

        self.__grades = Grades()

        self.__messages = [
            self.label_4,
            self.label_5,
            self.label_6,
            self.label_7,
            self.label_8,
            self.label_9,
            self.label_10,
            self.label_11
        ]

        self.__score_inputs = [
            self.input_score1,
            self.input_score2,
            self.input_score3,
            self.input_score4
        ]

        self.output_highest.setReadOnly(True)
        self.output_lowest.setReadOnly(True)
        self.output_average.setReadOnly(True)

        for message in self.__messages:
            message.setGeometry(20, 480, 560, 30)

        self.hide_messages()
        self.clear_results()
        self.update_score_fields()

        self.button_submit.clicked.connect(
            self.submit_grades
        )

        self.button_reset.clicked.connect(
            self.reset_inputs
        )

        self.input_attempts.textChanged.connect(
            self.update_score_fields
        )

    def hide_messages(self) -> None:
        """Hide all error and success messages."""
        for message in self.__messages:
            message.hide()

    def clear_results(self) -> None:
        """Clear the calculated grade results."""
        self.output_highest.clear()
        self.output_lowest.clear()
        self.output_average.clear()

    def update_score_fields(self) -> None:
        """Enable score fields based on the number of attempts."""
        try:
            attempts = int(
                self.input_attempts.text().strip()
            )

        except ValueError:
            attempts = 0

        if attempts < 1 or attempts > 4:
            attempts = 0

        for index in range(len(self.__score_inputs)):

            if index < attempts:
                self.__score_inputs[index].setEnabled(True)

            else:
                self.__score_inputs[index].clear()
                self.__score_inputs[index].setEnabled(False)

    def submit_grades(self) -> None:
        """Validate inputs, calculate grades, and save results."""
        self.hide_messages()
        self.clear_results()

        name = self.input_name.text().strip()

        if not name:
            self.label_5.show()
            return

        attempts_text = self.input_attempts.text().strip()

        if not attempts_text:
            self.label_6.show()
            return

        try:
            attempts = int(attempts_text)

        except ValueError:
            self.label_10.show()
            return

        if attempts < 1 or attempts > 4:
            self.label_7.show()
            return

        scores = []

        for index in range(attempts):

            score_text = (
                self.__score_inputs[index].text().strip()
            )

            if not score_text:
                self.label_8.show()
                return

            try:
                score = float(score_text)

            except ValueError:
                self.label_10.show()
                return

            if not 1 <= score <= 100:
                self.label_9.show()
                return

            scores.append(score)

        try:
            highest = self.__grades.get_highest(scores)
            lowest = self.__grades.get_lowest(scores)
            average = self.__grades.get_average(scores)

            self.__grades.save_grades(name, scores)

        except (OSError, csv.Error, UnicodeError):
            self.label_11.show()
            return

        self.output_highest.setText(f"{highest:.2f}")
        self.output_lowest.setText(f"{lowest:.2f}")
        self.output_average.setText(f"{average:.2f}")

        self.label_4.show()

    def reset_inputs(self) -> None:
        """Clear all inputs, results, and status messages."""
        self.input_name.clear()
        self.input_attempts.clear()

        for score_input in self.__score_inputs:
            score_input.clear()

        self.clear_results()
        self.hide_messages()
        self.update_score_fields()

        self.input_name.setFocus()
