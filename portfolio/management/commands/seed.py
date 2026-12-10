from django.core.management.base import BaseCommand

from portfolio.models import Profile, Project, Publication, Service, Skill

GH = "https://github.com/sajjadcse05/"

PROFILE = dict(
    name="Md Sajjad Hossain",
    title="CSE / IT Engineer · Django Web Developer",
    intro=("I build fast, reliable websites with Python and Django, from library systems to an "
           "AI-powered freelance marketplace. I also do research in machine learning and data analysis."),
    about=("Hi! I'm Md Sajjad Hossain, a CSE / IT engineer who loves making websites with Django.\n\n"
           "I enjoy taking an idea and turning it into a working web application: designing the database, "
           "writing the backend logic in Django, and building a clean front-end on top. Besides Django, I "
           "build front-ends with HTML, CSS, JavaScript and React, and full-stack apps with the MERN stack.\n\n"
           "Outside of web development I'm interested in data analysis and machine learning, and I've "
           "co-authored research papers on deep learning, explainable AI and cybersecurity. I also share "
           "what I learn as a content creator."),
    github="https://github.com/sajjadcse05",
    linkedin="https://www.linkedin.com/in/mdsajjad05",
    youtube="https://www.youtube.com/@iamsajjadhossain",
    twitter="https://x.com/mdsajjad05",
    facebook="https://www.facebook.com/mdsajjad05",
    email="sajjadhossaincse05@gmail.com",
)

# (title, slug, category, summary, description, tech, repo, featured[, live demo URL])
PROJECTS = [
    ("Gigframe – AI-powered Freelance Marketplace", "gigframe", "Django",
     "A Django freelance marketplace with gigs, jobs, contracts, chat and an AI engine.",
     "Gigframe is a full freelance marketplace built with Django. It is organised into separate apps "
     "for gigs, job posts, contracts, real-time chat, notifications, customer support and an admin panel, "
     "plus an AI engine module that powers smart features on the platform.",
     "Django, Python, AI, HTML, CSS", "Gigframe-An-AI-powered-Freelance-Marketplace", True,
     "https://gigframe-ai-freelance-marketplace.vercel.app/"),
    ("Library Management System", "library-management-system", "Django",
     "A Django web app for managing a library's books and records.",
     "A library management system built with Django. It uses Django models, templates and static files "
     "to manage the library's books and records through a web interface.",
     "Django, Python, SQLite, HTML, CSS", "Library-Management-System-Django", True),
    ("ClimateX – Real-Time Weather", "climatex-weather", "Frontend",
     "Real-time weather updates, forecasts, air quality, UV index and interactive maps.",
     "ClimateX is a weather application that gives real-time updates, forecasts and detailed metrics like "
     "temperature, humidity and wind speed. It also tracks air quality and the UV index, has interactive "
     "location maps, light/dark themes, and a responsive, accessibility-focused design. Data comes from "
     "the OpenWeather API.",
     "Next.js, React, TypeScript, Tailwind CSS, Recharts, Leaflet", "ClimateX-Weather-MERN", True,
     "https://climate-x-weather-mern.vercel.app/"),
    ("E-commerce Store (Django)", "ecom-django", "Django",
     "An online shop website built with Django.",
     "An e-commerce website built with Django, with a home app, product images and a SQLite database.",
     "Django, Python, HTML, CSS", "ecom", False),
    ("E-commerce Management System", "ecommerce-management-mern", "Full Stack",
     "A full-stack e-commerce management system with a separate client and server.",
     "A full-stack e-commerce management system built on the MERN stack, split into a React client "
     "and a Node.js / Express server.",
     "MongoDB, Express, React, Node.js", "ECommerce-Management-System-MERN", False),
    ("Music Player", "music-player", "Frontend",
     "A sleek, glassmorphic music player with playlist, scrubber and volume control.",
     "A modern, responsive music player built with plain HTML, CSS and JavaScript. It has play, pause, "
     "next and previous controls, live track info and timing, a seekable progress bar, a smart volume "
     "slider, a clickable playlist and automatic play of the next track.",
     "HTML, CSS, JavaScript", "CodeAlpha_Music_System_Frontend", False),
    ("Calculator", "calculator", "Frontend",
     "A precise, keyboard-friendly calculator with a live result preview.",
     "A responsive calculator with a dark neumorphic design. It has a two-line display, live result "
     "preview while you type, full keyboard support, smart decimal handling and fixes for floating-point "
     "rounding errors (0.1 + 0.2 = 0.3).",
     "HTML, CSS Grid, JavaScript", "CodeAlpha_Calculator_Frontend", False),
    ("Edutech", "edutech", "Frontend",
     "A multi-page education website with home, courses, about and contact pages.",
     "A static education website with separate home, courses, about and contact pages, each with its "
     "own styling.",
     "HTML, CSS", "Edutech", False),
]

