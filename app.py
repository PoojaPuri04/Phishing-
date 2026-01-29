import streamlit as st
import machine_learning as ml
import feature_extraction as fe
from bs4 import BeautifulSoup
import requests as re
import matplotlib.pyplot as plt


st.title("Welcome to the Phishing Detection Application")

st.write(
    "This application showcases an **ML-based project** designed to detect phishing websites. "
    "Unlike many traditional approaches, it relies solely on **content-based features** extracted from the website's HTML, "
    "without depending on the URL. "
    "For more information about the methodology, dataset, and feature engineering, click on *'See The Details'*. "
)

with st.expander("PROJECT DETAILS"):
    st.subheader("Approach")
    st.write(
        "This study employs a **supervised machine learning framework** to classify websites as either phishing or legitimate. "
        "The approach is content-centric, emphasizing structural and semantic analysis of the websites' HTML components. "
        "Model development and evaluation were carried out using the **scikit-learn** library."
    )
    st.write(
        "A custom dataset was constructed to support this research. Feature engineering incorporated both attributes identified in "
        "existing literature and novel features derived through manual inspection of phishing webpages. "
        "The **requests** library was utilized for data acquisition, while **BeautifulSoup** was employed to parse and systematically "
        "extract discriminative features from raw HTML documents."
    )

    st.subheader("Dataset")
    st.write(
             "The dataset for this project was compiled from two primary sources: **PhishTank** (_phishtank.org_) and **Tranco** (_tranco-list.eu_)."
            )
    st.write(
             "In total, the dataset contains **4,041 websites**, comprising **1,142 legitimate** entries and **2,899 phishing** entries."
            )
    st.write("The dataset was curated in **August 2025**.")

    

    # ----- FOR THE PIE CHART ----- #
    labels = 'phishing', 'legitimate'
    phishing_rate = int(ml.phishing_df.shape[0] / (ml.phishing_df.shape[0] + ml.legitimate_df.shape[0]) * 100)
    legitimate_rate = 100 - phishing_rate
    sizes = [phishing_rate, legitimate_rate]
    explode = (0.1, 0)
    fig, ax = plt.subplots()
    ax.pie(sizes, explode=explode, labels=labels, shadow=True, startangle=90, autopct='%1.1f%%')
    ax.axis('equal')
    st.pyplot(fig)
    # ----- !!!!! ----- #

    st.write('Features + URL + Label ==> Dataframe')
    st.markdown('label is 1 for phishing, 0 for legitimate')
    number = st.slider("Select row number to display", 0, 100)
    st.dataframe(ml.legitimate_df.head(number))

    @st.cache
    def convert_df(df):
        # IMPORTANT: Cache the conversion to prevent computation on every rerun
        return df.to_csv().encode('utf-8')

    csv = convert_df(ml.df)

    st.download_button(
        label="Download data as CSV",
        data=csv,
        file_name='phishing_legitimate_structured_data.csv',
        mime='text/csv',
    )

    st.subheader("Features")
    st.write(
    "The project focuses exclusively on **content-based features**, avoiding common URL-based indicators "
    "such as URL length or special characters. Most features were extracted from the parsed HTML using "
    "the `find_all()` method of the **BeautifulSoup** library."
    )

    st.subheader("Results")
    st.write(
    "Seven different **scikit-learn classifiers** were evaluated using **k-fold cross-validation**. "
    "For each model, the **confusion matrix** was generated, followed by calculation of key performance metrics "
    "including **accuracy, precision, and recall**. "
    "A comparative summary of the models is presented in the table below:"
    )
    st.table(ml.df_results)
    st.write('NB --> Gaussian Naive Bayes')
    st.write('SVM --> Support Vector Machine')
    st.write('DT --> Decision Tree')
    st.write('RF --> Random Forest')
    st.write('AB --> AdaBoost')
    st.write('NN --> Neural Network')
    st.write('KN --> K-Neighbours')

with st.expander('EXAMPLE PHISHING URLs:'):
    st.write('_https://rtyu38.godaddysites.com/_')
    st.write('_https://karafuru.invite-mint.com/_')
    st.write('_https://defi-ned.top/h5/#/_')
    st.caption('REMEMBER, PHISHING WEB PAGES HAVE SHORT LIFECYCLE! SO, THE EXAMPLES SHOULD BE UPDATED!')

choice = st.selectbox("Please select your machine learning model",
                [
                    'Gaussian Naive Bayes', 'Support Vector Machine', 'Decision Tree', 'Random Forest',
                    'AdaBoost', 'Neural Network', 'K-Neighbours'
                ]
                )

model = ml.nb_model

if choice == 'Gaussian Naive Bayes':
    model = ml.nb_model
    st.write('GNB model is selected!')
elif choice == 'Support Vector Machine':
    model = ml.svm_model
    st.write('SVM model is selected!')
elif choice == 'Decision Tree':
    model = ml.dt_model
    st.write('DT model is selected!')
elif choice == 'Random Forest':
    model = ml.rf_model
    st.write('RF model is selected!')
elif choice == 'AdaBoost':
    model = ml.ab_model
    st.write('AB model is selected!')
elif choice == 'Neural Network':
    model = ml.nn_model
    st.write('NN model is selected!')
else:
    model = ml.kn_model
    st.write('KN model is selected!')


url = st.text_input('Enter the URL')
# check the url is valid or not
if st.button('Check!'):
    try:
        response = re.get(url, verify=False, timeout=4)
        if response.status_code != 200:
            print(". HTTP connection was not successful for the URL: ", url)
        else:
            soup = BeautifulSoup(response.content, "html.parser")
            vector = [fe.create_vector(soup)]  # it should be 2d array, so I added []
            result = model.predict(vector)
            if result[0] == 0:
                st.success("This web page seems a legitimate!")
                st.balloons()
            else:
                st.warning("Attention! This web page is a potential PHISHING!")
                st.snow()

    except re.exceptions.RequestException as e:
        print("--> ", e)