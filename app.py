import streamlit as st
import pickle

st.title("Spam Message Detector")

model = pickle.load(open('spam_model.pkl','rb'))
cv = pickle.load(open('vectorizer.pkl','rb'))

msg = st.text_area("Enter your message")

if st.button("Predict"):
    if msg.strip() != "":
        data = cv.transform([msg])
        result = model.predict(data)

        if result[0] == 1:
            st.error("Spam Message")
        else:
            st.success("Not Spam")
    else:
        st.warning("Enter message")