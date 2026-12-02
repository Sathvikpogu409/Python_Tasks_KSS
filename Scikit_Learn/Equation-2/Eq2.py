# Step 1: Import the required libraries
from random import randint
from sklearn.linear_model import LinearRegression


# Step 2: Set the training dataset limits
TRAIN_SET_LIMIT = 1000
TRAIN_SET_COUNT = 100


# Step 3: Create empty lists for input and output
TRAIN_INPUT = list()
TRAIN_OUTPUT = list()


# Step 4: Generate random training data
for i in range(TRAIN_SET_COUNT):

    # Generate four random input values
    a = randint(0, TRAIN_SET_LIMIT)
    b = randint(0, TRAIN_SET_LIMIT)
    c = randint(0, TRAIN_SET_LIMIT)
    d = randint(0, TRAIN_SET_LIMIT)

    # Apply the given mathematical equation
    # y = 7a + 3b + 4c + 9d
    op = (7*a) + (3*b) + (4*c) + (9*d)

    # Store input values and output values
    TRAIN_INPUT.append([a, b, c, d])
    TRAIN_OUTPUT.append(op)


# Step 5: Create a Linear Regression model
predictor = LinearRegression(n_jobs=-1)


# Step 6: Train the Linear Regression model
predictor.fit(X=TRAIN_INPUT, y=TRAIN_OUTPUT)


# Step 7: Create testing data
# Expected output = 7(10) + 3(20) + 4(30) + 9(40)
X_TEST = [[10, 20, 30, 40]]


# Step 8: Predict the output using the trained model
outcome = predictor.predict(X=X_TEST)


# Step 9: Get the coefficients (weights)
coefficients = predictor.coef_


# Step 10: Display the final output
print("Outcome:", outcome)
print("Coefficients:", coefficients)
