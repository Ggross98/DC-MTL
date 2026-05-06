# -*- coding: utf-8 -*-
"""
@Time: 5/6/2026 3:30 PM
@Author: GU Linghao
@File: example.py
@Description: An example for using DC-MTL model
"""

import pandas as pd
import calculator

df = pd.DataFrame()
df['SMILES'] = ['C', 'CC', 'CCC', 'CCCC']

c = calculator.Calculator(df)
ret = pd.DataFrame()
ret['aq_OH'] = c.predict('OH')
print(ret)