def general_info(df):  #Function for overview of data
    print("-"*30)
    print("OVERVIEW OF DATA FRAME")
    print("-"*30)
    print(f"{'Shape':<15} = {df.shape}")
    print(f"{'Total rows':<15} = {df.shape[0]}")
    print(f"{'Total columns':<15} = {df.shape[1]}")
    print(f"{'Size':<15} = {df.size}")

def Tnull(df):              # Function for missing values
    print("-"*32)
    print("OVERVIEW OF MISSING VALUES")
    print("-"*32)
    print(f"{'T-Nulls in df':<19} = {df.isna().sum().sum()}")
    print("-"*5)
    print(f"{'T-Duplicates in df':<19} = {df.duplicated().sum()}")
    print("-"*5)
    print(f"{'T-Nulls per column':<19} = \n\n{df.isna().sum()}")
    print("-"*29)

def column_analysis(df, col):   # Function for column analysis
    print("\n" + "-" * 60)
    print(f"📊 COLUMN ANALYSIS: {col}")
    print("-" * 60)

    print("\n🔹 Unique Values:")
    print(df[col].dropna().unique())

    print("\n🔹 Total Unique Count:")
    print(df[col].nunique())

    print("\n🔹 Value Counts:")
    print(df[col].value_counts(dropna=False))

    print("-" * 60)

def show_dtypes(df):
    print("\nCOLUMN DATA TYPES")
    print("-" * 40)
    print(df.dtypes)
    print("-" * 40)

def numeric_columns(df):
    return df.select_dtypes(include="number").columns.tolist()

def categorical_columns(df):
    return df.select_dtypes(include="object").columns.tolist()


# df[df.duplicated(keep=False)] This returns ALL duplicate rows, including the first occurrence