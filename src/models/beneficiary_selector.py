import pandas as pd
from sklearn.tree import DecisionTreeClassifier

class BeneficiarySelector:
    def __init__(self):
        # We will use a simple Decision Tree Classifier
        self.model = DecisionTreeClassifier(max_depth=3, random_state=42)
        self.is_trained = False

        # In a real scenario, this would be trained on historical, unbiased data.
        # For demonstration purposes, we create some synthetic dummy data.
        self._train_dummy_model()

    def _train_dummy_model(self):
        # Dummy data:
        # Features: [Income (in INR), Age, Occupation_Code]
        # Occupation Code: 1 (Farmer), 2 (Unemployed), 3 (Salaried), 4 (Business)
        # Target: 1 (Eligible), 0 (Not Eligible)

        # Logic:
        # - Farmers (1) or Unemployed (2) with Income < 500000 -> Eligible
        # - Salaried (3) with Income < 300000 -> Eligible
        # - Business (4) -> Not Eligible

        X_train = pd.DataFrame([
            [200000, 35, 1], # Farmer, low income -> Eligible
            [800000, 45, 1], # Farmer, high income -> Not Eligible
            [100000, 25, 2], # Unemployed, low income -> Eligible
            [400000, 28, 3], # Salaried, medium income -> Not Eligible
            [250000, 30, 3], # Salaried, low income -> Eligible
            [600000, 50, 4], # Business -> Not Eligible
            [1000000, 40, 4] # Business -> Not Eligible
        ], columns=['Income', 'Age', 'Occupation_Code'])

        y_train = [1, 0, 1, 0, 1, 0, 0]

        # Train the model
        self.model.fit(X_train, y_train)
        self.is_trained = True
        print("Model initialized and trained on baseline fair constraints.")

    def select_beneficiaries(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Filters eligible citizens based on input data.

        :param data: A pandas DataFrame containing columns: ['Citizen_ID', 'Income', 'Age', 'Occupation_Code', 'Region']
        :return: A pandas DataFrame of eligible citizens
        """
        if not self.is_trained:
            raise Exception("Model is not trained yet.")

        required_cols = ['Income', 'Age', 'Occupation_Code']
        for col in required_cols:
            if col not in data.columns:
                raise ValueError(f"Missing required column: {col}")

        # Prepare features for prediction
        X_test = data[required_cols]

        # Predict eligibility
        predictions = self.model.predict(X_test)

        # Append predictions to the dataset
        result_df = data.copy()
        result_df['Is_Eligible'] = predictions

        # Filter and return only eligible citizens
        eligible_citizens = result_df[result_df['Is_Eligible'] == 1]

        return eligible_citizens

if __name__ == "__main__":
    # Test the module
    selector = BeneficiarySelector()

    # Sample input data
    test_data = pd.DataFrame({
        'Citizen_ID': ['C001', 'C002', 'C003', 'C004'],
        'Income': [150000, 700000, 280000, 900000],
        'Age': [42, 38, 29, 55],
        'Occupation_Code': [1, 1, 3, 4],
        'Region': ['North', 'South', 'East', 'West']
    })

    print("\nInput Data:")
    print(test_data)

    eligible = selector.select_beneficiaries(test_data)

    print("\nEligible Citizens:")
    print(eligible)
