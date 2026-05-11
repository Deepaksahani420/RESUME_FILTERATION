import math
import collections
import re

Define the SKILL_ALIASES dictionary
SKILL_ALIASES = {
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",
    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics",
    "stats": "statistics",
    "regression": "regression",
    "clustering": "clustering",
    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",
    "pandas": "pandas",
    "numpy": "numpy",
    "react": "react",
    "reacts": "react",
    "reactjs": "react",
    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",
    "redux": "redux",
    "tailwind": "tailwind",
    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",
    "jest": "jest",
    "graphql": "graphql",
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot",
    "springboot": "spring_boot",
    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",
    "microservices": "microservices",
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    "android": "android",
    "firebase": "firebase",
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma"
}

Define the function to normalize skills
def normalize_skills(skills):
    normalized_skills = []
    for skill in skills.split(','):
        skill = skill.strip().lower()
        for alias, canonical in SKILL_ALIASES.items():
            if skill == alias:
                skill = canonical
                break
        if skill in SKILL_ALIASES.values():
            normalized_skills.append(skill)
    return list(set(normalized_skills))

Define the function to compute TF-IDF vectors
def computetfidf(resumes):
    tfidfvectors = []
    for resume in resumes:
        skills = normalize_skills(resume['skills'])
        tfidfvector = {}
        for skill in skills:
            tf = 1 / len(skills)
            idf = math.log(10 / sum(1 for r in resumes if skill in normalize_skills(r['skills'])))
            tfidfvector[skill] = tf * idf
        tfidfvectors.append(tfidfvector)
    return tfidfvectors

Define the function to calculate cosine similarity
def calculatecosinesimilarity(vector1, vector2):
    dot_product = sum(vector1.get(skill, 0) * vector2.get(skill, 0) for skill in set(vector1) | set(vector2))
    magnitude1 = math.sqrt(sum(value  2 for value in vector1.values()))
    magnitude2 = math.sqrt(sum(value  2 for value in vector2.values()))
    return dot_product / (magnitude1 * magnitude2)

Define the function to rank and output results
def rankandoutput(resumes, job_descriptions):
    tfidfvectors = computetfidf(resumes)
    results = []
    for jobdescription in jobdescriptions:
        jobskills = normalizeskills(job_description['skills'])
        jobvector = {skill: 1 for skill in jobskills}
        scores = []
        for i, tfidfvector in enumerate(tfidfvectors):
            score = calculatecosinesimilarity(tfidfvector, job_vector)
            scores.append((resumes[i]['name'], score))
        scores.sort(key=lambda x: x[1], reverse=True)
        results.append((job_description['name'], scores[:3]))
    return results

Define the resumes and job descriptions
resumes = [
    {'name': 'Arjun Sharma', 'skills': 'Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning'},
    {'name': 'Priya Nair', 'skills': 'JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS'},
    {'name': 'Rahul Gupta', 'skills': 'Java, Spring Boot, MySql, Microservices, Docker, kubernates'},
    {'name': 'Sneha Patel', 'skills': 'Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib'},
    {'name': 'Vikram Singh', 'skills': 'C++, Algoritms, Data Structure, competitive programming, python'},
    {'name': 'Ananya Krishnan', 'skills': 'javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD'},
    {'name': 'Karan Mehta', 'skills': 'Python, Sklearn, XGboost, feature engineering, SQL, tableau'},
    {'name': 'Deepika Rao', 'skills': 'Java, Android, Kotlin, Firebase, REST, UI/UX, figma'},
    {'name': 'Aditya Kumar', 'skills': 'Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest'},
    {'name': 'Meera Iyer', 'skills': 'python, R, statistics, ML, regression, clustering, Power-BI'}
]

job_descriptions = [
    {'name': 'Kakao (ML Engineer)', 'skills': 'Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization'},
    {'name': 'Naver (Backend Engineer)', 'skills': 'Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes'},
    {'name': 'Line (Frontend Engineer)', 'skills': 'JavaScript, React, Vue, TypeScript, REST API, HTML/CSS'}
]

Run the code
results = rankandoutput(resumes, job_descriptions)
for job, scores in results:
    print(f'{job}:')
    for name, score in scores:
        print(f'  {name}: {score:.2f}')