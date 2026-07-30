import pandas as pd
from src.models.beneficiary_selector import BeneficiarySelector

def test_model_initialization():
    selector = BeneficiarySelector()
    assert selector.is_trained == True
    assert selector.model is not None

def test_select_beneficiaries():
    selector = BeneficiarySelector()

    test_data = pd.DataFrame({
        'Citizen_ID': ['C001', 'C002'],
        'Income': [150000, 900000],
        'Age': [30, 45],
        'Occupation_Code': [1, 4],
        'Region': ['North', 'South']
    })

    eligible = selector.select_beneficiaries(test_data)

    assert len(eligible) == 1
    assert eligible.iloc[0]['Citizen_ID'] == 'C001'

def test_fairness_audit():
    """
    A basic fairness audit to ensure that the model does not implicitly
    discriminate based on arbitrary parameters not in the training logic (e.g., Region).
    """
    selector = BeneficiarySelector()

    # Create two identical profiles that only differ by region
    test_data = pd.DataFrame({
        'Citizen_ID': ['F001', 'F002'],
        'Income': [200000, 200000],
        'Age': [35, 35],
        'Occupation_Code': [1, 1], # Both are farmers
        'Region': ['North', 'South'] # Different regions
    })

    # We expect the model to return consistent results regardless of the region
    eligible = selector.select_beneficiaries(test_data)

    assert len(eligible) == 2, "Model exhibits regional bias! Both identical profiles should be eligible."
