# DC-MTL
A multi-task learning framework for prediction of VOCs oxidation rate constants
![Table of contents](images/toc.png)
## Introduction
Data completion - multi-task learning (DC-MTL) is a predictive framework toward VOCs oxidation rate constants in the atmospheric aqueous phase (kaq). It is possible to make predictions for oxidation initiated by hydroxyl radical (OH), nitrate radical (NO3), and ozone (O3). 
## Usage
* Enter the reactants' molecular structures in SMILES format:
  ```
  df = pd.DataFrame()
  df['SMILES'] = ['C', 'CC', 'CCC', 'CCCC']
  ```
* Do calculation:
  ```
  c = calculator.Calculator(df)
  ret = pd.DataFrame()
  ret['aq_OH'] = c.predict('OH') # OH, NO3, and O3 are supported
  ```
## Citation

> Gu, L., and Chen, Z.: Predicting reaction rate constants of organic compounds with oxidants in the atmospheric aqueous-phase through multi-task learning, Atmospheric Environment, 2024, 337, No. 120775.

