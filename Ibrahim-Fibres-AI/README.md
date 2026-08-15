# Ibrahim Fibres AI

### AI-Powered Business Intelligence & Company Information Assistant

An AI-powered Business Intelligence Assistant built with **Oracle APEX Cloud, Oracle Database, PL/SQL, and Google Gemini API** for Ibrahim Fibres.

The system allows users to interact with verified business data through a conversational AI interface and obtain information about **products, inventory, customers, orders, production, machines, plants, and business analytics**.

---

## 📌 Project Overview

**Ibrahim Fibres AI** is a business intelligence and AI assistant designed to provide natural-language access to company data.

Instead of manually searching through database records, users can ask questions such as:

> "Which products are currently available?"

> "How many customers do we have?"

> "What is the total order value?"

> "Which machine has the highest downtime?"

> "What products are available in the Yarn category?"

> "Tell me about Premium Polyester Yarn."

The application retrieves relevant information from the Oracle database and sends verified business context to the **Google Gemini API**, which generates a natural-language response.

---

## 🎯 Project Objectives

* Build an AI-powered business assistant for Ibrahim Fibres.
* Connect an Oracle business database with a generative AI model.
* Allow users to query business information using natural language.
* Retrieve verified information directly from company data.
* Provide conversational access to inventory and operational data.
* Generate business analytics and summaries.
* Maintain chat sessions and conversation history.
* Prevent the AI from inventing unsupported business information.

---

## 🚀 Key Features

### 🤖 AI Business Assistant

Users can communicate with the system through a conversational chatbot powered by Google Gemini.

The assistant can answer questions related to verified company data while following the retrieved database context.

---

### 📦 Products & Inventory

The system provides information about:

* Product names
* Product codes
* Categories
* Prices
* Stock quantities
* Product status

Example:

> "Which products do you have?"

> "Tell me about Premium Polyester Yarn."

---

### 👥 Customer Management

Users can query:

* Customer information
* Customer companies
* Cities
* Countries
* Customer types
* Customer status
* Total number of customers
* Customer distribution by country

---

### 🧾 Order Management

The assistant can provide:

* Order numbers
* Customers
* Order status
* Payment status
* Expected delivery dates
* Shipping cities
* Order amounts
* Total order value
* Highest-value orders
* Total number of orders

---

### 🏭 Production Analytics

Production information includes:

* Production records
* Production dates
* Shifts
* Products manufactured
* Quantity produced
* Defective quantity
* Production efficiency
* Machine downtime
* Machines
* Plants

The application can also calculate business-level production statistics such as average efficiency and total defective production.

---

### ⚙️ Machine Information

The system provides:

* Machine names
* Machine codes
* Machine types
* Machine status
* Associated plants
* Machine locations

---

### 🏢 Plant Information

Users can access:

* Plant names
* Plant codes
* Locations
* Production capacity
* Plant status

---

### 📊 Business Analytics

The application generates production analytics including:

* Total production
* Total defective quantity
* Average production efficiency
* Total downtime
* Number of production records

---

### 💬 Chat History

The application maintains conversation history using Oracle database tables.

Chat sessions store:

* User messages
* AI responses
* Session information
* Model information
* Activity timestamps

---

## 🧠 AI Architecture

The application follows a database-grounded AI approach.

```text
                 USER
                   │
                   ▼
          ┌─────────────────┐
          │   Oracle APEX   │
          │  Chat Interface │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │  AJAX Callback  │
          │  CALL_GEMINI_AI │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │ Intent Detection│
          │ & Data Retrieval│
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │ Oracle Database │
          │ Verified Data   │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │ Context / Prompt│
          │ Construction    │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │ Google Gemini   │
          │      API        │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │ AI Response     │
          │ + Chat History  │
          └────────┬────────┘
                   │
                   ▼
                USER
```

---

## 🔄 How the AI Assistant Works

### 1. User asks a question

For example:

```text
What products do you have?
```

### 2. Oracle APEX receives the request

The chat interface sends the question through an AJAX callback.

### 3. `CALL_GEMINI_AI` is executed

The backend PL/SQL procedure processes the request.

### 4. User intent is identified

The system determines which business dataset is relevant, such as:

```text
PRODUCTS
CUSTOMERS
ORDERS
DELIVERY
PRODUCTION
MACHINES
PLANTS
ANALYTICS
```

### 5. Oracle Database retrieves verified data

SQL queries retrieve the required records from the business database.

### 6. Context is constructed

The retrieved database information is converted into structured context for the AI.

### 7. Gemini generates the response

The verified context and user question are sent to the Google Gemini API.

### 8. Response is returned to APEX

The generated response is displayed inside the chatbot.

### 9. Conversation is stored

The user question and AI response are saved in the chat history tables.

---

# 🖥️ Application Screenshots

## AI Assistant — Main Interface

![Ibrahim Fibres AI Assistant](demo/AI_assistant.png)

The main AI assistant interface allows users to interact with Ibrahim Fibres business data through natural-language questions.

---

## AI Assistant — Product & Inventory Query

![AI Product Assistant](demo/AI_assistant2.png)

The assistant can retrieve verified product information including product codes, categories, prices, stock quantities, and status.

---

## AI Assistant — Conversational Queries

![AI Conversational Assistant](demo/AI_assistant3.png)

Users can ask follow-up questions and obtain context-aware responses from the AI assistant.

---

## Business Reports

![Ibrahim Fibres AI Reports](demo/AI_reports.png)

