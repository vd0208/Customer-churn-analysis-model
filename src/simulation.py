import pandas as pd
import numpy as np
import os
from faker import Faker


fake = Faker()
np.random.seed(42)
n_users = 2000

users = pd.DataFrame({
    'user_id': [f"ID_{i:04d}" for i in range(n_users)],
    'name': [fake.name() for _ in range(n_users)],
    'email': [fake.email() for _ in range(n_users)],
    'region': [fake.city() for _ in range(n_users)],
    'signup_date': [fake.date_between(start_date='-2y', end_date='today') for _ in range(n_users)],
    'contract': np.random.choice(['Monthly', 'Annual'], n_users, p=[0.6, 0.4]),
    'monthly_fee': np.random.choice([29, 59, 99], n_users),
    'tenure_months': np.random.randint(1, 24, n_users)
})


usage_data = []
for uid in users['user_id']:
    base = np.random.randint(10, 100)
    for m in [1, 2, 3]:
        is_monthly = users.loc[users['user_id']==uid, 'contract'].values[0] == 'Monthly'
        
        drop = 0.3 if (m == 3 and is_monthly and np.random.rand() > 0.7) else 1.0
        usage_data.append([uid, m, int(base * drop)])

usage = pd.DataFrame(usage_data, columns=['user_id', 'month', 'login_count'])


def logic(row):
    prob = 0.05
    if row['contract'] == 'Monthly': prob += 0.20
    return 1 if np.random.rand() < prob else 0

users['churned'] = users.apply(logic, axis=1)


os.makedirs('data/raw', exist_ok=True)
users.to_csv('data/raw/dim_customers.csv', index=False)
usage.to_csv('data/raw/fact_engagement.csv', index=False)

print(f" Simulation Complete. Sample User: {users['name'].iloc[0]} from {users['region'].iloc[0]}")