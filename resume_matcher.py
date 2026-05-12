"""
Resume Matching Engine
Redrob AI Campus Hackathon - Individual Competition
"""

import math
from typing import Dict, List, Tuple, Set

# SKILL_ALIASES - Use exactly as provided (do not modify)
SKILL_ALIASES = {
    # Languages
    "python": "python",
    "python3": "python",
    "java": "java",
    "javascript": "javascript",
    "javascipt": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescim": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "c": "c",
    "kotlin": "kotlin",
    
    # ML / Data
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
    
    # Web - Frontend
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
    
    # Web - Backend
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
    
    # Databases
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    
    # DevOps / Cloud
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    
    # Mobile
    "android": "android",
    "firebase": "firebase",
    
    # CS Fundamentals
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "data-structures": "data_structures",
    "competitive programming": "competitive_programming",
    
    # Design
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}

# Resume Dataset
RESUMES = {
    "01": {
        "name": "Arjun Sharma",
        "skills": "Python, MachineLearning, SQL, pandas, numpy, Deep-learning"
    },
    "02": {
        "name": "Priya Nair",
        "skills": "JavaScript, Reacts, Node.JS, MongoDB, REST api, HTML/CSS"
    },
    "03": {
        "name": "Rahul Gupta",
        "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernetes"
    },
    "04": {
        "name": "Sneha Patel",
        "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"
    },
    "05": {
        "name": "Vikram Singh",
        "skills": "C++, Algorithms, Data Structure, competitive programming, python"
    },
    "06": {
        "name": "Ananya Krishnan",
        "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"
    },
    "07": {
        "name": "Karan Mehta",
        "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"
    },
    "08": {
        "name": "Deepika Rao",
        "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"
    },
    "09": {
        "name": "Aditya Kumar",
        "skills": "Reactjs, TypeScript, GraphQL, redux, tailwind, nodejs, jest"
    },
    "10": {
        "name": "Meera Iyer",
        "skills": "python, R, statistics, ML, regression, clustering, Power-BI"
    }
}

# Job Descriptions
JOB_DESCRIPTIONS = {
    "JD-1": {
        "company": "Kakao (Seoul)",
        "role": "ML Engineer",
        "required": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization",
        "preferred": "NLP, BERT, Feature Engineering, Statistics"
    },
    "JD-2": {
        "company": "Naver (Seongnam)",
        "role": "Backend Engineer",
        "required": "Java, Spring Boot, MySql, PostgreSQL, Microservices, Docker, Kubernetes",
        "preferred": "REST API, CI/CD, Redis"
    },
    "JD-3": {
        "company": "Line (Seoul)",
        "role": "Frontend Engineer",
        "required": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS",
        "preferred": "Node.js, GraphQL, Redux, Jest, AWS"
    }
}


def normalize_skills(skills_str: str) -> List[str]:
    """
    Step 1: Normalize skills by:
    - Splitting on commas
    - Lowercase
    - Applying alias mapping
    - Removing unknown tokens
    """
    # Split by commas and clean
    raw_skills = [s.strip() for s in skills_str.split(",")]
    
    normalized = []
    for skill in raw_skills:
        # Lowercase
        skill_lower = skill.lower()
        
        # Apply alias mapping
        if skill_lower in SKILL_ALIASES:
            canonical_skill = SKILL_ALIASES[skill_lower]
            normalized.append(canonical_skill)
        # If not in alias map, discard (unknown token)
    
    return normalized


def deduplicate_skills(skills: List[str]) -> List[str]:
    """
    Step 2: Remove duplicate canonical skills from each resume
    """
    return list(dict.fromkeys(skills))  # Preserve order, remove duplicates


def build_vocabulary(all_resumes: Dict[str, Dict]) -> List[str]:
    """
    Step 3: Create shared vocabulary from all normalized, deduplicated resume skills
    - Sort alphabetically
    - Use same order for resume & JD vectors
    """
    all_skills = set()
    
    for resume_id, resume_data in all_resumes.items():
        skills = normalize_skills(resume_data["skills"])
        skills = deduplicate_skills(skills)
        all_skills.update(skills)
    
    vocabulary = sorted(list(all_skills))
    return vocabulary


def compute_tf(skill: str, resume_skills: List[str]) -> float:
    """
    TF = count(skill in resume) / total unique skills in resume
    After deduplication: TF = 1 / N (where N = unique skills count)
    """
    unique_count = len(resume_skills)
    if unique_count == 0:
        return 0.0
    return 1.0 / unique_count


def compute_idf(skill: str, all_resumes: Dict[str, Dict], vocab_count: int = 10) -> float:
    """
    IDF = ln(10 / df(skill))
    where df(skill) = number of resumes containing the skill
    Total resumes = 10
    """
    df = 0
    for resume_id, resume_data in all_resumes.items():
        skills = normalize_skills(resume_data["skills"])
        skills = deduplicate_skills(skills)
        if skill in skills:
            df += 1
    
    if df == 0:
        return 0.0
    
    # IDF = ln(10 / df)
    idf = math.log(vocab_count / df)
    return idf


