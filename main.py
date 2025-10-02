# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/













class FlamesGame:
    def __init__(self, name1, name2):
        self.original_name1 = name1.strip()
        self.original_name2 = name2.strip()
        self.name1 = name1.replace(" ", "").lower()
        self.name2 = name2.replace(" ", "").lower()
        self.result = None

    def remove_common_letters(self):
        name1, name2 = self.name1, self.name2
        for ch in name1[:]:
            if ch in name2:
                name1 = name1.replace(ch, "", 1)
                name2 = name2.replace(ch, "", 1)
        return len(name1) + len(name2)

    def calculate(self):
        total_count = self.remove_common_letters()

        if total_count == 0:
            self.result = "Not compatible! Single forever </3"
            return

        flames = ["Friendship", "Love", "Affection", "Marriage", "Enemy", "Sibling"]
        index = 0

        while len(flames) > 1:
            index = (index + total_count - 1) % len(flames)
            flames.pop(index)

        self.result = flames[0]

    def get_result(self):
        if self.result is None:
            self.calculate()
        return f"{self.original_name1} ❤️ {self.original_name2} → {self.result}"


game1 = FlamesGame("Maria Lopez", "Juan Cruz")
print(game1.get_result())

game2 = FlamesGame("Robert", "Jessica")
print(game2.get_result())

game3 = FlamesGame("Anna", "Anna")
print(game3.get_result())

game4 = FlamesGame("Christopher", "Angelica")
print(game4.get_result())

game5 = FlamesGame("Michael", "Sarah")
print(game5.get_result())

import random


class LotteryGame:
    def __init__(self):
        self.winning_numbers = random.sample(range(1, 61), 6)
        self.player_numbers = []

    def get_player_numbers(self):
        for i in range(6):
            num = int(input(f"Enter number {i + 1} (1-60): "))
            if 1 <= num <= 60:
                self.player_numbers.append(num)
            else:
                print("Invalid number, try again!")
                return False  # stop if invalid input
        return True

    def check_results(self):
        matches = set(self.player_numbers) & set(self.winning_numbers)
        match_count = len(matches)

        if match_count == 6:
            prize = 1_000_000
        else:
            prize = match_count * 1000

        print("\nWinning Numbers:", self.winning_numbers)
        print("Your Numbers:", self.player_numbers)
        print("Matched Numbers:", matches)
        print("Total Prize: ₱{:,.0f}".format(prize))

    def play(self):
        if self.get_player_numbers():
            self.check_results()


# Example usage
game = LotteryGame()
game.play()


class GradingSystem:
    def __init__(self):
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            print("Invalid grade ignored!")

    def calculate(self):
        if not self.grades:
            print("No valid grades entered!")
            return

        average = sum(self.grades) / len(self.grades)
        point_grade = ((100 - average) + 10) / 10

        if average < 50:
            remarks = "Dropped"
        elif average < 75:
            remarks = "Failed"
        elif 75 <= average <= 79:
            remarks = "Passed – Satisfactory"
        elif 80 <= average <= 84:
            remarks = "Passed – Good"
        elif 85 <= average <= 89:
            remarks = "Passed – Average"
        elif 90 <= average <= 99:
            remarks = "Passed – Very Good"
        elif average == 100:
            remarks = "Passed – Excellent"
        else:
            remarks = "Invalid"

        print("\nGrades entered:", self.grades)
        print(f"Average Grade: {average:.2f}")
        print(f"Point Grade: {point_grade:.2f}")
        print("Remarks:", remarks)


# Example usage
gs = GradingSystem()
while True:
    g = float(input("Enter grade (-1 to stop): "))
    if g == -1:
        break
    gs.add_grade(g)

gs.calculate()

Replying is disabled
for this message












