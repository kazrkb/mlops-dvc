import pandas as pd
import os

# Step 1: initial rows
rows = [
    {'Name': 'Alice', 'Age': 34, 'City': 'NY'},
    {'Name': 'Tom', 'Age': 23, 'City': 'LAS'},
    {'Name': 'Bob', 'Age': 56, 'City': 'MAN'}
]

# Step 2: new row (separate step, like your original code)
new_row = {
    'Name': 'Kasem', 'Age': 20, 'City': 'Citadell'
}

#another row 
new_row1 = {'Name':'Rohan', 'Age': 16, 'City':'LAX'}

# Step 3: add new row (FAST way)
rows.append(new_row)
rows.append(new_row1)

# Step 4: create DataFrame once
df = pd.DataFrame(rows)

# Step 5: save to CSV
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

file_path = os.path.join(data_dir, 'data.csv')
df.to_csv(file_path, index=False)

print(f"CSV file saved to {file_path}")