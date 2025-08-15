# --------------------------------------
# Simple Machine Learning Demo
# --------------------------------------

from sklearn import datasets, svm
from sklearn.tree import DecisionTreeClassifier

# --------------------------------------

def learn(classifier, dataset): #This function trains a classifier and evaluates its accuracy.
    n = len(dataset.data)
    classifier.fit(dataset.data[:-n//2], dataset.target[:-n//2]) #Trains the classifier using the first half of the dataset.
    predicted_answers = classifier.predict(dataset.data[-n//2:]) #predicts based on 2nd half of dataset
    correct_answers = dataset.target[-n//2:]

    correct = 0
    for predicted, target in zip(predicted_answers, correct_answers):
        if predicted == target:
            correct += 1
    print("Percentage correct = {:.2f}\n".format(100 * correct / (n // 2)))
# Accuracy Calculation: Compares predicted answers with actual answers and calculates the percentage correct.
# --------------------------------------

def dataset_demonstration(dataset): # This function prints out the dataset 
    # and its classifications to help understand the data being used.
    print("Dataset Data")
    print(dataset.data)
    print("Length:", len(dataset.data))
    print("Dataset Classifications")
    print(dataset.target)
    print("Length:", len(dataset.target))

# --------------------------------------

def main(): # The main function that loads the dataset, demonstrates it, 
    # then trains and evaluates both SVM and Decision Tree classifiers.
    digits = datasets.load_digits() #Loads the digits dataset, which consists of 8x8 images of hand-written digits.
    dataset_demonstration(digits)

    classifier = svm.SVC(gamma=0.001, C=100.0) #svm.SVC: Initializes the Support Vector Machine classifier with specific parameters.
    print("Support Vector Machine")
    learn(classifier, digits) # learn Evaluates the performance of the SVM classifier.

    for depth in range(1, 11):
        classifier = DecisionTreeClassifier(max_depth = depth) # Decision Tree Classifier: Loops through different depths (1 to 10) to train and evaluate Decision Tree classifiers.
        print("Decision Tree of Depth", depth)
        learn(classifier, digits)

# --------------------------------------

if __name__ == "__main__": #only runs main if script executed directly (cannot be imported)
    main()
 # This script uses the digits dataset to train and evaluate two types of machine learning classifiers: Support Vector Machines (SVM) and Decision Trees. 
 # It demonstrates how to fit a model, make predictions, and calculate accuracy.
