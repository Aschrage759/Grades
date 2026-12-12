import csv
from pathlib import Path


class Grades:

    def __init__(self) -> None:
        """Initialize the grades file."""
        self.__grade_file = Path(__file__).with_name("grades.csv")

    def get_highest(self, scores: list[float]) -> float:
        """Return the highest score."""
        return max(scores)

    def get_lowest(self, scores: list[float]) -> float:
        """Return the lowest score."""
        return min(scores)

    def get_average(self, scores: list[float]) -> float:
        """Calculate the average score."""
        return sum(scores) / len(scores)

    def save_grades(self, name: str, scores: list[float]) -> None:
        """Save student information and calculated grades."""
        attempts = len(scores)
        highest = self.get_highest(scores)
        lowest = self.get_lowest(scores)
        average = self.get_average(scores)

        saved_scores = scores.copy()

        while len(saved_scores) < 4:
            saved_scores.append("")

        new_file = (
            not self.__grade_file.exists()
            or self.__grade_file.stat().st_size == 0
        )

        with open(
            self.__grade_file,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if new_file:
                writer.writerow([
                    "Student Name",
                    "Attempts",
                    "Score 1",
                    "Score 2",
                    "Score 3",
                    "Score 4",
                    "Highest Grade",
                    "Lowest Grade",
                    "Average Grade"
                ])

            writer.writerow([
                name,
                attempts,
                saved_scores[0],
                saved_scores[1],
                saved_scores[2],
                saved_scores[3],
                f"{highest:.2f}",
                f"{lowest:.2f}",
                f"{average:.2f}"
            ])
