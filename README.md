Selenium Pytest Automation Framework - SauceDemo

This project is a Python Selenium Automation Framework built for [SauceDemo](https://www.saucedemo.com/) using **Page Object Model (POM)**, **Pytest**, and **HTML Reporting**.  

It demonstrates a complete automation flow, including login, product sorting, cart management, checkout, and logout

## Features
- Page Object Model (**POM**) structure for better reusability
- **Pytest** for test execution and fixtures
- **Pytest-HTML** reports with embedded screenshots
- **Cross-browser support**
- Run tests in **incognito mode**
- Scalable and maintainable framework

## 📂 Project Structure

.
├── Pages/ # Page classes (POM)
│ ├── LoginPage.py
│ ├── ProductsPage.py
│ └── CheckoutPage.py
│
├── Test_Scripts/ # Test cases
│ └── test_login_checkout.py
│
├── Reports/ # HTML test reports
│
├── requirements.txt # Python dependencies
├── README.md # Project documentation
└── .gitignore # Ignored files

## 🛠️ Setup & Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/saucedemo-automation-Selenium.git
   cd saucedemo-automation-Selenium
   
2. **Create a virtual environment**

    python -m venv .venv


3. **Activate the environment**

    Windows:

    .venv\Scripts\activate

4. **Install dependencies**

    pip install -r requirements.txt

## Run all tests:

  pytest


## Run a specific test:

  pytest Test_Scripts/test_login_checkout.py


## Generate an HTML Report:

  pytest --html=Reports/report.html --self-contained-html
