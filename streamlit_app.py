import streamlit as st

# Initialize connection.
conn = st.connection("postgresql", type="sql")

# Perform query.
df = conn.query('SELECT * FROM blog;', ttl="10m")
st.line_chart(df, x_label ='날짜', y_label ='정도', x='pub_date', y=["skin", "sleep"], color=["#FF0000", "#0000FF"],)

