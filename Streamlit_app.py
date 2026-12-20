import pandas as pd
import streamlit as st

st.title('Анализ результатов инференса')
file = st.file_uploader('Загрузите CSV с предсказаниями', type=['csv'])
if file is not None:
    df = pd.read_csv(file)
    st.write(f'Количество предсказаний: {len(df)}')
    pred_col = 'prediction' if 'prediction' in df.columns else df.columns[-1]
    st.write(f'Столбец предсказаний: {pred_col}')
    st.subheader('Статистики')
    st.dataframe(df[pred_col].describe().to_frame().T)
    st.subheader('Распределение предсказаний')
    st.bar_chart(df[pred_col].round(-1).value_counts().sort_index())
    if 'sample' in df.columns:
        st.subheader('Сравнение выборок')
        stats = df.groupby('sample')[pred_col].agg(['mean', 'median'])
        st.dataframe(stats)
        st.bar_chart(stats)