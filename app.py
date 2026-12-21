
import streamlit as st
import cv2
import pytesseract
import pandas as pd
import numpy as np
import re

# Tesseract path
import shutil

tesseract_path = shutil.which("tesseract")

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path
st.set_page_config(
    page_title="Business Card Scanner",
    page_icon="📇",
    layout="centered"
)

st.title("📇 Business Card Scanner")
st.write("Upload a business card image to extract contact information.")

def extract_business_info(ocr_text):

    emails = re.findall(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
        ocr_text
    )

    phones = re.findall(
        r'\+?\d[\d\s().-]{7,}\d',
        ocr_text
    )

    websites = re.findall(
        r'(?:https?://)?(?:www\.)[\w.-]+\.[a-zA-Z]{2,}',
        ocr_text,
        re.IGNORECASE
    )

    lines = [
        line.strip()
        for line in ocr_text.splitlines()
        if line.strip()
    ]

    clean_lines = []

    for line in lines:
        line = re.sub(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}', '', line)
        line = re.sub(r'\+?\d[\d\s().-]{7,}\d', '', line)
        line = re.sub(r'(?:https?://)?(?:www\.)[\w.-]+\.[a-zA-Z]{2,}', '', line)
        line = re.sub(r'[^a-zA-Z ]', ' ', line)

        line = ' '.join(
            word for word in line.split()
            if len(word) > 1
        )

        if line:
            clean_lines.append(line)

    job_pattern = (
        r'\b(?:(?:senior|junior|lead|principal)\s+)*'
        r'(?:(?:software|data|AI|machine learning)\s+)*'
        r'(?:engineer|developer|scientist|manager|designer|analyst)\b'
    )

    job_title = "Needs review"

    for line in clean_lines:
        match = re.search(job_pattern, line, re.IGNORECASE)

        if match:
            job_title = match.group().strip()
            break

    name = next(
        (
            line for line in clean_lines
            if len(line.split()) == 2
            and line != job_title
        ),
        "Needs review"
    )

    company = "Needs review"

    if websites:
        domain = websites[0].lower()
        domain = re.sub(r'^https?://', '', domain)
        domain = re.sub(r'^www\.', '', domain)
        company = domain.split('.')[0].title()

    return {
        "Name": name,
        "Job Title": job_title,
        "Company": company,
        "Email": emails[0] if emails else "Not found",
        "Phone": phones[0] if phones else "Not found",
        "Website": websites[0] if websites else "Not found"
    }


uploaded_file = st.file_uploader(
    "Upload Business Card",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    file_bytes = np.frombuffer(
        uploaded_file.getvalue(),
        np.uint8
    )

    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    if image is None:
        st.error("Could not read the uploaded image.")

    else:
        st.image(
            cv2.cvtColor(image, cv2.COLOR_BGR2RGB),
            caption="Uploaded Business Card",
            use_container_width=True
        )

        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        resized = cv2.resize(
            gray,
            None,
            fx=2,
            fy=2,
            interpolation=cv2.INTER_CUBIC
        )

        _, thresh = cv2.threshold(
            resized,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )

        st.subheader("Processed Image")

        st.image(
            thresh,
            caption="Grayscale + Thresholding",
            use_container_width=True
        )

        if st.button("Extract Information"):

            with st.spinner("Processing Business Card..."):

                final_text = pytesseract.image_to_string(
                    thresh,
                    config="--oem 3 --psm 6"
                )

                result = extract_business_info(final_text)

                df = pd.DataFrame([result])

            st.success("Information extracted successfully!")

            st.subheader("Extracted Text")
            st.text(final_text)

            st.subheader("Business Card Information")
            st.dataframe(df, use_container_width=True)

            st.download_button(
                label="Download CSV",
                data=df.to_csv(index=False).encode("utf-8-sig"),
                file_name="business_card_data.csv",
                mime="text/csv"
            )
