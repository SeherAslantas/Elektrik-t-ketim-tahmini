

import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# Modeli yükle
model = joblib.load('electricity_sarima_model.pkl')

# Model indeksini düzelt
model.model._index = pd.RangeIndex(start=0, stop=model.nobs)
model.model._index_type = "integer"
model.model._index_freq = None

st.set_page_config(
    page_title="Electricity Consumption Prediction",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Electricity Consumption Prediction")
st.write("SARIMA modeli ile gelecekteki elektrik tüketimini tahmin edin.")

st.divider()

st.subheader("Forecast Settings")

days = st.slider(
    "Kaç günlük tahmin yapmak istiyorsunuz?",
    min_value=7,
    max_value=90,
    value=30
)

if st.button("Predict Electricity Consumption"):

    predictions = model.forecast(steps=days)

    last_date = pd.Timestamp("2010-11-26")

    future_dates = pd.date_range(
        start=last_date + pd.Timedelta(days=1),
        periods=days,
        freq="D"
    )

    result_df = pd.DataFrame({
        "Date": future_dates,
        "Predicted Consumption": predictions.values
    })

    st.subheader("Prediction Results")

    st.metric(
        "Average Predicted Consumption",
        f"{result_df['Predicted Consumption'].mean():,.2f}"
    )

    st.dataframe(result_df, use_container_width=True)

    fig = px.line(
        result_df,
        x="Date",
        y="Predicted Consumption",
        title="Future Electricity Consumption Forecast"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.success("Prediction completed successfully!")

    st.subheader("Prediction Results")

    st.metric(
        "Average Predicted Consumption",
        f"{result_df['Predicted Consumption'].mean():,.2f}"
    )

    st.dataframe(result_df, use_container_width=True)

    fig = px.line(
        result_df,
        x="Date",
        y="Predicted Consumption",
        title="Future Electricity Consumption Forecast"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.success("Prediction completed successfully!")

