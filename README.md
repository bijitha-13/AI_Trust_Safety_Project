# AI-Powered Trust & Safety Enforcement Intelligence Platform

## 1. Project Overview

This project focuses on identifying and analysing potentially unsafe online content using machine learning.

I built this project to explore how machine learning can support Trust & Safety teams in detecting suspicious comments, assessing their potential risk and prioritising cases for investigation.

The system analyses text and classifies comments into four categories: Normal, Spam, Scam and Harmful. It also assigns a risk score and risk level to help identify content that may require further review.

To make the results easier to manage, I integrated the machine learning model with a FastAPI backend, a Streamlit dashboard and an SQLite database. The application allows investigation cases to be stored, reviewed, updated and documented with analyst notes.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data handling and analysis |
| Scikit-learn | Machine learning and anomaly detection |
| TF-IDF | Converting text into numerical features |
| Logistic Regression / Multinomial Naive Bayes | Text classification |
| Isolation Forest | Detecting unusual patterns |
| FastAPI | Building the backend API |
| Requests | Connecting the dashboard with the API |
| Streamlit | Creating the interactive dashboard |
| Plotly | Data visualisation and charts |
| SQLite | Storing investigation cases and analyst notes |
| Git & GitHub | Version control and project hosting |

## 3. Key Features

- **Text Classification:** Classifies comments into Normal, Spam, Scam and Harmful categories using machine learning.
- **Risk Scoring:** Assigns a numerical risk score and risk level to each comment.
- **Anomaly Detection:** Uses Isolation Forest to identify unusual patterns in comments.
- **Live Comment Analysis:** Allows users to submit comments through the dashboard and view analysis results from the API.
- **Investigation Management:** Stores detected cases in an SQLite database for further review.
- **Case Status Updates:** Allows analysts to update investigation statuses, such as Open, Under Review and Closed.
- **Analyst Notes:** Supports adding and viewing notes for individual investigation cases.
- **Search and Filtering:** Helps users find cases by keyword, risk level and investigation status.
- **Risk Analysis Dashboard:** Displays charts and summary statistics to make investigation results easier to understand.
- **API Integration:** Connects the machine learning model, backend API and dashboard through FastAPI.

## 4. System Architecture & Workflow

The application follows a workflow that starts with a user-submitted comment and ends with an investigation record.

1. **Comment Input:** A user submits a comment through the Streamlit dashboard.
2. **API Request:** The dashboard sends the comment to the FastAPI backend.
3. **Text Processing:** The input text is converted into numerical features using TF-IDF.
4. **Machine Learning Prediction:** The trained classification model predicts the comment category.
5. **Risk Assessment:** The system calculates a risk score and assigns a risk level.
6. **Anomaly Detection:** Isolation Forest helps identify unusual patterns in the data.
7. **Database Storage:** The analysis result is stored in the SQLite database as an investigation case.
8. **Dashboard Display:** The results are displayed in the Streamlit dashboard, where users can review cases, update their status and add analyst notes.

### Architecture Overview

The main components of the application are:

- **Streamlit:** User interface for comment analysis and investigation management.
- **FastAPI:** Handles requests and connects the dashboard with the machine learning model.
- **Machine Learning Model:** Classifies comments and supports risk assessment.
- **Isolation Forest:** Identifies unusual patterns.
- **SQLite:** Stores investigation cases and analyst notes.
- **Plotly:** Displays visual summaries and charts.

## 5. Machine Learning & Risk Scoring

### Text Classification

The project uses TF-IDF (Term Frequency–Inverse Document Frequency) to convert comment text into numerical features that machine learning models can process.

I experimented with two classification algorithms:

- **Logistic Regression**
- **Multinomial Naive Bayes**

The trained model predicts one of four categories for each comment:

- Normal
- Spam
- Scam
- Harmful

### Risk Scoring

After classification, the system assigns a risk score based on the predicted category.

| Category | Risk Weight |
|---|---:|
| Normal | 0 |
| Spam | 40 |
| Scam | 80 |
| Harmful | 100 |

The system uses the following thresholds to assign risk levels:

| Risk Score | Risk Level |
|---|---|
| Below 20 | Low |
| 20–49 | Medium |
| 50–79 | High |
| 80–100 | Critical |

These scores help prioritise comments for further investigation. They are rule-based risk weights, not probabilities that a comment is harmful.

## 6. Anomaly Detection & Generative AI

### Anomaly Detection

The project uses the Isolation Forest algorithm to identify unusual patterns in the comment data.

It helps highlight comments that differ from typical patterns and may need further review.

Anomaly detection is used as an additional analysis step alongside text classification and risk scoring.

### Generative AI Investigation Workflow

I also explored how Generative AI can support Trust & Safety investigations.

The workflow uses prompt engineering to prepare investigation prompts based on comment analysis results.

A mock AI response workflow was implemented to generate investigation summaries and recommendations.

This demonstrates how AI-generated insights could help analysts understand suspicious content and review cases more efficiently.

**Note:** The current project uses a mock AI response workflow. A live OpenAI API integration is not currently active.

## 7. Database & Investigation Management

The project uses SQLite to store comment analysis results and manage investigation cases.

Each investigation record contains information such as:

- Case ID
- Original comment
- Predicted category
- Risk score
- Risk level
- Investigation status

### Case Management

The application provides features to:

