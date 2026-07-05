import pandas as pd

df = pd.read_csv('csv_input.csv')

print(df)
print(type(df))

print("-"*20)

print(df.head(10))

print("-"*20)
name_list = df['Name'].tolist()

for name in name_list:
    print(name)

print("-"*20)

dt = df.to_dict(orient='records')
print(dt)