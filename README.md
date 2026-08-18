# 🤖 CollegeAssist

<p align="center">
  <strong>A Rule-Based College Information Chatbot</strong>
</p>

<p align="center">
  A simple full-stack chatbot designed to help students quickly access common college information through a conversational interface.
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)

![Flask](https://img.shields.io/badge/Flask-Backend-000000?style=for-the-badge&logo=flask&logoColor=white)

![React](https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react&logoColor=20232A)

![MySQL](https://img.shields.io/badge/MySQL-Database-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

![Vite](https://img.shields.io/badge/Vite-Build%20Tool-646CFF?style=for-the-badge&logo=vite&logoColor=white)

</p>

---

## 📌 About The Project

**CollegeAssist** is a web-based **rule-based college information chatbot** developed to provide students with quick answers to frequently asked college-related questions.

The chatbot accepts a student's question through a React-based interface, processes the input using predefined rules and keywords, identifies the relevant intent, and provides the appropriate response using information stored in a MySQL database.

The project demonstrates the integration of:

- Frontend development
- Backend API development
- Rule-based chatbot logic
- Relational database management
- Frontend-backend communication

> **CollegeAssist is a rule-based chatbot and does not use Machine Learning, Generative AI, or external AI APIs.**

---

# 🎬 Project Demo

## 💬 Live Chat Interface

<p align="center">
  <img src="./screenshots/chatbot-home.png" alt="CollegeAssist Chatbot Home" width="850">
</p>

---

## 🧠 Rule-Based Conversation

<p align="center">
  <img src="./screenshots/chatbot-conversation.png" alt="CollegeAssist Chatbot Conversation" width="850">
</p>

---

## 🛡️ Fallback Handling

<p align="center">
  <img src="./screenshots/chatbot-fallback.png" alt="CollegeAssist Fallback Response" width="850">
</p>

---

# ✨ Key Features

| Feature | Description |
|---|---|
| 💬 Interactive Chat | Students can communicate with the chatbot through a simple chat interface. |
| 🎯 Rule-Based Detection | User questions are identified using predefined keywords and rules. |
| 🗄️ MySQL Integration | College information and chatbot data are stored in MySQL. |
| 🔌 Flask API | Flask provides the backend API for communication with the frontend. |
| ⚡ Fast Responses | Predefined responses are returned quickly. |
| 🛡️ Fallback Response | Unsupported questions receive an appropriate fallback message. |
| 🌐 Web Interface | React provides an interactive frontend for the chatbot. |

---

# 🧠 How CollegeAssist Works

The chatbot follows a simple request-response process:

```text
                 👨‍🎓 Student
                     │
                     ▼
            ┌─────────────────┐
            │  React Frontend │
            │  Chat Interface │
            └────────┬────────┘
                     │
                     │ HTTP Request
                     ▼
            ┌─────────────────┐
            │ Flask Backend   │
            │    REST API     │
            └────────┬────────┘
                     │
                     ▼
            ┌─────────────────┐
            │ Rule-Based      │
            │ Intent Detection │
            └────────┬────────┘
                     │
                     ▼
            ┌─────────────────┐
            │ MySQL Database  │
            └────────┬────────┘
                     │
                     ▼
            ┌─────────────────┐
            │ Chatbot Response│
            └────────┬────────┘
                     │
                     ▼
                 👨‍🎓 Student
