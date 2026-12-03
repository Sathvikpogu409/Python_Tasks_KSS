
# ------------------------------------------------------------
# HOUSE PRICE PREDICTION USING SEVEN MACHINE LEARNING ALGORITHMS
# Dataset: kc_house_data.csv
# Target column: price
# ------------------------------------------------------------

# STEP 1: IMPORT REQUIRED LIBRARIES

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor

from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor,
    ExtraTreesRegressor
)

from sklearn.neighbors import KNeighborsRegressor
from sklearn.svm import SVR

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ------------------------------------------------------------
# STEP 2: LOAD THE DATASET
# ------------------------------------------------------------

df = pd.read_csv("kc_house_data.csv")

print("\nFIRST FIVE RECORDS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nDATASET INFORMATION")
df.info()

# Check required columns
required_columns = ["id", "date", "price", "zipcode"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

# Check for missing target values
df = df.dropna(subset=["price"])


# ------------------------------------------------------------
# STEP 3: DATA PREPROCESSING
# ------------------------------------------------------------

# Convert date column into datetime format
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# Extract useful date features
df["sale_year"] = df["date"].dt.year
df["sale_month"] = df["date"].dt.month

# Remove ID and original date columns
df = df.drop(columns=["id", "date"])

# Separate input features and target variable
X = df.drop(columns=["price"])
y = df["price"]

# Treat zipcode as a categorical feature
X["zipcode"] = X["zipcode"].fillna("Unknown").astype(str)

# Identify categorical columns explicitly
categorical_features = ["zipcode"]

# All remaining columns are numerical
numeric_features = [
    col for col in X.columns
    if col not in categorical_features
]

print("\nNUMERICAL FEATURES")
print(numeric_features)

print("\nCATEGORICAL FEATURES")
print(categorical_features)


# ------------------------------------------------------------
# STEP 4: DATA PREPROCESSING PIPELINES
# ------------------------------------------------------------

# Numerical preprocessing
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

# Categorical preprocessing
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# Combine numerical and categorical preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)


# ------------------------------------------------------------
# STEP 5: SPLIT DATA INTO TRAINING AND TESTING SETS
# ------------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTRAINING RECORDS:", len(X_train))
print("TESTING RECORDS:", len(X_test))


# ------------------------------------------------------------
# STEP 6: CREATE SEVEN MACHINE LEARNING ALGORITHMS
# ------------------------------------------------------------

models = {

    "Linear Regression": LinearRegression(),

    "Decision Tree Regressor": DecisionTreeRegressor(
        random_state=42
    ),

    "Random Forest Regressor": RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    ),

    "KNN Regressor": KNeighborsRegressor(
        n_neighbors=5
    ),

    "Support Vector Regression": SVR(
        kernel="rbf"
    ),

    "Gradient Boosting Regressor": GradientBoostingRegressor(
        random_state=42
    ),

    "Extra Trees Regressor": ExtraTreesRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )
}


# ------------------------------------------------------------
# STEP 7: TRAIN AND EVALUATE ALL SEVEN MODELS
# ------------------------------------------------------------

results = []

for model_name, model in models.items():

    print("\n======================================")
    print("ALGORITHM:", model_name)
    print("======================================")

    # Create preprocessing and model pipeline
    pipeline = Pipeline(steps=[
        ("preprocessing", preprocessor),
        ("model", model)
    ])

    # Train the model
    pipeline.fit(X_train, y_train)

    # Predict house prices
    y_pred = pipeline.predict(X_test)

    # Calculate evaluation metrics
    mae = mean_absolute_error(y_test, y_pred)

    rmse = np.sqrt(
        mean_squared_error(y_test, y_pred)
    )

    r2 = r2_score(y_test, y_pred)

    # Display results
    print("R2 Score:", round(r2, 4))
    print("MAE:", round(mae, 2))
    print("RMSE:", round(rmse, 2))

    # Store results
    results.append({
        "Algorithm": model_name,
        "R2 Score": r2,
        "MAE": mae,
        "RMSE": rmse
    })


# ------------------------------------------------------------
# STEP 8: COMPARE ALL SEVEN ALGORITHMS
# ------------------------------------------------------------

results_df = pd.DataFrame(results)

# Sort models according to R2 score
results_df = results_df.sort_values(
    by="R2 Score",
    ascending=False
)

print("\n======================================")
print("SEVEN ALGORITHMS COMPARISON")
print("======================================")

print(
    results_df.to_string(index=False)
)

# Save results into CSV file
results_df.to_csv(
    "algorithm_comparison.csv",
    index=False
)


# ------------------------------------------------------------
# STEP 9: DISPLAY THE BEST-PERFORMING ALGORITHM
# ------------------------------------------------------------

best_model_name = results_df.iloc[0]["Algorithm"]

best_r2_score = results_df.iloc[0]["R2 Score"]

print("\n======================================")
print("BEST-PERFORMING ALGORITHM")
print("======================================")

print("Algorithm:", best_model_name)

print("R2 Score:", round(best_r2_score, 4))

print("\nComparison results saved successfully.")

print("\nHOUSE PRICE PREDICTION PROJECT COMPLETED!")
