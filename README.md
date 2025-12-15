# 🗺️ SehatMap – Malaria Outbreak Prediction

SehatMap is an **AI-inspired, interactive web prototype** designed to simulate how machine learning can be used to **predict malaria outbreak risk** using environmental and demographic factors. The project focuses on **early warning and prevention**, especially in regions where malaria remains a major public health concern.

This repository contains the **MVP / simulation version** of the system, built for learning, demonstration, and competition purposes.

---

## 🌍 Live Demo

🔗 **Try the live app here:**
[https://laibulous-malaria-predictor-malaria-predictor-rlgoby.streamlit.app/](https://laibulous-malaria-predictor-malaria-predictor-rlgoby.streamlit.app/)

---

## 🎯 Project Motivation

Malaria outbreaks are often detected **after** hospitals begin to overflow with patients. However, malaria transmission is strongly influenced by **weather patterns, mosquito activity, and population density** — factors that can be monitored *before* cases spike.

SehatMap explores how AI-driven systems can:

* Shift healthcare from **reactive to preventive**
* Help authorities identify **high-risk regions early**
* Support better planning and resource allocation

---

## 🧠 How the System Works (MVP)

This version of SehatMap is a **simulation-based prototype**.

1. Users adjust environmental and demographic inputs such as:

   * Temperature
   * Humidity
   * Rainfall
   * Mosquito density
   * Population density

2. These inputs are processed through a **weighted risk calculation**, representing how a trained ML model would internally combine multiple factors.

3. The system outputs a **Malaria Outbreak Risk Level**:

   * 🟢 Low Risk
   * 🟡 Moderate Risk
   * 🔴 High Risk

4. Results are displayed instantly through an **interactive Streamlit dashboard**.

> ⚠️ Note: In a full-scale implementation, this logic would be replaced with a trained machine learning model using real-world datasets.

---

## 🧪 Why a Simulation?

The goal of this MVP is to:

* Demonstrate **system behavior and workflow**
* Visualize how AI-based outbreak prediction would function
* Validate the **concept and feasibility** before full-scale implementation

This approach is commonly used in early-stage health-tech and AI projects.

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit** (for interactive web dashboard)
* **Pandas / NumPy** (basic data handling)

---

## 👥 Team

* **Laiba Nadeem** — Software Engineering Student
  *AI Logic, System Design, Streamlit Dashboard*

* **Areeba Nadeem** — Medical Domain Expert
  *Clinical validation, epidemiological insights, feature relevance*

---

## 🚀 Future Improvements

* Integrate **real-time weather data** (NASA POWER / PMD APIs)
* Train a supervised ML model (e.g. Random Forest)
* Add **geographical heatmaps** for district-level risk visualization
* Incorporate **weekly clinical reports** from health facilities
* Extend system to other vector-borne diseases (e.g. dengue)

---

## 🎓 Use Cases

* Public health authorities
* Hospitals & clinics
* Researchers & students
* AI + healthcare competitions and demos

---

## 📌 Disclaimer

This project is a **prototype for educational and demonstration purposes only** and should not be used for real-world medical decision-making without clinical validation and regulatory approval.

---

## ⭐ Acknowledgements

Built as part of an AI-in-healthcare learning journey and presented at **AIEF – International AI Championship (LUMS)**.

---

If you find this project interesting, feel free to ⭐ the repo or explore the live demo!



