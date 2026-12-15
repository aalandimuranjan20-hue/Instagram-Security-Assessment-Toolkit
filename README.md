
# Instagram Security Assessment & Protection Toolkit

A Python-based cybersecurity educational project for understanding Instagram profile URL validation, account security practices, phishing awareness, and security report generation.

## Project Overview

This toolkit demonstrates basic cybersecurity assessment techniques using Python. It provides a menu-driven interface to perform local URL validation, manual account security checks, basic phishing URL analysis, and report generation.

## Project Objectives

- Understand common Instagram account security risks.
- Validate Instagram profile URL formats.
- Learn essential account protection practices.
- Identify suspicious URL characteristics.
- Generate security assessment reports.
- Develop practical Python cybersecurity skills.

## Features

### 1. Profile URL Validation
- Accepts an Instagram profile URL.
- Checks the URL format and hostname.
- Extracts the profile username from the URL.
- Displays the normalized profile URL.

### 2. Account Security Checklist
- Two-factor authentication checklist.
- Password security checklist.
- Login activity review checklist.
- Recovery email and phone checklist.
- Suspicious device review.
- Self-reported security score.

### 3. Phishing URL Assessment
- Checks for HTTPS usage.
- Identifies suspicious URL patterns.
- Checks for potentially misleading characters.
- Displays basic phishing warnings.

### 4. Security Report Generation
- Collects assessment information.
- Generates a text-based security report.
- Saves the report locally.

## Technologies Used

- Python 3
- Kali Linux
- Git and GitHub
- Rich Python Library
- Git

## Project Structure

```text
Instagram-Security-Project/
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── reports/
└── src/
    ├── phishing_awareness/
    │   └── phishing_detector.py
    ├── profile_analysis/
    │   └── profile_analyzer.py
    ├── security_checks/
    │   └── account_security.py
    └── utils/
        └── report_generator.py
```

## Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/aalandimuranjan20-hue/Instagram-Security-Assessment-Toolkit.git
```

### Step 2: Open the project directory

```bash
cd Instagram-Security-Assessment-Toolkit
```

### Step 3: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 4: Activate the environment

```bash
source venv/bin/activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the project

```bash
python3 main.py
```

## Security Scope and Limitations

This is an educational cybersecurity toolkit.

- It does not bypass Instagram authentication.
- It does not access private accounts or messages.
- It does not collect passwords, cookies, or session tokens.
- It does not automatically inspect Instagram account settings.
- Account security checks are based on user-provided answers.
- Phishing detection uses basic local URL heuristics and is not a verified threat-intelligence service.
- Profile analysis validates URL structure; it does not retrieve private profile information.

Only perform security assessments on accounts and resources you own or have explicit permission to assess.

## Project Status

**Level 1 – Initial Implementation and GitHub Publication Completed**

## Future Enhancements

- Improved URL validation.
- More phishing detection patterns.
- Enhanced security scoring.
- Better report formatting.
- Project demonstration screenshots.

## Author

GitHub: [aalandimuranjan20-hue](https://github.com/aalandimuranjan20-hue)

## Project Demonstration

The following screenshots show the five modules tested successfully in Kali Linux.

### 1. Main Menu
![Main Menu](screenshots/01_main_menu.png)

### 2. Public Profile URL Validation
![Profile Validation](screenshots/02_profile_url_validation.png)

### 3. Account Security Checklist
![Security Checklist](screenshots/03_account_security_checklist.png)

### 4. Phishing URL Assessment
![Phishing Assessment](screenshots/04_phishing_url_assessment.png)

### 5. Security Report Generation
![Report Generation](screenshots/05_security_report_generation.png)

### Testing Summary
All five modules were executed successfully.

**Note:** This is an educational toolkit. It does not access private Instagram data or automatically verify account settings.
