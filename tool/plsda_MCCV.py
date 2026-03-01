
import numpy as np
import pandas as pd
from sklearn.cross_decomposition import PLSRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder


def plsda_mccv(X, Y, max_components=10, n_splits=100, test_size=0.3):
    """
    Perform PLS-DA with Monte Carlo Cross-Validation and find the best number of components.

    Parameters:
    X : DataFrame or ndarray
        The feature matrix.
    Y : Series or ndarray
        The target variable.
    max_components : int
        The maximum number of PLS components to test.
    n_splits : int
        Number of MCCV splits (iterations).
    test_size : float
        Proportion of the dataset to include in the test split.
    random_state : int or None
        Random state for reproducibility.

    Returns:
    mean_accuracies : list
        List of mean accuracies for each number of components.
    std_accuracies : list
        List of standard deviations of accuracies for each number of components.
    best_n_components : int
        The number of components that gives the best mean accuracy.
    """
    # Encode the target variable if it's categorical
    le = LabelEncoder()
    Y_encoded = le.fit_transform(Y)

    mean_accuracies = []
    std_accuracies = []

    # Iterate over the number of components
    for n_components in range(1, max_components + 1):
        accuracies = []

        for i in range(n_splits):
            # Split the data into training and testing sets
            X_train, X_test, Y_train, Y_test = train_test_split(
                X, Y_encoded, test_size=test_size,
            )

            # Initialize PLS with the current number of components
            pls = PLSRegression(n_components=n_components)

            # Fit the PLS model on the training data
            pls.fit(X_train, Y_train)

            # Predict on the testing data
            Y_pred = pls.predict(X_test)

            # Convert the predicted continuous values into class labels
            Y_pred_class = np.where(Y_pred > 0.5, 1, 0)  # Binarize predictions

            # Calculate accuracy and store it
            acc = accuracy_score(Y_test, Y_pred_class)
            accuracies.append(acc)



        # Store the mean and std accuracy for the current number of components
        mean_accuracies.append(np.mean(accuracies))
        std_accuracies.append(np.std(accuracies))

    # Find the best number of components
    best_n_components = np.argmax(mean_accuracies) + 1  # +1 because component index starts from 1

    return mean_accuracies, std_accuracies, best_n_components