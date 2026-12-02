# ==========================================================
# STEP 1: IMPORT LIBRARIES
# ==========================================================

# randint is used to generate random numbers
from random import randint

# LinearRegression is the machine learning model
from sklearn.linear_model import LinearRegression


# ==========================================================
# STEP 2: CREATE SETTINGS FOR TRAINING DATA
# ==========================================================

# Maximum random number allowed
TRAIN_SET_LIMIT = 1000

# Number of training examples we want
TRAIN_SET_COUNT = 100


# ==========================================================
# STEP 3: CREATE EMPTY LISTS
# ==========================================================

# This list will store our input data
TRAIN_INPUT = list()

# This list will store the expected output
TRAIN_OUTPUT = list()


# ==========================================================
# STEP 4: GENERATE TRAINING DATA
# ==========================================================

# Generate 100 training examples
for i in range(TRAIN_SET_COUNT):

    # Generate random value for a
    a = randint(0, TRAIN_SET_LIMIT)

    # Generate random value for b
    b = randint(0, TRAIN_SET_LIMIT)

    # Generate random value for c
    c = randint(0, TRAIN_SET_LIMIT)

    # Calculate the expected output
    # Formula: y = 10a + 2b + 3c
    op = (10 * a) + (2 * b) + (3 * c)

    # Store the input values
    TRAIN_INPUT.append([a, b, c])

    # Store the corresponding output
    TRAIN_OUTPUT.append(op)


# ==========================================================
# STEP 5: CREATE THE LINEAR REGRESSION MODEL
# ==========================================================

# Create a Linear Regression model
predictor = LinearRegression(n_jobs=-1)


# ==========================================================
# STEP 6: TRAIN THE MODEL
# ==========================================================

# Give the training data to the model
# X = input data
# y = expected output
predictor.fit(
    X=TRAIN_INPUT,
    y=TRAIN_OUTPUT
)


# ==========================================================
# STEP 7: CREATE TEST DATA
# ==========================================================

# New input values that the model has not seen before
X_TEST = [[10, 20, 30]]

# Expected answer:
# (10 * 10) + (2 * 20) + (3 * 30)
# = 100 + 40 + 90
# = 230


# ==========================================================
# STEP 8: MAKE A PREDICTION
# ==========================================================

# Ask the trained model to predict the output
outcome = predictor.predict(X=X_TEST)


# ==========================================================
# STEP 9: GET THE LEARNED COEFFICIENTS
# ==========================================================

# Show the weights learned by the model
coefficients = predictor.coef_


# ==========================================================
# STEP 10: DISPLAY THE RESULT
# ==========================================================

print(
    'Outcome : {}\nCoefficients : {}'.format(
        outcome,
        coefficients
    )
)
