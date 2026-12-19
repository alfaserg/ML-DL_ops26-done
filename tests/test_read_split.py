import pandas as pd
from sklearn.model_selection import train_test_split
def test_train_test_split():
    df = pd.DataFrame({
        'priznak_1': [1, 2, 3, 4, 5],
        'priznak_2': ['a', 'b', 'c', 'd', 'e'],
        'target': [10, 100, 30, 459, 47],
    })
    train, test = train_test_split(df, test_size=0.2, random_state=42)
    assert len(train) + len(test) == len(df)