import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ About")

st.markdown("""
# Premier League Analytics Pro

### Data Coverage

Premier League Seasons 2000/01 – 2025/26

---

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- SQLite
- Scikit-Learn

---

## Features

- Home Dashboard
- Team Analytics
- Match Explorer
- League Insights
- Match Prediction

---

## Machine Learning

Random Forest Classifier for predicting:

- Home Win
- Draw
- Away Win

---

## Dataset

Premier League Match Data
2000/01 – 2025/26

---

## Author

Charuka
""")