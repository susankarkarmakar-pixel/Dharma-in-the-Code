import pandas as pd
import numpy as np
import random
import os

def generate_mock_data(num_rows=100, output_dir="data"):
    # Ensure the output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Pre-defined mock domains
    regions = ['North', 'South', 'East', 'West', 'Central', 'North-East']

    # Occupation codes matching the model's logic
    # 1: Farmer, 2: Unemployed, 3: Salaried, 4: Business
    occupation_codes = [1, 2, 3, 4]

    data = []

    for i in range(1, num_rows + 1):
        citizen_id = f"C{i:04d}"
        age = random.randint(18, 80)

        # Adjust income ranges based on occupation for slightly realistic data
        occ_code = random.choice(occupation_codes)
        if occ_code == 1: # Farmer
            income = random.randint(50000, 1000000)
        elif occ_code == 2: # Unemployed
            income = random.randint(0, 150000)
        elif occ_code == 3: # Salaried
            income = random.randint(150000, 2000000)
        else: # Business
            income = random.randint(300000, 5000000)

        region = random.choice(regions)
        dependents = random.randint(0, 5)

        data.append({
            "Citizen_ID": citizen_id,
            "Age": age,
            "Annual_Income_INR": income,
            "Occupation_Code": occ_code,
            "Region": region,
            "Number_of_Dependents": dependents
        })

    df = pd.DataFrame(data)

    output_path = os.path.join(output_dir, "mock_citizen_data.csv")
    df.to_csv(output_path, index=False)
    print(f"Successfully generated {num_rows} mock records at {output_path}")

    return df

if __name__ == "__main__":
    # Generate the mock data in the current directory if run directly
    generate_mock_data(output_dir=".")
