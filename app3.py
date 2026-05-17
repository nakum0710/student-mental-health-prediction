import streamlit as st
import pandas as pd 
import joblib

model = joblib.load("student_mental_health_knn_model.pkl")
scaler = joblib.load("scaler.pkl")
expected_columns = joblib.load("columns.pkl")

# creating UI

st.title("Student Depression Prediction by M")
st.markdown("Enter following Student details:")

# getting input as original df

gender = st.selectbox("Gender", ['Female', 'Male'])
age = st.slider("Age", 18, 24, 20)
course = st.selectbox("Course", ['Engineering', 'Islamic education', 'BIT', 'Laws', 'Mathemathics', 'Nursing ', 'Biotechnology', 'Communication ', 
                                 'Diploma Nursing', 'BCS', 'Human Resources', 'Psychology', 'Banking Studies', 'Biomedical science', 'Accounting ', 
                                 'Marine science', 'Business Administration', 'Law', 'Human Sciences ', 'Radiography', 'psychology', 'IT', 'CTS', 
                                 'Irkhs', 'KENMS', 'ENM', 'KOE', 'KIRKHS', 'Usuluddin ', 'TAASL', 'Engine', 'ALA', 'koe', 'Kirkhs', 'BENL', 
                                 'Benl', 'engin', 'Econs', 'MHSC', 'Malcom', 'Kop', 'Pendidikan Islam ', 'Fiqh fatwa ', 'DIPLOMA TESL', 
                                 'Pendidikan islam', 'Koe', 'Fiqh', 'Islamic Education', 'Pendidikan Islam'])
year = st.selectbox("Current Year", ['1', '2', '3', '4'])
cgpamax = st.number_input("Maximum CGPA", 1.00, 6.00, 3.50)
cgpamin = st.number_input("Minimun CGPA", 0.00, 4.00, 2.50)
maritalstatus = st.selectbox("Marital Status (Married or Not?)", ['Yes', 'No'])
anxiety = st.selectbox("Does Student have Anxiety?", ['Yes', 'No'])
panic = st.selectbox("Does Student have Panic Attack?", ['Yes', 'No'])
treatment = st.selectbox("Does Student seek any Specialist for a Treatment?", ['Yes', 'No'])

#

if st.button("Predict"):
    raw_input = {
        'Age': age,
        'CurrentYear': year,
        'CGPAMin': cgpamin,
        'CGPAMax': cgpamax,
        'Gender_' + gender: 1,
        'Course_' + course: 1,
        'MaritalStatus_' + maritalstatus: 1,
        'Anxiety_' + anxiety: 1,
        'PanicAttack_' + panic: 1,
        'SpecialistTreatment_' + treatment: 1
    }

    input_df = pd.DataFrame([raw_input])

    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[expected_columns]

    scaled_input = scaler.transform(input_df)

    prediction = model.predict(scaled_input)[0]

    if prediction == 1 :
        st.error("‼️High Risk of Depression")
        st.write("Student maybe experiencing depression.")
    else:
        st.success("✅Low Risk of Depression")
        st.write("Student is less likely to experience depression.")