- View stored investigation records.
- Search cases using keywords.
- Filter cases by risk level and status.
- Sort cases based on risk scores.
- Retrieve records using pagination.
- Update investigation status to Open, Under Review or Closed.
- Add and view analyst notes for individual cases.

### Database Operations

I used Python's SQLite integration to perform database operations, including:

- Creating and storing investigation records.
- Retrieving data using SQL queries.
- Joining investigation records with analyst notes.
- Updating case statuses.
- Using transactions and rollback.
- Preventing SQL injection through parameterised queries.

These features make it easier to organise investigation records and maintain basic case history.

## 8. Installation & Running the Application

### Prerequisites

Make sure you have the following installed:

- Python 3.x
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/bijitha-13/AI_Trust_Safety_Project.git
cd AI_Trust_Safety_Project
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the FastAPI Backend

Open a terminal and run:

```bash
uvicorn src.api:app --reload
```

API documentation: http://127.0.0.1:8000/docs

### 6. Start the Streamlit Dashboard

Open a second terminal, activate the virtual environment and run:

```bash
streamlit run src/trust_safety_dashboard.py
```

Dashboard URL: http://localhost:8501

## 9. API Endpoints

The project uses FastAPI to expose endpoints for comment analysis and investigation case management.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/analyze` | Analyse a comment and return its predicted category and risk score |
| GET | `/investigations` | Retrieve all investigation cases |
| GET | `/investigations/{case_id}` | Retrieve a specific investigation case |
| PUT | `/investigations/{case_id}/status` | Update an investigation case status |
| POST | `/investigations/notes` | Add an analyst note |
| GET | `/investigations/{case_id}/notes` | Retrieve notes for a specific case |
| GET | `/investigations/status/{status}` | Filter cases by investigation status |
| GET | `/risk/{risk_level}` | Retrieve cases by risk level |
| GET | `/search` | Search investigation cases |
| GET | `/sort-by-risk` | Sort cases by risk score |
| GET | `/page` | Retrieve cases using pagination |

### Example API Request

**Endpoint:** `POST /analyze`

```json
{
  "comment": "You won a free smartphone today. Click here to claim your prize!"
}
```

The API returns the predicted category, risk score, risk level and investigation case details.

### API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Run the backend and open:

http://127.0.0.1:8000/docs

## 10. Screenshots

The following screenshots provide an overview of the application and demonstrate its main functionalities.

### Dashboard Overview

The dashboard displays the overall investigation statistics, risk distribution and visual summaries of analysed comments.

![Dashboard Overview](screenshots/dashboard_overview.png)

### Risk Analysis

This section provides a visual representation of the different risk levels assigned to analysed comments, helping identify cases that require attention.

![Risk Analysis](screenshots/risk_analysis.png)

### Live Comment Analysis

Users can submit comments for analysis and view the predicted category, risk score and risk level generated by the application.

![Live Comment Analysis](screenshots/live_comment_analysis.png)

### Investigation Management

This interface allows users to review stored investigation cases, search and filter records, update case statuses and manage analyst notes.

![Investigation Management](screenshots/investigation_management.png)

### FastAPI Documentation

The Swagger UI provides interactive documentation for the backend API, allowing users to explore and test the available endpoints.

![FastAPI Documentation](screenshots/api_documentation.png)

## 11. Testing, Limitations & Future Improvements

### Testing

I tested the application to verify that its main components work as expected.

The testing included:

- Testing comment classification through the machine learning model.
- Checking risk score and risk level assignments.
- Testing anomaly detection using Isolation Forest.
- Verifying API endpoints through FastAPI Swagger UI.
- Testing database operations, including inserting, retrieving and updating investigation records.
- Checking investigation status updates and analyst note functionality.
- Testing search, filtering, sorting and pagination.
- Verifying SQL injection prevention using parameterised queries.

### Limitations

- The machine learning model was developed using a limited dataset.
- Classification results may vary depending on the quality and variety of input text.
- Risk scores are based on predefined category weights and do not represent actual probabilities.
- The Generative AI workflow currently uses mock responses rather than a live LLM integration.
- The application currently runs locally and is not deployed to a public hosting environment.

### Future Improvements

- Expand the dataset with more diverse real-world examples.
- Improve model performance through further training and evaluation.
- Integrate a live Large Language Model (LLM) for investigation assistance.
- Add user authentication and role-based access control.
- Deploy the application to a cloud environment.
- Improve investigation reporting and case management features.

## 12. Project Structure & Author

### Project Structure

The following is a simplified view of the main project files and folders.

```text
AI_Trust_Safety_Project/
│
├── data/
│   ├── comments.csv
│   ├── cleaned_comments.csv
│   ├── risk_scoring_results.csv
│   ├── trained_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── database/
│
├── screenshots/
│   ├── api_documentation.png
│   ├── dashboard_overview.png
│   ├── investigation_management.png
│   ├── live_comment_analysis.png
│   └── risk_analysis.png
│
├── src/
│   ├── api.py
│   └── trust_safety_dashboard.py
│
├── tests/
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Author

**Bijitha P B**

Cybersecurity Professional | Interested in AI Security, Trust & Safety and Cloud Security.

- **GitHub:** [bijitha-13](https://github.com/bijitha-13)
- **LinkedIn:** [View LinkedIn Profile](https://www.linkedin.com/in/bijithapb/)
