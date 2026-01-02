# Grade Analyzer - My First Project In Python
# This program reads grades from a CSV file and calculates statistics

import csv

def read_grades(filename):
    """Read grades from CSV file and return a list"""
    grades_list = []
    
    # Open the file
    with open(filename, 'r') as file:
        # Read the CSV
        reader = csv.DictReader(file)
        
        # Loop through each row
        for row in reader:
            student_name = row['student_name']
            grade = int(row['grade'])  # Convert string to number
            grades_list.append({'name': student_name, 'grade': grade})
    
    return grades_list

def calculate_average(grades_list):
    """Calculate the average grade"""
    total = 0
    count = 0
    
    for student in grades_list:
        total += student['grade']
        count += 1
    
    average = total / count
    return average

def find_highest(grades_list):
    """Find the student with highest grade"""
    highest_student = grades_list[0]
    
    for student in grades_list:
        if student['grade'] > highest_student['grade']:
            highest_student = student
    
    return highest_student

def find_lowest(grades_list):
    """Find the student with lowest grade"""
    lowest_student = grades_list[0]
    
    for student in grades_list:
        if student['grade'] < lowest_student['grade']:
            lowest_student = student
    
    return lowest_student

def save_report(average, highest, lowest):
    """Save the summary report to a file"""
    with open('grade_report.txt', 'w') as file:
        file.write("=== GRADE ANALYSIS REPORT ===\n\n")
        file.write(f"Average Grade: {average:.2f}\n\n")
        file.write(f"Highest Grade: {highest['name']} - {highest['grade']}\n")
        file.write(f"Lowest Grade: {lowest['name']} - {lowest['grade']}\n")
    
    print("Report saved to grade_report.txt!")

def main():
    """Main function that runs the program"""
    print("Starting Grade Analyzer...")
    
    # Read the grades
    grades = read_grades('grades.csv')
    print(f"Loaded {len(grades)} student grades")
    
    # Calculate statistics
    avg = calculate_average(grades)
    highest = find_highest(grades)
    lowest = find_lowest(grades)
    
    # Display results
    print(f"\nAverage Grade: {avg:.2f}")
    print(f"Highest: {highest['name']} with {highest['grade']}")
    print(f"Lowest: {lowest['name']} with {lowest['grade']}")
    
    # Save report
    save_report(avg, highest, lowest)
    print("\nAnalysis complete!")

# Run the program
if __name__ == "__main__":
    main()
