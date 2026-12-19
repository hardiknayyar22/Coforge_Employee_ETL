from config.logging_config import logger

def explore_data(df,dataset_name):
    logger.info(f"Exploring datset:{dataset_name}")

    print("\nDataset:",dataset_name)

    print("\nTop 5 records:")
    print(df.head())

    print("\nLast 5 records:")
    print(df.tail())

    rows, columns = df.shape
    print(f"\nRows: {rows}, Columns: {columns}")

    print("\nDataFrame info:")
    df.info()

    print("\nDescriptive statistics:")
    print(df.describe(include="all"))

    print("\nColumn data types:")
    print(df.dtypes)

    print("\nMissing values per column:")
    print(df.isnull().sum())

    print(f"\nDuplicate rows: {df.duplicated()}")

    for column in df.columns:
        print(f"\nUnique  values:{column}")
        print(df[column].unique())

    print("\n Unique Value count:")
    print(df.nunique())
