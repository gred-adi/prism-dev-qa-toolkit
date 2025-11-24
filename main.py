import streamlit as st
from app_ui import render_sidebar

st.set_page_config(page_title="ws2-tools", page_icon="🧰", layout="wide")

render_sidebar()

st.header("Home")
st.write("Welcome to ws2-tools! Use the navigation on the left to open pages. This is the Home screen.")

st.header("Model Development", divider="blue")
model_dev_description = '''
These functions can be used for the preprocessing of the data to be used for the model. Let's go through them.
'''
st.markdown(model_dev_description)

st.subheader("Data Cleaning")
data_cleaning_description = '''
Data Cleaning is used to clean the data by removing data based off numerical or datetime based filters. The saved dataset with be saved as **CLEANED** and can be used for Split Holdout Dataset or Train Validation Split.

This will require the dataset and project_points.csv. If project_points.csv is not in the config folder of your model directory, it can be copied into a csv from the Project Points from the PRiSM Client.
'''
st.markdown(data_cleaning_description)

st.subheader("Split Holdout Dataset")
split_holdout_description = '''
Split Holdout Dataset is used to split the dataset into a cleaned set with outliers and a holdout dataset.

The original raw file and the cleaned raw file are required to generate these datasets.

The holdout split will be based on either a percentage of the dataset, or a specified date.
'''
st.markdown(split_holdout_description)

st.subheader("Outlier Removal")
outlier_removal_description = '''
This service is currently unavailable.
'''
st.markdown(outlier_removal_description)

st.subheader("Train Validation Split")
train_validation_description = '''
Train Validation Split splits the dataset into a training set, a validation set with outliers, and a validation set without outliers.

This will require the cleaned dataset with outliers, the cleaned dataset without outliers, project_points.csv, and fault_detection.csv.

If project_points.csv is not in the config folder of your model directory, it can be copied into a csv from the Project Points in the AVEVA PRiSM Client.

If fault_detection.csv is not in the config folder of your model directory, it can be copied into a csv from the Fault Diagnostics in the AVEVA PRiSM Client.
'''
st.markdown(train_validation_description)

st.header("Model Validation", divider="red")
model_val_description = '''
These functions can be used for the validation of a model.
'''
st.markdown(model_val_description)

st.subheader("Calculate Accuracy")
calculate_accuracy_description = '''
Calculate Accuracy calculates the relative deviation and accuracy of the metrics used for fault diagnostics.

This will require the relative deviation data (model_name).dat and fault_detection.csv.

The relative deviation data can be found in the relative_deviation folder in the model directory. If it is not there, it can be obtained from the Relative Deviation plot in the AVEVA PRiSM Client.

If fault_detection.csv is not in the config folder of your model directory, it can be copied into a csv from the Fault Diagnostics in the AVEVA PRiSM Client.
'''
st.markdown(calculate_accuracy_description)

st.subheader("Model QA")
model_qa_description = '''
Generates QA reports of all models in the utility directory (e.g. BOP, Boiler)

Please ensure that all folders in the model directories are complete, which includes all the csv datasets, the config files, and the OMR files.
'''
st.markdown(model_qa_description)