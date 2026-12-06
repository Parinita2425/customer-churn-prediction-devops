# Customer Churn Prediction – ML + DevOps

## 1. Project Overview

Customer Churn Prediction is a Machine Learning and DevOps project that predicts whether a customer is likely to leave a telecommunications company.

The project uses Machine Learning to analyze customer information and predict customer churn.

It also integrates DevOps practices such as Git, GitHub, Docker, automated testing, and GitHub Actions CI/CD.

## 2. Project Objectives

- Predict customer churn using Machine Learning.
- Analyze customer information and identify churn patterns.
- Develop a web application using Flask.
- Containerize the application using Docker.
- Implement automated testing using Pytest.
- Automate testing and Docker image building using GitHub Actions.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| Seaborn | Data visualization |
| Flask | Web application |
| HTML & CSS | Frontend |
| Git | Version control |
| GitHub | Code hosting |
| Docker | Containerization |
| Pytest | Automated testing |
| GitHub Actions | CI/CD automation |

## 4. Project Structure

```text
customer-churn-ml-devops/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── dataset/
│
├── model/
│   └── churn_model.pkl
│
├── static/
│
├── templates/
│   └── index.html
│
├── tests/
│   └── test_app.py
│
├── app.py
├── explore_data.py
├── preprocess.py
├── train_model.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## 5. Machine Learning Implementation

The project follows these steps:

1. Dataset collection.
2. Exploratory Data Analysis.
3. Data preprocessing.
4. Handling missing values.
5. Model training.
6. Model evaluation.
7. Saving the trained model.
8. Making predictions.

The trained model is saved as `churn_model.pkl`.

## 6. Web Application

A Flask web application provides an interface for entering customer information and obtaining churn predictions.

Main features:

- Customer information input.
- Churn prediction.
- Prediction results displayed through the web interface.

## 7. Docker Implementation

Docker is used to containerize the Flask application.

Docker image name:

`customer-churn-app`

Build Docker image:

```bash
docker build -t customer-churn-app .
```

Run Docker container:

```bash
docker run -d -p 5000:5000 --name churn-container customer-churn-app
```

Open the application:

http://localhost:5000

Check running containers:

```bash
docker ps
```

## 8. Automated Testing

Pytest is used to test the Flask application.

Run tests:

```bash
pytest -v
```

The application tests include:

- Home page testing.
- Prediction functionality testing.

## 9. CI/CD Pipeline Using GitHub Actions

GitHub Actions automates the project testing and Docker image building process.

The workflow is configured in:

`.github/workflows/ci.yml`

Pipeline stages:

1. Checkout repository.
2. Set up Python 3.12.
3. Install dependencies.
4. Run automated tests using Pytest.
5. Build Docker image.

The pipeline runs automatically when code is pushed to the main branch or when a pull request targets the main branch.

## 10. How to Run the Project Locally

### Step 1: Clone the repository

```bash
git clone https://github.com/Parinita2425/customer-churn-prediction-devops.git
```

### Step 2: Navigate to the project

```bash
cd customer-churn-prediction-devops
```

### Step 3: Create virtual environment

```bash
python -m venv venv
```

### Step 4: Activate virtual environment (Windows)

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
python app.py
```

Open your browser:

http://localhost:5000

## 11. DevOps Practices Implemented

- Version control using Git.
- Source code management using GitHub.
- Application containerization using Docker.
- Automated testing using Pytest.
- CI/CD automation using GitHub Actions.
- Docker image building through automated workflows.

## 12. Author

**Parinita Ganesh Gurram**

IT Engineering Student

GitHub: https://github.com/Parinita2425

## 13. Conclusion

This project demonstrates the integration of Machine Learning and DevOps.

It combines customer churn prediction, Flask application development, Docker containerization, automated testing, and CI/CD automation into one project.

The project helped develop practical experience with Machine Learning, Python, Git, GitHub, Docker, and DevOps practices.