domain_data = {
    "Web Development": {
        "skills": ["HTML and CSS", "JavaScript", "React", "Node.js", "Git and GitHub"],
        "project": "Build a complete student placement portal.",
        "roles": ["Frontend Developer Intern", "Web Developer Intern", "Full-Stack Developer Intern"]
    },
    "Software Development": {
        "skills": ["Java or Python", "Data Structures", "OOP", "DBMS", "Git and GitHub"],
        "project": "Build a complete student management system.",
        "roles": ["Software Development Intern", "Java Developer Intern", "Software Engineer Trainee"]
    },
    "Data Analytics": {
        "skills": ["Python", "SQL", "Excel", "Power BI", "Data Visualization"],
        "project": "Build a student performance analytics dashboard.",
        "roles": ["Data Analyst Intern", "Business Analytics Intern", "Junior Data Analyst"]
    },
    "Machine Learning": {
        "skills": ["Python", "Statistics", "Pandas", "Scikit-learn", "Data Visualization"],
        "project": "Build a student performance prediction system.",
        "roles": ["Machine Learning Intern", "Data Science Intern", "AI Intern"]
    },
    "Cybersecurity": {
        "skills": ["Computer Networks", "Linux", "Web Security", "Python", "Security Tools"],
        "project": "Build a basic network security analyzer.",
        "roles": ["Cybersecurity Intern", "Security Analyst Intern", "SOC Analyst Intern"]
    },
    "Cloud Computing": {
        "skills": ["Linux", "Cloud Fundamentals", "AWS", "Docker", "Networking"],
        "project": "Deploy a cloud-based web application.",
        "roles": ["Cloud Intern", "Cloud Support Intern", "DevOps Intern"]
    }
}

def get_recommendations(domain, readiness_score):
    return {
        "domain_recommendation": domain_data.get(domain, domain_data["Software Development"]),
        "courses": [],
        "internships": [],
        "companies": []
    }

def get_fallback_ai_data(ml_context):
    domain = ml_context.get('domain', 'Software Development')
    readiness = ml_context.get('readiness_score', 0)
    
    level = "Foundation Building" if readiness < 65 else "Career Growth" if readiness < 85 else "Career Ready / Advanced"
    
    return {
        "summary": f"Your current profile shows a readiness score of {readiness}%. We have prepared a fallback strategy to help you advance in {domain}.",
        "priority_level": level,
        "top_priorities": ["Strengthen Core Skills", "Build Practical Projects", "Prepare for Interviews"],
        "skill_gaps": ["Check your assessment weaknesses"],
        "courses": [
            {
                "title": f"Essential {domain} Concepts",
                "platform": "Coursera",
                "skill": "Core",
                "level": "Beginner",
                "cost": "Free Audit",
                "certificate": False,
                "url": "https://www.coursera.org/"
            }
        ],
        "certifications": [
            {
                "title": f"Associate {domain} Certification",
                "provider": "Official Provider",
                "level": "Associate"
            }
        ],
        "projects": [
            {
                "title": f"Basic {domain} Project",
                "difficulty": "Beginner",
                "skills": ["Foundations"],
                "reason": "To build practical experience."
            }
        ],
        "internship_strategy": [
            "Apply to beginner-friendly roles.",
            "Use LinkedIn and campus placements."
        ],
        "job_strategy": [
            f"Junior {domain} roles",
            "Startups and Mid-size companies"
        ],
        "roadmap_30_days": [
            {"task": "Review core concepts", "reason": "Build foundation", "effort": "10h/week", "priority": "High"}
        ],
        "roadmap_60_days": [
            {"task": "Build one project", "reason": "Practical application", "effort": "10h/week", "priority": "High"}
        ],
        "roadmap_90_days": [
            {"task": "Apply for internships", "reason": "Gain experience", "effort": "5h/week", "priority": "High"}
        ],
        "extra_growth_actions": [
            "Join tech communities",
            "Attend webinars"
        ]
    }
