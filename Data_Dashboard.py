import streamlit as st
import pandas as pd
import plotly.express as px

# Create a sample DataFrame
data = pd.DataFrame({
    'Category': ['A', 'B', 'C', 'D'],
    'Values': [10, 23, 45, 15]
})

# Title
st.title("Simple Data Dashboard")

# Write text and display DataFrame
st.write("Here’s the sample data:")
st.dataframe(data)

# Create a bar plot using Plotly
fig = px.bar(data, x='Category', y='Values', title='Category Values', labels={'Category':'Category', 'Values':'Values'})

# Display the plot in Streamlit
st.plotly_chart(fig)