PUBLICATIONS = [
    dict(title="Company-Specific Deep Learning Models for Next-Day Stock Price Prediction: A Comparative Study",
         venue="IEEE CSDE 2026", place="Cox's Bazar, Bangladesh", dates="1–3 Nov 2026", first_author=True,
         summary=("Compares GRU, CNN-GRU, CNN-LSTM and an encoder-only Transformer, each trained separately for "
                  "14 Dhaka Stock Exchange companies on daily prices from 2012 to 2025."),
         key_result=("The Transformer had the lowest error for 10 of the 14 companies and GRU for the other 4, "
                     "while directional accuracy stayed under 50% for 9 companies."),
         tags="Deep Learning, Time Series, Dhaka Stock Exchange",
         authors="Md Sajjad Hossain, Md Hasibul Islam, Gazi Mubtasim Tousif Nuhan"),
    dict(title=("Beyond Point Accuracy: Regime-Conditional SHAP and Walk-Forward Validation for Australian "
                "GDP Growth Forecasting"),
         venue="ICISET 2026", place="Chittagong, Bangladesh", dates="8–10 Nov 2026", first_author=True,
         summary=("Compares six forecasting models for Australian GDP growth over 56 walk-forward folds, and uses "
                  "regime-conditional SHAP to see how each model behaves in calm periods and in crises."),
         key_result=("No model was significantly better than the others after Holm correction, and tree-model "
                     "errors rose 9–14× during COVID-19."),
         tags="Time Series, Explainable AI, Macroeconomics",
         authors="Md Sajjad Hossain, Sadia Sultana Deya"),
    dict(title="Robust Ransomware Detection Through Cross-Family Evaluation and Behavioral Feature Analysis",
         venue="IEEE CSDE 2026", place="Cox's Bazar, Bangladesh", dates="1–3 Nov 2026",
         summary=("Evaluates seven classifiers on 15,638 Windows samples with cross-family and "
                  "leave-one-family-out testing, to see how detectors handle ransomware families they "
                  "have never seen."),
         key_result=("Gradient Boosting dropped only 1.8 F1 points on unseen families; dynamic behavioural "
                     "features caught 95% of them versus 16% for static features."),
         tags="Cybersecurity, Machine Learning, Explainable AI",
         authors=("Gazi Mubtasim Tousif Nuhan, Md Alomgir Hossain, Md Sajjad Hossain, Afsana Akter, "
                  "Soyad Adnan Hossain Pranto, Shahi Pervez Pulok")),
    dict(title=("An Explainable AI-Based Framework for Cardiovascular Disease Detection and Risk Prediction "
                "Using Machine Learning"),
         venue="IEEE CSDE 2026", place="Cox's Bazar, Bangladesh", dates="1–3 Nov 2026",
         summary=("A single pipeline that detects heart disease and predicts a continuous risk score from a "
                  "1,035-patient dataset, fixes a target-leakage problem in earlier work, and explains "
                  "predictions with SHAP and LIME."),
         key_result=("ExtraTrees reached 97.65% cross-validated accuracy; Linear Regression was the best "
                     "risk-score model (CV R² 0.979)."),
         tags="Healthcare AI, ExtraTrees, SHAP & LIME",
         authors=("Gazi Mubtasim Tousif Nuhan, Md Alomgir Hossain, Md Sajjad Hossain, "
                  "Soyad Adnan Hossain Pranto, Abdullahi Saylici Hussein")),
    dict(title=("Design and Implementation of a Cost-Effective Multi-Sensor Smart Helmet for a Real-Time "
                "Rider Safety Monitoring System"),
         venue="BIDA 2026", place="Bengaluru, India", dates="11–12 Apr 2026",
         summary=("An Arduino-based helmet that detects crashes, alcohol, overheating, fatigue and whether the "
                  "helmet is worn, and sends the rider's GPS location by SMS. Everything runs on the device, "
                  "so no internet is needed."),
         key_result="95.4% overall accuracy with a 166 ms response time, for about 6,459 BDT in parts (lab-tested).",
         tags="Embedded Systems, IoT, Road Safety",
         authors=("Nishat Salsabil Anisha, Md Alomgir Hossain, Ariful Haque Minhaj, Farhatul Hasan Shahil, "
                  "Amena Afrin Alo, Gazi Mubtasim Tousif Nuhan, Md Sajjad Hossain, Sadia Sultana Deya, "
                  "Afsana Akter, Jannatul Ferdusi Tania")),
]

