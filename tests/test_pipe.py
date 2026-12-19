import pickle
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
chisl_priznaki = ['latitude', 'longitude']
cat_priznaki = ['neighbourhood_cleansed']
# моковый датасет
def mok_data():
    return pd.DataFrame({
        'latitude': [1, 2, 3, 4, 4, 5],
        'longitude': [4, 5, 3, 4, 1, 2.1],
        'neighbourhood_cleansed': ['S', 'N', 'C', 'V', 'S', 'H'],
        'price': [10, 100, 30, 459, 47, 234],
    })
# собрали пайплайн из ДЗ 1
def make_pipeline():
    cat_transformer = Pipeline(steps=[
        ('onehot', OneHotEncoder(handle_unknown='ignore')),
    ])
    chisl_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='median')),
    ])
    preprocessor = ColumnTransformer(transformers=[
        ('chisl', chisl_transformer, chisl_priznaki),
        ('cat', cat_transformer, cat_priznaki),
    ])
    return Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('random_forest', RandomForestRegressor(
            n_estimators=10,
            random_state=42,
        )),
    ])
#проверка повторов
def test_pipeline_pred_count():
    df = mok_data()
    X = df.drop(columns=['price'])
    y = df['price']
    pipe = make_pipeline()
    pipe.fit(X, y)
    preds = pipe.predict(X)
    assert len(preds) == len(X)
# проверка преобразования и работы с пропусками
def test_pipeline_transformations():
    df = mok_data()
    df['latitude'] = [None, 2, 3, 4, 4, 5]
    df['neighbourhood_cleansed'] = ['S', None, 'C', 'V', 'S', 'H']
    X = df.drop(columns=['price'])
    y = df['price']
    pipe = make_pipeline()
    pipe.fit(X, y)
    preds = pipe.predict(X)
    assert len(preds) == len(X)
# проверка загрузки сохранения
def test_pipeline_save_load():
    df = mok_data()
    X = df.drop(columns=['price'])
    y = df['price']
    pipe = make_pipeline()
    pipe.fit(X, y)
    preds_before = pipe.predict(X)
    data = pickle.dumps(pipe)
    load = pickle.loads(data)
    preds_after = load.predict(X)
    assert list(preds_before) == list(preds_after)