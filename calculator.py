# -*- coding: utf-8 -*-
"""
@Time: 3/6/2026 2:03 PM
@Author: GU Linghao
@File: calculator.py
"""

import pandas as pd
from rdkit import Chem
from rdkit.Chem import AllChem
import catboost as cb


class Calculator:

    data = None
    dfa = None

    def __init__(self, data: pd.DataFrame):
        self.data = data
        self.dfa = self.get_input()

    def get_input(self):
        smiles = self.data['SMILES']
        self.data['mols'] = [Chem.MolFromSmiles(smile) for smile in smiles]

        # If the SMILES format is wrong, the entry would be ignored
        self.data.dropna(subset=['mols'], axis=0, how='any', inplace=True)

        fps = [AllChem.GetMACCSKeysFingerprint(mol) for mol in self.data['mols']]
        fps_list = [[int(x) for x in fp.ToBitString()] for fp in fps]
        self.data['MACCS'] = fps_list
        index = ["f_{0}".format(x) for x in range(167)]
        dfa = pd.DataFrame(self.data['MACCS'].to_list(), columns=index)

        # print(dfa)
        return dfa

    def predict(self, ox):
        X = self.dfa.copy()
        X_template = pd.read_csv(f"data/input_templates/template_{ox}.csv")
        X = X[X_template.columns]

        model = cb.CatBoostRegressor()
        model.load_model(f"models/model_{ox}.cbm")

        ret = model.predict(X)
        gas, aq = ret[:, 0], ret[:, 1]

        # Revert from Min-Max Scaler
        return self.rescale(ox, aq)

    minmax = {}
    minmax['OH'] = (10.68124124, 6.146128036)
    minmax['NO3'] = (9.903089987, 3.643452676)
    minmax['O3'] = (9.602060073, -2)

    def rescale(self, ox, aq):

        tmp = self.minmax[ox]
        a, b = tmp[0], tmp[1]
        return aq * (a - b) + b
