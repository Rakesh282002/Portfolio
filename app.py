from flask import Flask, render_template
import os

app = Flask(__name__)

# ================================================================
# CENTRAL PORTFOLIO DATA
# Change values here; templates and JavaScript should reference these
# keys instead of repeating the same text in separate files.
# ================================================================
professional_roles = [
    "Software Engineer",
    "AI/ML Engineer",
    "Gen AI Engineer",
    "Agentic AI Engineer",
    "Python Automation Engineer"
]

portfolio_data = {
    # UI: browser tab title, navigation/logo, hero name, footer, and social sharing title.
    "name": "Rakesh Nakka",

    # UI: hero tagline shown below the animated role title.
    # Generated automatically from 'roles', so there is no duplicated role text.
    "tagline": " | ".join(professional_roles),

    # UI: animated text in the hero title section (typing effect).
    # Edit this list once; it also generates the hero tagline below.
    "roles": professional_roles,

    # UI: browser tab, search engine metadata, and social-sharing metadata.
    "seo": {
        "title_roles": "Software Engineer | AI/ML | Gen AI | Agentic AI | Python Automation",
        "description": "Rakesh Nakka - Software Engineer specializing in AI/ML, Generative AI, Agentic AI, Python automation, RAG systems, and Azure OpenAI.",
        "keywords": "Software Engineer, AI/ML Engineer, Gen AI Engineer, Agentic AI Engineer, Python Automation Engineer, RAG, LangChain, Azure OpenAI, Hyderabad",
        "og_description": "Python automation, performance data analysis, RAG, LangChain, and Azure OpenAI. Star Performer at HealthEdge.",
    },

    # UI: hero availability badge.
    "status": "Open to Opportunities",

    # UI: direct PDF download button in the hero section.
    "resume_link": "/static/Rakesh_Resume.pdf",
    
    # UI: numbered or badge cards in the What I Bring to the Table section.
    "value_props": [
        {"icon": "fa-bolt", "title": "90% Less Manual Effort", "desc": "Built Python pipelines for production data processing and validation across client environments"},
        {"icon": "fa-search", "title": "Data-Driven Decisions", "desc": "Analyzed performance datasets to identify anomalies, bottlenecks, and SLA deviations"},
        {"icon": "fa-brain", "title": "Enterprise RAG Systems", "desc": "Contributed to Azure/OpenAI knowledge retrieval with hybrid search and reranking"},
        {"icon": "fa-award", "title": "Star Performer Q3 2025", "desc": "Recognized for outstanding contributions at HealthEdge"}
    ],

    # UI: left and right sections of Achievements & Certifications.
    "achievements": [
        "Recognized as Star Performer (Q3 2025) at HealthEdge",
        "Best Performance Award in AI-ML Internship 2022",
        "1st place in college-level Techthon 2022",
        "2nd place in Code Unscramble at Techfleet 2023 by CSI"
    ],

    # UI: certifications list in the Achievements & Certifications section.
    "certifications": [
        "Data Science and AI Campus Program - Surge Classes",
        "Data Analytics with Python - NPTEL",
        "Data Science For Engineers - NPTEL",
        "Programming Essentials in Python - Cisco",
        "MySQL - Udemy"
    ],

    "email": "rakeshnakka9999@gmail.com",
    "phone": "+91-7989329833",
    "linkedin": "https://www.linkedin.com/in/rakesh-nakka",
    "github": "https://github.com/Rakesh282002",
    "location": "Hyderabad, Telangana, India",

    # UI: three stat cards in the About Me section.
    "stats": [
        {"value": "3+", "label": "Years Experience"},
        {"value": "4+", "label": "Projects Completed"},
        {"value": "90%", "label": "Manual Effort Reduced"}
    ],
    
    # UI: paragraph in the About Me section.
    "about": """Associate Software Engineer at HealthEdge with experience building Python automation pipelines for enterprise application performance data. I work across data processing, statistical analysis, monitoring, and exploratory data analysis to uncover performance trends and bottlenecks across multiple client environments. I have also contributed to enterprise RAG systems using LangChain, Azure OpenAI, Azure AI Search, hybrid retrieval, reranking, prompt engineering, and production monitoring. With an honors B.Tech degree in Information Technology and hands-on experience across AI/ML, NLP, and generative AI projects, I bring a practical, metrics-driven approach to software and data problems.""",
    
    # UI: quick-highlight badges below the hero tagline.
    "highlights": [
        "3+ years of experience across enterprise software and AI/ML",
        "Star Performer Award - Q3 2025",
        "B.Tech IT (Honors) - 9.07 CGPA",
        "Python, RAG, Azure OpenAI, LangChain, and FAISS expertise"
    ],
    
    # UI: Experience section timeline; role, company, duration, location, bullets, and tools.
    "experience": [
        {
            "role": "Associate Software Engineer",
            "company": "HealthEdge Software Pvt Ltd",
            "location": "Hyderabad, Telangana",
            "duration": "Jan 2024 – Present",
            "highlights": [
                "Developed Python-based data processing and automation pipelines for extracting, cleaning, preprocessing, and validating production performance datasets across multiple client environments, reducing manual effort by 90%",
                "Analyzed production application performance datasets using statistical analysis and EDA to identify trends, anomalies, bottlenecks, and SLA deviations",
                "Integrated enterprise knowledge sources into an RAG pipeline, contributing to document chunking, embedding generation, hybrid retrieval, reranking, prompt engineering, and RAG evaluation",
                "Collaborated with cross-functional teams to improve retrieval quality through embedding evaluation, metadata filtering, hybrid search, reranking, and production monitoring"
            ],
            "tools": ["Python", "LangChain", "Azure OpenAI", "Azure AI Search", "Datadog", "Graylog", "SQL", "Jupyter", "Git"]
        },
        {
            "role": "AI-ML Intern",
            "company": "Henotic Technology Pvt Ltd",
            "location": "Bhimavaram, Andhra Pradesh",
            "duration": "July 2022 – September 2022",
            "highlights": [
                "Built and evaluated machine learning models using regression and classification algorithms for predictive analytics",
                "Performed data preprocessing, exploratory data analysis, feature engineering, and hyperparameter tuning",
                "Compared models using accuracy, precision, recall, and F1-score to select the optimal solution"
            ],
            "tools": ["Python", "Scikit-learn", "Pandas", "NumPy", "EDA", "Model Evaluation"]
        }
    ],
    
    # UI: Education section cards.
    "education": [
        {
            "degree": "Bachelor of Technology in Information Technology (Honors)",
            "institution": "S.R.K.R. Engineering College",
            "location": "Bhimavaram, Andhra Pradesh",
            "duration": "2020 – 2024",
            "score": "CGPA: 9.07/10"
        },
        {
            "degree": "Intermediate",
            "institution": "Aditya Junior College",
            "location": "Palakol, Andhra Pradesh",
            "duration": "2018 – 2020",
            "score": "Percentage: 94.2%"
        },
        {
            "degree": "SSC",
            "institution": "Sunshine EM High School",
            "location": "Palakol, Andhra Pradesh",
            "duration": "2018",
            "score": "CGPA: 9.8/10"
        }
    ],
    
    # UI: Projects section cards.
    "projects": [
        {
            "name": "RAG-Based Resume Document Assistant",
            "description": "End-to-end retrieval system for accurate, grounded answers from resume documents",
            "highlights": [
                "Built hybrid semantic and keyword retrieval using FAISS, BM25, and cross-encoder reranking",
                "Achieved 100% recall and 83.7% answer faithfulness; semantic caching reduced latency by 60%",
                "Designed structure-aware chunking and implemented an LLM validation layer to reduce false positives"
            ],
            "technologies": ["Python", "FastAPI", "Streamlit", "LangChain", "FAISS", "BM25", "Gemini"],
            "link": "#"
        },
        {
            "name": "Heart Disease Prediction System",
            "description": "Web application for heart disease risk classification using tuned supervised ML models",
            "highlights": [
                "Compared Logistic Regression, Random Forest, SVM, KNN, and XGBoost models",
                "Achieved 83.26% accuracy and 0.82 F1-score with tuned XGBoost",
                "Deployed with Flask and GridSearchCV-tuned real-time predictions"
            ],
            "technologies": ["Python", "Scikit-learn", "Flask", "XGBoost", "NumPy", "Pandas"],
            "link": "https://rakesh8888.pythonanywhere.com/"
        },
        {
            "name": "House Rent Prediction",
            "description": "Regression system for predicting house prices from property features",
            "highlights": [
                "Built Linear Regression, Decision Tree, Random Forest, and XGBoost regression models",
                "Applied EDA and RFE feature selection and evaluated Adjusted R-squared and MAE"
            ],
            "technologies": ["Python", "Scikit-learn", "Flask", "EDA", "RFE", "XGBoost"],
            "link": "https://rakesh4444.pythonanywhere.com/"
        },
        {
            "name": "Email Spam Detection",
            "description": "NLP pipeline for detecting spam email with interpretable text features",
            "highlights": [
                "Applied stop-word removal, lemmatization, TF-IDF, and Logistic Regression",
                "Achieved 92% test accuracy, 95% recall, and 90% precision"
            ],
            "technologies": ["Python", "Scikit-learn", "SpaCy", "NLP", "TF-IDF"],
            "link": "#"
        }
    ],
    
    # UI: Skills section category cards and skill tags.
    "skills": {
        "Programming": ["Python", "SQL (MySQL)"],
        "Machine Learning": ["Regression", "Classification", "Clustering", "Ensemble Learning", "Cross Validation", "Hyperparameter Tuning"],
        "Generative AI & RAG": ["LangChain", "RAG", "Prompt Engineering", "FAISS", "BM25", "HuggingFace Transformers", "Gemini API", "Azure OpenAI", "Azure AI Search", "Azure Blob Storage"],
        "Deep Learning": ["CNN", "RNN", "LSTM", "GRU", "Transformers", "TensorFlow", "Keras"],
        "Data Science": ["EDA", "Data Preprocessing", "Feature Engineering", "Statistical Analysis", "Data Visualization"],
        "Frameworks": ["Flask", "FastAPI", "Streamlit"],
        "Libraries": ["Scikit-learn", "Pandas", "NumPy", "Matplotlib", "Seaborn", "SpaCy", "NLTK", "Librosa"],
        "DevOps": ["Docker", "Git", "GitHub"],
        "Monitoring": ["Datadog", "Graylog"]
    },

    # UI: circular profile photo in the hero section.
    "profile_photo": "profile-photo.jpeg",
}

@app.route('/')
def home():
    return render_template('index.html', data=portfolio_data)

@app.route('/projects')
def projects():
    return render_template('projects.html', data=portfolio_data)

@app.route('/contact')
def contact():
    return render_template('contact.html', data=portfolio_data)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
