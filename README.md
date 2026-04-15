# GitHub Dynamic Survey Framework 📊

This is a **serverless, 100% GitHub-native** framework to run crowdsourced surveys. 
No VPS, no external databases, no third-party APIs. 

Data is securely collected via GitHub Issue Forms, processed by GitHub Actions, stored in a CSV, and visualized automatically on this README.

## 📈 Live Survey Results

![Survey Chart](survey_chart.png)

*Raw dataset is openly available in [`data.csv`](data.csv).*

## 🛠 How to Use This Template for Your Own Repo
1. Click **Use this template** (or Fork it).
2. Go to `Settings -> Actions -> General` and ensure **Workflow permissions** is set to `Read and write permissions`.
3. Modify `.github/ISSUE_TEMPLATE/survey.yml` to design your own questions.
4. Update `process_survey.py` to parse your new questions and plot custom graphs.

---
### 👉 [Click Here to Take the Live Survey!](../../issues/new/choose)