def build_resume_vectors(all_resumes: Dict[str, Dict], vocabulary: List[str]) -> Dict[str, List[float]]:
    """
    Step 4: Compute TF-IDF vectors for all resumes
    """
    vectors = {}
    
    for resume_id, resume_data in all_resumes.items():
        skills = normalize_skills(resume_data["skills"])
        skills = deduplicate_skills(skills)
        
        vector = []
        for skill in vocabulary:
            tf = compute_tf(skill, skills) if skill in skills else 0.0
            idf = compute_idf(skill, all_resumes, len(all_resumes))
            tf_idf = tf * idf
            vector.append(tf_idf)
        
        vectors[resume_id] = vector
    
    return vectors


def build_jd_vectors(job_descriptions: Dict[str, Dict], vocabulary: List[str]) -> Dict[str, List[int]]:
    """
    Step 5: Create binary vectors for JDs
    1 if skill is in required or preferred, 0 otherwise
    """
    vectors = {}
    
    for jd_id, jd_data in job_descriptions.items():
        # Combine required and preferred skills
        all_jd_skills = jd_data["required"] + ", " + jd_data["preferred"]
        skills = normalize_skills(all_jd_skills)
        skills = deduplicate_skills(skills)
        
        vector = []
        for skill in vocabulary:
            vector.append(1 if skill in skills else 0)
        
        vectors[jd_id] = vector
    
    return vectors


def cosine_similarity(vector_a: List[float], vector_b: List[int]) -> float:
    """
    Cosine Similarity = (A · B) / (|A| × |B|)
    A = Resume TF-IDF vector
    B = JD binary vector
    """
    dot_product = sum(a * b for a, b in zip(vector_a, vector_b))
    
    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))
    
    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0
    
    return dot_product / (magnitude_a * magnitude_b)


def rank_candidates(resume_vectors: Dict[str, List[float]], 
                    jd_vector: List[int],
                    resumes: Dict[str, Dict]) -> List[Tuple[str, str, float]]:
    """
    Calculate similarity for all resumes against a JD
    Return top 3 ranked candidates
    """
    scores = []
    
    for resume_id, resume_vector in resume_vectors.items():
        similarity = cosine_similarity(resume_vector, jd_vector)
        name = resumes[resume_id]["name"]
        scores.append((resume_id, name, similarity))
    
    # Sort by score descending, then by name ascending (tiebreaker)
    scores.sort(key=lambda x: (-x[2], x[1]))
    
    # Return top 3
    return scores[:3]


def main():
    print("=" * 80)
    print("RESUME MATCHING ENGINE - REDOB AI HACKATHON")
    print("=" * 80)
    print()
    
    # Step 1: Normalize Skills
    print("STEP 1: NORMALIZING SKILLS")
    print("-" * 80)
    sample_resume_id = "01"
    raw_skills = RESUMES[sample_resume_id]["skills"]
    normalized = normalize_skills(raw_skills)
    print(f"Resume {sample_resume_id} ({RESUMES[sample_resume_id]['name']}):")
    print(f"  Raw:        {raw_skills}")
    print(f"  Normalized: {', '.join(normalized)}")
    print()
    
    # Step 2: Build Vocabulary
    print("STEP 2: BUILDING VOCABULARY")
    print("-" * 80)
    vocabulary = build_vocabulary(RESUMES)
    print(f"Vocabulary size: {len(vocabulary)} unique skills")
    print(f"Skills: {', '.join(vocabulary[:10])}... (showing first 10)")
    print()
    
    # Step 3: Build Resume TF-IDF Vectors
    print("STEP 3: COMPUTING RESUME TF-IDF VECTORS")
    print("-" * 80)
    resume_vectors = build_resume_vectors(RESUMES, vocabulary)
    print(f"Created {len(resume_vectors)} resume vectors")
    print()
    
    # Step 4: Build JD Binary Vectors
    print("STEP 4: BUILDING JD BINARY VECTORS")
    print("-" * 80)
    jd_vectors = build_jd_vectors(JOB_DESCRIPTIONS, vocabulary)
    print(f"Created {len(jd_vectors)} JD vectors")
    print()
    
    # Step 5: Compute Similarities & Rank
    print("STEP 5: COMPUTING COSINE SIMILARITY & RANKING")
    print("=" * 80)
    print()
    
    results = {}
    
    for jd_id, jd_data in JOB_DESCRIPTIONS.items():
        jd_vector = jd_vectors[jd_id]
        top_3 = rank_candidates(resume_vectors, jd_vector, RESUMES)
        results[jd_id] = top_3
        
        print(f"{jd_id} — {jd_data['company']} ({jd_data['role']})")
        for rank, (resume_id, name, score) in enumerate(top_3, 1):
            print(f"  {rank}. {name}({score:.2f})")
        print()
    
    print("=" * 80)
    print("OUTPUT FORMAT FOR SUBMISSION")
    print("=" * 80)
    print()
    
    for jd_id in ["JD-1", "JD-2", "JD-3"]:
        top_3 = results[jd_id]
        jd_data = JOB_DESCRIPTIONS[jd_id]
        output_line = ", ".join([f"{name}({score:.2f})" for _, name, score in top_3])
        print(f"{jd_id} — {jd_data['company']} ({jd_data['role']})")
        print(f"{output_line}")
        print()


if __name__ == "__main__":
    main()
