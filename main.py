from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

resume_data = {
    "name": "Rajat Honnurmath",
    "contact": {
        "location": "Chennai, TN 600127",
        "phone": "7428447649",
        "email": "therajathonnurmath@gmail.com",
        "github": "github.com/Rajat"
    },
    "summary": "Recent AI Solution Architect graduate (CS Major in AI) with expertise in building high-performance ML/DL systems. Proven experience implementing complex models (GPT Transformer in PyTorch) and engineering secure, scalable API microservices (FastAPI/PostgreSQL at ISRO). Dedicated to algorithmic efficiency, demonstrated by a 98% model complexity reduction in research. Seeking to leverage deep LLM and backend skills to deliver innovative AI solutions.",
    "education": [
        {
            "institution": "IIITDM Kancheepuram",
            "degree": "Bachelor of Technology in Computer Science (Major in AI)",
            "location": "Chennai, TN",
            "period": "Dec. 2021 – May 2025",
            "coursework": "Data Science, Machine Learning, Operating Systems, Algorithms, Cloud Computing, IOT",
            "logo": "/static/images/iiitdm_logo.png"
        }
    ],
    "skills": {
        "languages": ["Python (Advanced)", "C++", "C", "SQL", "Prolog"],
        "backend_web": ["FastAPI", "Django", "PostgreSQL", "SQLAlchemy", "SSL/TLS", "REST APIs", "HTML", "CSS"],
        "core_competencies": ["Data Structures & Algorithms", "OOP", "System Design", "CI/CD Principles", "Scalability"],
        "tools_libraries": ["Git", "GitHub", "Docker", "Linux/Bash", "TensorFlow", "PyTorch", "NumPy", "Pandas", "OpenCV"]
    },
    "experience": [
        {
            "company": "ISRO (Indian Space Research Organisation)",
            "role": "Backend Development Intern",
            "location": "Bangalore, India",
            "period": "Dec. 2024 – Jan. 2025",
            "logo": "/static/images/isro_logo.png",
            "details": [
                "Engineered a highly scalable API microservice using Python (FastAPI) and SQLAlchemy to enable reliable access to large-scale geospatial datasets from a PostgreSQL database.",
                "Implemented secure server-side design patterns, including a three-tier access control system with SSL/TLS encryption, ensuring robust security for sensitive data retrieval.",
                "Optimized high-throughput database operations involving PostgreSQL, directly contributing to system reliability and performance in a mission-critical environment."
            ]
        },
        {
            "company": "IIITDM Kancheepuram",
            "role": "Undergraduate Researcher (Performance Engineering)",
            "location": "Chennai, TN",
            "period": "Jan. 2025 – May 2025",
            "logo": "/static/images/iiitdm_logo.png",
            "details": [
                "Spearheaded a parameter-efficiency project, reducing model complexity by 98% (compressing 25,600 weights to 355) through algorithmic optimization.",
                "Engineered a custom 'Toeplitz Dense Layer' from scratch in TensorFlow, replacing standard m x n matrices with structured (m + n - 1) components to lower computational costs.",
                "Conducted rigorous benchmarking and trade-off analysis, demonstrating a 'fail fast' and iterative approach to solving complex software problems."
            ]
        },
        {
            "company": "IIITDM Kancheepuram",
            "role": "Research Engineer Intern",
            "location": "Chennai, TN",
            "period": "May 2023 – Aug. 2023",
            "logo": "/static/images/iiitdm_logo.png",
            "details": [
                "Architected backend infrastructure and data processing pipelines for a computer vision system, ensuring seamless integration with autonomous vehicle modules."
            ]
        }
    ],
    "projects": [
        {
            "title": "GPT Transformer Implementation",
            "technologies": ["Python", "PyTorch", "OOP"],
            "link": "https://github.com/Rajat",
            "details": [
                "Implemented a Pre-trained Transformer (GPT) from scratch, demonstrating mastery of complex algorithms and data structures.",
                "Built modular components for tokenization, positional encoding, and multi-head attention mechanism, showcasing clean, maintainable object-oriented code."
            ]
        },
        {
            "title": "PER-2013 Optimization Analysis",
            "technologies": ["Python", "Scikit-Learn", "TensorFlow"],
            "link": "https://github.com/Rajat",
            "details": [
                "Built a comparative analysis framework to benchmark classical optimization algorithms (HOG+SVM) against deep learning approaches (CNN, ResNet), focusing on performance metrics and resource efficiency.",
                "Implemented a suite of feature extractors to establish reliable evaluation criteria."
            ]
        }
    ],
    "leadership": [
        {
            "role": "Organizer",
            "organization": "Esports Core, IIITDM",
            "period": "Aug. 2023 – May 2024",
            "details": [
                "Led and organized the institute's flagship Esports tournament, managing logistics and coordination for over 100 participants, fostering a collaborative and inclusive team environment."
            ]
        }
    ]
}

@app.get("/")
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "resume": resume_data})
