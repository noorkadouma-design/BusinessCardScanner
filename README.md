# 📇 Business Card Scanner

## Project Overview
Business Card Scanner is an OCR-based application developed using Python to automatically extract contact information from business card images.

The application uses Optical Character Recognition (OCR) to convert text in images into digital information, making contact data easier to read, organize, and store.

## ✨ Features
- Upload business card images (PNG, JPG, JPEG).
- Image preprocessing using OpenCV.
- Grayscale conversion and image resizing.
- Image thresholding using Otsu's method.
- Text extraction using Tesseract OCR.
- Automatic extraction of:
  - Name
  - Job Title
  - Company
  - Email Address
  - Phone Number
  - Website
- Display extracted information in a structured table.
- Export extracted information as a CSV file.

## 🛠️ Technologies Used
- Python
- Streamlit
- OpenCV
- Tesseract OCR
- Pytesseract
- Pandas
- NumPy

## ⚙️ How It Works
1. The user uploads a business card image.
2. OpenCV processes the image to improve text readability.
3. Tesseract OCR extracts text from the processed image.
4. Python regular expressions identify contact information.
5. The extracted information is displayed in a structured table.
6. Users can download the results as a CSV file.

## 🚀 Installation and Usage

1. Clone the repository:

```bash
git clone https://github.com/noorkadouma-design/BusinessCardScanner.git
```

2. Navigate to the project folder:

```bash
cd BusinessCardScanner
```

3. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

4. Install Tesseract OCR on your system.

5. Run the application:

```bash
streamlit run app.py
```

## 📂 Project Structure

```text
BusinessCardScanner/
│
├── app.py
├── requirements.txt
├── packages.txt
├── README.md
└── images/
```

## 🎯 Project Objective
The main objective of this project is to demonstrate how OCR and image processing techniques can automate business card data extraction and reduce manual data entry.

## 👩‍💻 Author
**Nurhan Kadouma**
<img width="1067" height="832" alt="image" src="https://github.com/user-attachments/assets/9ab51522-99ed-47fd-9ed6-b16ce064a8fb" />
<img width="937" height="682" alt="image" src="https://github.com/user-attachments/assets/bb70d2f3-2059-4c82-bc97-0d8e6df0784c" />
<img width="1032" height="832" alt="image" src="https://github.com/user-attachments/assets/e71edf3b-22a0-4806-b84d-14c8ec973722" />






\- Pandas

