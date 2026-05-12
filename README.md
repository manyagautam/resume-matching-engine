# Resume Matching Engine

**Redrob AI Campus Hackathon — Individual Competition**

A 60-minute implementation that matches 10 resume datasets against 3 job descriptions using TF-IDF vectorization and cosine similarity.

## Features

- ✅ Skill normalization with alias mapping
- ✅ Deduplication of canonical skills
- ✅ TF-IDF vector computation for resumes
- ✅ Binary vectorization for job descriptions
- ✅ Cosine similarity ranking
- ✅ Top-3 candidate matching per job role

## Project Structure

```
resume-matching-engine/
├── resume_matcher.py      # Main implementation
├── README.md              # This file
└── results/
    └── submission_output.txt  # Final results for Google Form
```

## How It Works

### Step 1: Skill Normalization
- Split raw skill strings by commas
- Convert to lowercase
- Apply `SKILL_ALIASES` mapping (50+ predefined aliases)
- Discard unknown tokens

**Example:**
```
Input:  "Python, Deep-learning, pandas, matplotlib"
Output: ["python", "deep_learning", "pandas", "data_visualization"]
```

### Step 2: Deduplication
Remove duplicate canonical skills from each resume (each skill appears max once).

### Step 3: Vocabulary Construction
Build sorted, shared vocabulary from all normalized resume skills.
- Ensures consistent indexing for resume & JD vectors

### Step 4: TF-IDF Vectors (Resumes)
```
TF(skill, resume) = 1 / total_unique_skills
IDF(skill) = ln(10 / df(skill))
TF-IDF = TF × IDF
```

### Step 5: Binary Vectors (Job Descriptions)
Create binary vectors where:
- `1` = skill in required OR preferred list
- `0` = skill not required

### Step 6: Cosine Similarity & Ranking
```
Cosine(Resume, JD) = (A·B) / (|A| × |B|)
```
Rank all resumes by similarity, return top 3 per JD.

## Results

### JD-1: Kakao (Seoul) — ML Engineer
| Rank | Name | Score |
|------|------|-------|
| 1 | Sneha Patel | 0.57 |
| 2 | Karan Mehta | 0.53 |
| 3 | Arjun Sharma | 0.40 |

### JD-2: Naver (Seongnam) — Backend Engineer
| Rank | Name | Score |
|------|------|-------|
| 1 | Rahul Gupta | 0.81 |
| 2 | Ananya Krishnan | 0.28 |
| 3 | Deepika Rao | 0.19 |

### JD-3: Line (Seoul) — Frontend Engineer
| Rank | Name | Score |
|------|------|-------|
| 1 | Aditya Kumar | 0.67 |
| 2 | Priya Nair | 0.58 |
| 3 | Ananya Krishnan | 0.35 |

## Running the Code

```bash
python resume_matcher.py
```

**Output Format:**
```
JD-1 — Kakao (Seoul) (ML Engineer)
Sneha Patel(0.57), Karan Mehta(0.53), Arjun Sharma(0.40)

JD-2 — Naver (Seongnam) (Backend Engineer)
Rahul Gupta(0.81), Ananya Krishnan(0.28), Deepika Rao(0.19)

JD-3 — Line (Seoul) (Frontend Engineer)
Aditya Kumar(0.67), Priya Nair(0.58), Ananya Krishnan(0.35)
```

## Key Implementation Details

### SKILL_ALIASES
Pre-defined mapping with 50+ aliases covering:
- Programming languages (Python, Java, JavaScript, C++, Kotlin, etc.)
- ML/Data (TensorFlow, PyTorch, Scikit-learn, etc.)
- Web Frontend (React, Vue, Redux, etc.)
- Web Backend (Flask, Spring Boot, Node.js, etc.)
- Databases (SQL, MySQL, PostgreSQL, MongoDB, etc.)
- DevOps (Docker, Kubernetes, CI/CD, AWS, etc.)
- Mobile (Android, Firebase, Kotlin, etc.)
- CS Fundamentals (Algorithms, Data Structures, etc.)
- Design (UI/UX, Figma)

### Rules Enforced
✅ **Allowed:**
- Redob AI
- Standard libraries
- Internet browsing for docs

❌ **Not Allowed:**
- External libraries (numpy, pandas, sklearn)
- Other AI tools
- Solution sharing
- Modifying SKILL_ALIASES

## Scoring Criteria

| Criteria | Points | Evaluation |
|----------|--------|-----------|
| Output Accuracy | 20 | 9 results checked vs answer key |
| Redob AI Usage | 40 | Quality of multi-step prompting |
| Code Quality | 20 | Structure, readability, correctness |
| F2F Discussion | 20 | Problem statement understanding |

## Technologies

- **Language:** Python 3
- **Libraries:** math (only standard library)
- **Algorithm:** TF-IDF + Cosine Similarity
- **Time Limit:** 60 minutes

## Author Notes

This solution:
1. Breaks the problem into discrete, validatable steps
2. Validates intermediate outputs (vocabulary, TF-IDF values)
3. Uses exact SKILL_ALIASES without modification
4. Implements all formulas precisely as specified
5. Outputs results in the exact required format

---

**Submission:** Google Form + GitHub Link
**Deadline:** 60 minutes from start
