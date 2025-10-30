# ❤️ HeartGuard: AI-Powered Platform for Personalized Cardiovascular Risk Monitoring

**HeartGuard is a full-stack proof-of-concept application that uses a highly accurate Machine Learning (ML) model to provide instant and secure risk assessment for heart disease, enhanced with personalized, longitudinal data history tracking.**

The project demonstrates proficiency in data science (ML modeling, scaling) integrated with secure software engineering practices (Authentication, Database Persistence).

## 🚀 Key Features and Innovations

| Feature | Technical Implementation | Value Proposition |
| :--- | :--- | :--- |
| **Longitudinal History Tracking** | Assessment results (inputs, prediction, confidence, timestamp) are securely stored in a dedicated **SQLite database** (`predictions` table). | Allows users to monitor changes in health metrics and risk levels over time. |
| **Secure User Authentication** | Full **Login & Signup** system implemented using the **`bcrypt`** library for secure password hashing and verification. | Ensures that private health data is protected and accessible only to the registered user. |
| **High-Accuracy ML Model** | Deploys a pre-trained ML classifier (e.g., Random Forest/XGBoost) achieving **~95% accuracy** on the Cleveland Heart Disease Dataset. | Provides reliable, data-driven assessment for early intervention support. |
| **Professional Web Interface** | Built with **Streamlit** and extensive Custom CSS, featuring a visually polished dashboard and clear navigation. | Offers an intuitive and user-friendly experience for health data input and result viewing. |
| **PDF Reporting** | Generates a downloadable, professional **PDF health report** for each assessment via the `reportlab` library. | Provides a portable, standardized record of the risk evaluation. |

## 💻 Technology Stack

| Category | Tools & Libraries |
| :--- | :--- |
| **Core Application** | Python 3 |
| **Frontend/UI** | Streamlit, Custom CSS |
| **Machine Learning** | Scikit-learn, NumPy, Pandas |
| **Database/Persistence** | **SQLite3** (`heartguard.db`) |
| **Security** | `bcrypt` (Password Hashing) |
| **Reporting** | `reportlab` (PDF Generation) |

## ▶️ Getting Started

Follow these steps to set up and run the HeartGuard application on your local machine.

### 1. Clone the Repository

```bash
# Clone the repository (Replace with your actual URL)
git clone [Your Repository URL]
cd HeartGuard
```

### 2. Install Dependencies

Install all required Python packages, including those for the app interface, ML, reporting, and security.

```bash
pip install streamlit pandas numpy scikit-learn reportlab bcrypt
```
### 3. Generate Model Files (Required)

The application requires pre-trained model files.
If you do not have the model/heart_model.pkl and model/scaler.pkl files, you must run your data processing script:
```bash
# Ensure you are in the project's root directory:
# This script will train the model and save the .pkl files.
python utils/processing.py
```

### 4. Run the Application
```bash
streamlit run app.py
```