SERVICES = [
    ("Django Development", "Full websites and web apps with Django: models, views, admin, auth and forms."),
    ("REST APIs", "Clean APIs that connect your backend to web and mobile front-ends."),
    ("Frontend", "Responsive interfaces with HTML, CSS, JavaScript, React and Next.js."),
    ("Full-stack MERN", "End-to-end apps with MongoDB, Express, React and Node.js."),
    ("Databases", "Designing data models with SQLite, PostgreSQL and MongoDB."),
    ("ML & Research", "Data analysis and machine-learning research, from experiments to papers."),
]

SKILLS = ["Python", "Django", "JavaScript", "React", "HTML", "CSS", "TypeScript", "Next.js",
          "Node.js", "Express", "MongoDB", "SQLite", "Tailwind CSS", "Git & GitHub",
          "Data Analysis", "Machine Learning"]


class Command(BaseCommand):
    help = "Load Md Sajjad Hossain's portfolio content. Use --reset to replace everything first."

    def add_arguments(self, parser):
        parser.add_argument("--reset", action="store_true", help="Delete existing content first.")

    def handle(self, *args, reset=False, **options):
        if reset:
            for model in (Project, Skill, Publication, Service):
                model.objects.all().delete()

        profile = Profile.objects.first()
        if profile is None:
            Profile.objects.create(**PROFILE)
        elif reset:
            for k, v in PROFILE.items():
                setattr(profile, k, v)
            profile.save()

        for i, (title, slug, cat, summary, desc, tech, repo, featured, *live) in enumerate(PROJECTS):
            Project.objects.update_or_create(slug=slug, defaults=dict(
                title=title, category=cat, summary=summary, description=desc, tech_stack=tech,
                link=GH + repo, live_url=live[0] if live else "", featured=featured, order=i,
            ))
        for i, data in enumerate(PUBLICATIONS):
            Publication.objects.update_or_create(title=data["title"], defaults=dict(data, order=i))
        for i, (title, desc) in enumerate(SERVICES):
            Service.objects.update_or_create(title=title, defaults=dict(description=desc, order=i))
        for i, name in enumerate(SKILLS):
            Skill.objects.update_or_create(name=name, defaults=dict(order=i))
        self.stdout.write(self.style.SUCCESS(
            f"Loaded profile, {len(PROJECTS)} projects, {len(PUBLICATIONS)} publications, "
            f"{len(SERVICES)} services and {len(SKILLS)} skills."))
