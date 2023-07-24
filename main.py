import streamlit as st
import pandas as pd
import plotly.express as px

def main():
	st.title('Data Whirlwind')
	st.sidebar.header('Settings')
	uploaded_file = st.sidebar.file_uploader('Upload a CSV file', type=['csv'])
	if uploaded_file is not None:
		data = pd.read_csv(uploaded_file)
		st.write(data.head())
		fig = px.scatter(data, x='column1', y='column2')
		st.plotly_chart(fig)

if __name__ == '__main__':
	main()