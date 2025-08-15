import numpy as np
import matplotlib.pyplot as plt
# -------------------------------------------------
# CSCI 127, Lab 12                                |
# Month _11_, 2024                                |
# Ingrid Peters                                   |
# -------------------------------------------------
#Write a program to generate a graph that matches the attached PNG image (below) as closely as possibly.
#Produce the desired bar graph using the information ontained in the numpy arrays named college_names and college_enrollments.

def read_file(file_name="fall-2020.csv"):
    college_names = []
    college_names = [] #create empty lists
    enrollments = []
    with open(file_name, 'r') as file: #open csv file to read
        next(file) #skip the header row
        for line in file: #split based on order of columns: Enrollment then Name
            enrollment_value, name = line.strip().split(',') #split by commas
            college_names.append(name) #appends onto the list 
            enrollments.append(int(enrollment_value)) #converts enrollment to integer, appends onto list

# Convert the lists into numpy arrays using np.array(), return a tuple with two items: 
# (1) a numpy array that contains each college name 
# (2) a corresponding numpy array that contains each college's enrollment.

    college_names_array = np.array(college_names)
    enrollments_array = np.array(enrollments)
    return college_names_array, enrollments_array

# -------------------------------------------------

    
def main(file_name): #main function creates & plots bar graph
    college_names, college_enrollments = read_file(file_name) #read data from file
    
    # Sets colors: alternating gold and blue
    colors = ["gold" if i % 2 == 0 else "blue" for i in range(len(college_names))]
    
    # Plots a bar graph
    plt.figure(figsize=(10, 6))
    plt.bar(college_names, college_enrollments, color=colors)
    
    # Sets title and corresponding labels
    plt.title("MSU Enrollments\nFall 2020") #plot title
    plt.xlabel("College") #label x axis
    plt.ylabel("Enrollment") #label y axis
    
    # sets y-axis
    plt.ylim(0, 5000) #y-axis range
    plt.yticks(np.arange(0, 5001, 1000)) #y-axis increments 0-5000 in increments of 10000
    
    plt.show() #shows the plot
# -------------------------------------------------

main("fall-2020.csv") #call main to display bar graph
