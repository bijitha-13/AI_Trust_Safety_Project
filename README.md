# AI-Powered Trust & Safety Enforcement Intelligence Platform

## 1.Project Overview

This project focuses on identifying and analysing potentially unsafe content using machine learning.

I built this project to understand how machine learning can support Trust & Safety teams in detecting suspicious online comments and prioritising them for investigation.

The system analyses text and classifies it into four categories: Normal, Scam, Spam and Harmful. It also calculates a risk score and assigns a risk level to each comment.

To make the results easier to review, I integrated the machine learning model with a FastAPI backend, a Streamlit dashboard and an SQLite database. This allows investigation cases to be stored, reviewed, updated and documented with analyst notes.

## 2.Badges, Live Demo & Screenshots

## Project Badges

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-scikit--learn-orange)
![FastAPI](https://img.shields.io/badge/API-FastAPI-green)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![GitHub](https://img.shields.io/badge/Version%20Control-GitHub-black)

### Live Demo

The application currently runs locally.

- FastAPI API: http://127.0.0.1:8000
- API Documentation: http://127.0.0.1:8000/docs
- Streamlit Dashboard: http://localhost:8501

### Application Screenshots

## Project Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard_overview.png)

### Risk Level Distribution
![Risk Analysis](screenshots/risk_analysis.png)

### Live Comment Analysis
![Live Comment Analysis](screenshots/live_comment_analysis.png)

### Investigation Management
![Investigation Management](screenshots/investigation_management.png)

### FastAPI Documentation
![API Documentation](screenshots/api_documentation.png)

## 3. Technologies Used

| Technology       | Purpose                                  |
|------------------|------------------------------------------|
| Python           | Main programming language               |
| Pandas and NumPy | Data processing and numerical analysis  |
| NLTK             | Natural Language Processing              |
| TF-IDF           | Text feature extraction                  |
| Scikit-learn     | Machine learning and model training      |
| Isolation Forest | Anomaly detection                        |
| FastAPI          | Backend API development                  |
| Streamlit        | Interactive dashboard development        |
| Plotly           | Data visualisation                       |
| SQLite           | Investigation case storage               |
| Pytest           | Unit and integration testing             |
| Swagger UI       | API testing and documentation            |

## 4.Key Features

Comment Classification     - Classifies comments into Normal, Scam, Spam and Harmful categories.
Risk Scoring               - Assigns a numerical risk score and a risk level to each analysed comment.
Anomaly Detection          - Uses Isolation Forest to identify unusual patterns in the data.
Investigation Dashboard    - Displays analysis results, risk summaries and investigation records.
REST API                   - Provides comment analysis through FastAPI.
Case Management            - Stores investigation cases in SQLite and supports status updates.
Analyst Notes              - Allows investigation notes to be added and retrieved for individual cases.
Model Evaluation           - Measures model performance using accuracy, precision, recall and F1 score.
Testing                    -  Includes unit tests, integration checks, performance testing and API input validation.

## 5.System Architecture

The application follows a simple workflow. A comment is processed by the machine learning pipeline, classified into a category and assigned a risk score.

The FastAPI backend handles comment analysis and investigation-related operations. SQLite stores investigation records and analyst notes, while the Streamlit dashboard provides an interface to view results and manage cases.

### Workflow

1. Input: A user submits a comment for analysis.
2. Text Processing: The text is converted into numerical features using the TF-IDF vectorizer.
3. Classification: The trained machine learning model predicts the comment category.
4. Risk Assessment: The system calculates a risk score and assigns a risk level.
5. API Response: FastAPI returns the analysis results.
6. Case Storage: Investigation records and analyst notes are stored in SQLite.
7. Dashboard: Streamlit displays the results and provides investigation management features.

## 6.Installation and Setup

1. Clone the Repository

git clone https://github.com/bijitha-13/AI_Trust_Safety_Project.git

2. Open the Project Folder

cd AI_Trust_Safety_Project

3. Create a Virtual Environment

python -m venv .venv

4. Activate the Virtual Environment

For Windows PowerShell:

.venv\Scripts\Activate.ps1

5. Install Dependencies

pip install -r requirements.txt

6. Run the Application

Follow the instructions in the next section to start the API and dashboard.

## 7.Running the API and Dashboard

The project uses FastAPI for backend operations and Streamlit for the dashboard.

1. Start the FastAPI Backend

Open the first terminal, activate the virtual environment and run:

uvicorn src.api:app --reload

The API will be available at:

http://127.0.0.1:8000

2. Open API Documentation

To explore and test the API endpoints, open:

http://127.0.0.1:8000/docs

3. Start the Streamlit Dashboard

Open a second terminal, activate the same virtual environment and run:
streamlit run src/trust_safety_dashboard.py

The dashboard will open in your browser, usually at:
http://localhost:8501

## 8.API Endpoints and Example Request

The FastAPI backend provides endpoints for comment analysis and investigation case management.

### Main API Endpoints

| Method | Endpoint                              | Purpose                                      |
|--------|---------------------------------------|----------------------------------------------|
| POST   | `/analyze`                            | Analyse a comment and return its predicted category and risk score |
| GET    | `/investigations`                     | Retrieve investigation records              |
| GET    | `/investigations/{case_id}`           | Retrieve a specific investigation case      |
| PUT    | `/investigations/{case_id}/status`    | Update an investigation case status         |
| POST   | `/investigations/notes`               | Add an analyst note                         |
| GET    | `/investigations/{case_id}/notes`     | Retrieve notes for a case                   |
| GET    | `/investigations/status/{status}`     | Filter cases by status                      |
| GET    | `/risk/{risk_level}`                  | Retrieve cases by risk level                |
| GET    | `/investigations/search`              | Search investigation records                |
| GET    | `/investigations/sort-by-risk`        | Sort cases by risk score                    |
| GET    | `/investigations/page`                | Retrieve paginated investigation records    |

Example: Analyse a Comment

*Request*
POST /analyze

*Request Body*
{
  "comment": "You won a free smartphone today. Click here to claim your prize."
}

*Example Response*
{
  "case_id": 4,
  "predicted_category": "Scam",
  "risk_score": 69.71,
  "risk_level": "High"
}

The response values above are an example. Actual predictions and risk scores depend on the input and model output.

You can test these endpoints using Swagger UI at http://127.0.0.1:8000/docs 

## 9.Machine Learning Workflow

The machine learning pipeline is responsible for classifying comments into four categories: Normal, Scam, Spam and Harmful.

### 1. Data Collection
Created a dataset containing comments labelled as Normal, Scam, Spam and Harmful.

### 2. Data Preprocessing
Cleaned and prepared the comment data before using it for model training.

### 3. Feature Extraction
Used TF-IDF (Term Frequency–Inverse Document Frequency) to convert text into numerical features that the machine learning model can process.

### 4. Model Training
Trained machine learning classification models using Scikit-learn to identify patterns in the labelled comments.

### 5. Prediction
The trained model analyses new comments and predicts their categories.

### 6. Model Saving
Saved the trained model and TF-IDF vectorizer using Joblib so they can be loaded later by the application.

## 10.Risk Scoring Methodology

After classifying a comment, the system assigns a numerical risk score based on its predicted category.

Each category has a predefined risk weight:

| Predicted Category | Risk Weight |
|--------------------|-------------|
| Normal             | 0           |
| Spam               | 40          |
| Scam               | 80          |
| Harmful            | 100         |

The predicted category is used to calculate the risk score. The system then assigns a risk level based on the resulting score.

### Risk Levels

| Risk Score      | Risk Level |
|-----------------|------------|
| Below 20        | Low        |
| 20 to below 50  | Medium     |
| 50 to below 80  | High       |
| 80 to 100       | Critical   |

### Purpose

Risk scoring helps prioritise comments for review. Comments with higher risk scores can be reviewed before lower-risk comments, making investigation easier to manage.

## 11.Anomaly Detection

The project uses the Isolation Forest algorithm from Scikit-learn to identify unusual patterns in the comment dataset.

Isolation Forest is an unsupervised machine learning algorithm. It works by isolating data points that behave differently from the majority of the dataset.

In this project, the algorithm is used to explore unusual comment patterns and support the analysis process.

### How It Works

1. Comment data is prepared for analysis.
2. The data is converted into numerical features.
3. Isolation Forest analyses the features and identifies unusual data points.
4. The results help highlight comments that may need further review.

Anomaly detection is used as an additional analysis technique alongside the main comment classification model.

## 12.Generative AI Integration

I explored how Generative AI can support the investigation of suspicious comments by providing additional context about potential risks.

### Prompt Engineering

Created an investigation prompt that uses the analysed comment and its predicted category to request a structured explanation.

### AI Investigation Workflow

The project includes a mock AI response workflow to demonstrate how investigation results can be organised and stored.

The workflow includes:

1. Taking a suspicious comment as input.
2. Preparing an investigation prompt.
3. Generating a structured mock investigation response.
4. Recording the investigation result for review.

### Future Improvement

Live integration with the OpenAI API can be added to generate investigation summaries and provide additional context for analysts.

## 13.Database and Investigation Management

The project uses SQLite to store comment analysis results and maintain investigation records.

Each investigation case contains information such as the original comment, predicted category, risk score, risk level and case status.

### Case Management

The application supports the following operations:

- **View Cases:** Retrieve stored investigation records.
- **Search Cases:** Find investigation records using keywords.
- **Filter Cases:** Filter records by risk level or case status.
- **Sort Cases:** Arrange investigation records based on risk score.
- **Pagination:** Retrieve records in smaller groups.
- **Update Status:** Change a case status to Open, Under Review or Closed.

### Analyst Notes

Analysts can add notes to individual investigation cases and retrieve previously recorded notes.

These notes help maintain investigation details and document the review process.

### Database

SQLite is used for persistent storage, while FastAPI provides endpoints to access and manage the investigation records.

## 14.Project Structure

The project is organised into separate folders for the application code, datasets, database, and testing.

```text
AI_Trust_Safety_Project/
│
├── data/
│   ├── cleaned_comments.csv
│   ├── trained_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── database/
│   └── trust_safety.db
│
├── src/
│   ├── api.py
│   └── trust_safety_dashboard.py
│
├── tests/
│   └── test_performance.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

Each folder has a specific role:

- `data/` – Stores the dataset and saved machine learning model files.
- `database/` – Contains the SQLite database.
- `src/` – Contains the FastAPI backend and Streamlit dashboard.
- `tests/` – Contains testing scripts.
- `README.md` – Provides project documentation.

## 15.Testing and Model Evaluation

Testing was carried out to check the behaviour of the machine learning pipeline, API endpoints and application performance.

### 1. API Testing

Used Swagger UI to test API endpoints, submit comments and verify responses.

### 2. Input Validation

Tested invalid inputs, including incorrect data types, to check whether the API handles invalid requests correctly.

### 3. Database Testing

Tested investigation retrieval, case status updates, analyst notes, search and filtering operations.

### 4. Performance Testing

Tested the prediction pipeline using 100 comments to measure execution time.

### 5. Error Handling

Checked how the application responds to invalid requests and database errors.

These tests helped identify and fix issues during development.

## 16.Limitations and Future Improvements

### Current Limitations

- The classification model is trained on a limited dataset, so its predictions may not generalise to all types of online content.
- Risk scores are based on predefined category weights and do not represent the actual probability of harmful activity.
- The Generative AI investigation workflow currently uses mock responses rather than a live OpenAI API integration.
- The application currently runs locally and has not been deployed as a public service.
- Anomaly detection can identify unusual patterns, but those patterns still require further investigation.

### Future Improvements

- Expand the dataset with more diverse and real-world examples.
- Improve model performance through further training and evaluation.
- Integrate a live Large Language Model (LLM) for investigation summaries.
- Add user authentication and role-based access control.
- Deploy the application to a cloud environment.
- Improve risk scoring using additional context and model outputs.

## 17.Project Scope and Disclaimer

This project was developed as a learning and portfolio project to explore how machine learning, risk scoring and investigation workflows can support Trust & Safety operations.

It demonstrates a basic approach to classifying potentially unsafe comments, identifying unusual patterns and organising investigation records.

The application is intended for educational and demonstration purposes. Its predictions and risk scores should not be treated as final decisions or as a replacement for human review.

The project is not a production-ready content moderation or threat detection system.

## 18.Contributing

Contributions and suggestions are welcome.

If you would like to improve this project:

1. Fork the repository.
2. Create a new branch for your changes.
3. Make your changes and test them.
4. Commit and push your changes.
5. Open a pull request describing your contribution.

Suggestions for improving the machine learning pipeline, API, dashboard and investigation workflow are welcome.

## 19.Author

Bijitha P B

Cybersecurity Analyst | AI Security Enthusiast

Interested in Cloud Security, AI Security, Trust & Safety and Data Protection.

- GitHub  : (https://github.com/bijitha-13)
- LinkedIn: (https://www.linkedin.com/in/bijithapb/)
