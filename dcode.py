import pandas as pd
import os

#create a simple dataframe with the column names
data = {
    'Name': ['Alice', 'Tom', 'Bob'],
    'Age': [34,23,56],
    'City': ['NY','LAS','MAN']
}

df = pd.DataFrame(data)
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)
file_path = os.path.join(data_dir, 'data.csv')
df.to_csv(file_path, index=False)
print(f"CSV file saved to {file_path}")