The reporting interface provides business information and analytics generated from the underlying Oracle database.

---

## Business Dashboard

![Ibrahim Fibres Dashboard](demo/dashboard.png)

The dashboard provides a visual overview of important business and operational information.

---

# 🎥 Project Demonstration

A complete demonstration of the application is available below:

**[▶ Watch the Ibrahim Fibres AI Project Demonstration](demo/ChatILF.mp4)**

The demonstration shows the AI assistant, business queries, database-grounded responses, and application interface.

---

# 🛠️ Technology Stack

| Technology              | Purpose                        |
| ----------------------- | ------------------------------ |
| **Oracle APEX Cloud**   | Application development and UI |
| **Oracle Database**     | Business data storage          |
| **PL/SQL**              | Backend business logic         |
| **Google Gemini API**   | Generative AI                  |
| **APEX AJAX Callbacks** | Client-server communication    |
| **SQL**                 | Data retrieval and analytics   |
| **HTML**                | AI response formatting         |
| **JavaScript**          | Chat interface interactions    |

---

# 🗄️ Business Data Model

The application works with multiple business entities:

```text
                    ┌──────────────┐
                    │  CUSTOMERS   │
                    └──────┬───────┘
                           │
                           ▼
                    ┌──────────────┐
                    │    ORDERS    │
                    └──────────────┘


┌──────────────┐
│  CATEGORIES  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│   PRODUCTS   │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  PRODUCTION  │
└──────┬───────┘
       │
       ├──────────────┐
       ▼              ▼
┌──────────────┐ ┌──────────────┐
│   MACHINES   │ │    PLANTS    │
└──────────────┘ └──────────────┘
```

---

# 📂 Project Structure

```text
IBRAHIM-FIBRES-AI/
│
├── .apex/
│
├── demo/
│   ├── AI_assistant.png
│   ├── AI_assistant2.png
│   ├── AI_assistant3.png
│   ├── AI_reports.png
│   ├── dashboard.png
│   └── ChatILF.mp4
│
├── deployments/
│
├── pages/
│
├── shared-components/
│
├── workspace-components/
│
├── application.apx
├── page-groups.apx
│
└── README.md
```

### Directory Description

**`.apex/`**
Contains Oracle APEX project configuration and supporting project metadata.

**`demo/`**
Contains application screenshots and the complete project demonstration video.

**`deployments/`**
Contains deployment-related project resources.

**`pages/`**
Contains exported Oracle APEX page definitions and application page components.

**`shared-components/`**
Contains shared APEX application components such as application-level configurations, navigation, lists, authentication-related components, and other reusable components.

**`workspace-components/`**
Contains Oracle APEX workspace-level exported components.

**`application.apx`**
Main Oracle APEX application export file.

**`page-groups.apx`**
Contains exported page-group information.

---

# 🔐 Security

The Gemini API credential is **not included in this repository**.

API credentials should be configured securely through Oracle APEX credentials / application configuration rather than hard-coded into the source code.

> Never commit API keys, passwords, database credentials, wallet files, or other secrets to GitHub.

---

# 📈 Example Questions

The assistant supports natural-language business questions such as:

```text
What products do you have?

Which products are currently active?

Tell me about Premium Polyester Yarn.

How many customers do we have?

How many orders are there?

What is the total order value?

Which order has the highest value?

Which machine has the highest downtime?

What is the average production efficiency?

How much defective production do we have?

Which plants are available?

Show me the available machines.
```

---

# 🎯 Business Value

The system demonstrates how generative AI can be integrated with enterprise business data to create a natural-language business intelligence interface.

Instead of requiring users to understand SQL or navigate multiple reports, the assistant provides a conversational interface for accessing business information.

### Benefits

* Faster access to business information
* Natural-language querying
* Database-grounded AI responses
* Reduced manual data searching
* Centralized business intelligence
* Conversational analytics
* Improved accessibility for non-technical users

---

# 🧪 Example Interaction

### User

```text
What is the total number of active products?
```

### AI Assistant

```text
The total number of active products is 5.
```

The answer is generated using the verified business data stored in the Oracle database.

---

# 🔮 Future Improvements

Potential future enhancements include:

* Role-based access control
* Advanced business analytics
* Interactive charts generated from natural-language queries
* Automated report generation
* Voice-based business assistant
* Multi-language support
* More advanced conversational memory
* Additional business datasets
* AI-powered forecasting
* Sales and production predictions
* Automated alerts for low stock and high machine downtime

---

# 👩‍💻 Project Type

**Artificial Intelligence + Business Intelligence + Oracle APEX**

This project demonstrates the integration of:

```text
Oracle Database
       +
Oracle APEX
       +
PL/SQL
       +
AJAX
       +
Google Gemini API
       =
AI-Powered Business Intelligence Assistant
```

---

## ⭐ Project Highlights

* AI-powered conversational business assistant
* Oracle APEX Cloud application
* Oracle Database integration
* Google Gemini API integration
* PL/SQL backend processing
* Natural-language business queries
* Verified database-grounded responses
* Product and inventory intelligence
* Customer intelligence
* Order and delivery intelligence
* Production analytics
* Machine and plant information
* Persistent chat history
* Business dashboard and reports

---

## 📌 Author

**Ayesha Imran**

Bachelor of Artificial Intelligence
University of Faisalabad

---

## 📄 License

This project was developed as an academic/internship project for demonstration and learning purposes.
