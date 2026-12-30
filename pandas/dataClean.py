import pandas as pd

#reading the dataframe
messy_df = pd.read_csv("messy_dataset/employees_messy.csv", index_col="employee_id")
clean_df = pd.read_csv("clean_dataset/employees_clean.csv", index_col="employee_id")

#dropping duplicates and sorting based on index
messy_df = messy_df.drop_duplicates()
messy_df = messy_df.dropna()
messy_df = messy_df.sort_index()

clean_df = clean_df.loc[messy_df.index]

#cleaning the name series
messy_df["name"] = messy_df["name"].str.strip()

#assigning age for empty Age series
messy_df["age"] = messy_df["age"].fillna(24)
messy_df = messy_df[messy_df["age"].between(18,65)]

#cleaning the department series except HR
messy_df["department"] = messy_df["department"].str.strip().str.capitalize().replace({"Hr": "HR"})

#cleaning salary_usd series by removing dollar and comma
messy_df["salary_usd"] = messy_df["salary_usd"].str.replace({"$": "", ",": ""})
messy_df["salary_usd"] = pd.to_numeric(messy_df["salary_usd"])

#cleaning the joining date series
messy_df["join_date"] = pd.to_datetime(messy_df["join_date"].astype(str).str.strip(), format="mixed")

#cleaning the remote series
messy_df["remote"] = messy_df["remote"].replace({"Y": "Yes", "N": "No"})

#updating the clean dataframe to match the empty drops to check whether the cleaning was correct
clean_df = clean_df.loc[messy_df.index]

differences = clean_df.compare(messy_df)
print(differences)
#output 
# Empty DataFrame
# Columns: []
# Index: []

#73 rows and 10 columns, 27 rows were dropped because of empty or invalid values
print(messy_df)


