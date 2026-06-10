# Student Grade Calculator
# CIS261 - Student Records Manager

import os

DATA_FILE = "student_grades.txt"


def calculate_average(test1, test2, test3):
    return round((test1 + test2 + test3) / 3, 2)


def determine_letter_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_records(filename):
    records = []
    if not os.path.exists(filename):
        return records

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Warning: Skipping invalid record on line {line_number}.")
                    continue

                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    record = {
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    }
                    records.append(record)
                except ValueError:
                    print(f"Warning: Skipping malformed numeric data on line {line_number}.")
    except IOError as error:
        print(f"Error loading records: {error}")

    return records


def save_records(filename, records):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for record in records:
                file.write(
                    f"{record['name']}|{record['id']}|{record['test1']:.2f}|{record['test2']:.2f}|"
                    f"{record['test3']:.2f}|{record['average']:.2f}|{record['grade']}\n"
                )
        print(f"Saved {len(records)} record(s) to '{filename}'.")
    except IOError as error:
        print(f"Error saving records: {error}")


def get_non_empty_input(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_float_input(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value.upper() == "ESC":
            raise KeyboardInterrupt
        try:
            number = float(value)
            if number < 0 or number > 100:
                print("Please enter a score between 0 and 100.")
            else:
                return round(number, 2)
        except ValueError:
            print("Invalid number. Enter a valid score or type ESC to quit.")


def add_student_record(records):
    print("\nAdd a New Student Record")
    print("Type ESC at any prompt to return to the menu.")
    try:
        name = get_non_empty_input("Student name: ")
        if name.upper() == "ESC":
            return
        student_id = get_non_empty_input("Student ID: ")
        if student_id.upper() == "ESC":
            return
        test1 = get_float_input("Test 1 score: ")
        test2 = get_float_input("Test 2 score: ")
        test3 = get_float_input("Test 3 score: ")
    except KeyboardInterrupt:
        print("Returning to main menu.")
        return

    average = calculate_average(test1, test2, test3)
    grade = determine_letter_grade(average)
    new_record = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade,
    }
    records.append(new_record)
    print(f"Added student '{name}' with average {average:.2f} and grade {grade}.\n")


def display_students(records):
    if not records:
        print("\nNo student records available. Add a student first.")
        return

    print("\nStudent Records")
    header = (
        f"{'Name':<20} {'ID':<12} {'Test1':>7} {'Test2':>7} "
        f"{'Test3':>7} {'Average':>9} {'Grade':>7}"
    )
    print(header)
    print("-" * len(header))
    for record in records:
        print(
            f"{record['name']:<20} {record['id']:<12} "
            f"{record['test1']:7.2f} {record['test2']:7.2f} {record['test3']:7.2f} "
            f"{record['average']:9.2f} {record['grade']:>7}"
        )


def display_statistics(records):
    if not records:
        print("\nNo records to calculate statistics.")
        return

    averages = [record["average"] for record in records]
    highest = max(averages)
    lowest = min(averages)
    class_average = round(sum(averages) / len(averages), 2)

    print("\nClass Statistics")
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Class average:   {class_average:.2f}")


def search_student_by_name(records):
    if not records:
        print("\nNo student records available to search.")
        return

    query = get_non_empty_input("Enter student name to search: ").lower()
    matches = [r for r in records if query in r["name"].lower()]

    if not matches:
        print(f"No student found matching '{query}'.")
        return

    print(f"\nSearch results for '{query}':")
    header = (
        f"{'Name':<20} {'ID':<12} {'Test1':>7} {'Test2':>7} "
        f"{'Test3':>7} {'Average':>9} {'Grade':>7}"
    )
    print(header)
    print("-" * len(header))
    for record in matches:
        print(
            f"{record['name']:<20} {record['id']:<12} "
            f"{record['test1']:7.2f} {record['test2']:7.2f} {record['test3']:7.2f} "
            f"{record['average']:9.2f} {record['grade']:>7}"
        )


def print_menu():
    print("\nStudent Grade Calculator")
    print("1. Add new student record")
    print("2. Display all students")
    print("3. Display class statistics")
    print("4. Search for a student by name")
    print("5. Save records to file")
    print("ESC. Exit program")


def main():
    records = load_records(DATA_FILE)
    print(f"Loaded {len(records)} student record(s) from '{DATA_FILE}'.")

    while True:
        print_menu()
        selection = input("Enter option number or ESC to exit: ").strip()
        if not selection:
            print("Please choose a valid option.")
            continue
        if selection.upper() == "ESC":
            break

        if selection == "1":
            add_student_record(records)
        elif selection == "2":
            display_students(records)
        elif selection == "3":
            display_statistics(records)
        elif selection == "4":
            search_student_by_name(records)
        elif selection == "5":
            save_records(DATA_FILE, records)
        else:
            print("Invalid selection. Please choose a menu number or ESC.")

    print("\nExiting program and saving records...")
    save_records(DATA_FILE, records)
    print("Goodbye!")


if __name__ == "__main__":
    main()

