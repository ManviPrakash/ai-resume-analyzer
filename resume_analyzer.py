# resume_analyzer.py
# Simple AI Resume Analyzer (Terminal Based)
# Author: Manvi

def load_text(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return file.read().lower()


def extract_skills(text, skill_list):
    found = []
    for skill in skill_list:
        if skill in text:
            found.append(skill)
    return found


def skill_frequency(text, skill_list):
    freq = {}
    for skill in skill_list:
        freq[skill] = text.count(skill)
    return freq


def analyze_resume():
    resume_text = load_text("sample_resume.txt")
    job_text = load_text("job_description.txt")

    skills = [
        "python", "java", "javascript", "sql", "html", "css",
        "git", "api", "machine learning", "data analysis",
        "nlp", "cloud", "problem solving", "teamwork"
    ]

    resume_skills = extract_skills(resume_text, skills)
    job_skills = extract_skills(job_text, skills)

    matched_skills = list(set(resume_skills) & set(job_skills))
    missing_skills = list(set(job_skills) - set(resume_skills))

    if len(job_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = (len(matched_skills) / len(job_skills)) * 100

    frequency = skill_frequency(resume_text, skills)

    # Strongest skill
    strongest_skill = max(frequency, key=frequency.get)

    # Output text (for terminal + file)
    output = []
    output.append("========== AI RESUME ANALYSIS ==========\n")
    output.append(f"Match Percentage: {round(match_percentage, 2)}%\n")

    output.append("\nMatched Skills:\n")
    for skill in matched_skills:
        output.append(f"- {skill}\n")

    output.append("\nMissing Skills:\n")
    for skill in missing_skills:
        output.append(f"- {skill}\n")

    output.append("\nSkill Frequency in Resume:\n")
    for skill, count in frequency.items():
        output.append(f"- {skill}: {count} time(s)\n")

    output.append(f"\nStrongest Skill: {strongest_skill}\n")

    if match_percentage >= 75:
        output.append("\nAI Feedback: Strong resume match.\n")
    elif match_percentage >= 50:
        output.append("\nAI Feedback: Moderate match. Improve missing skills.\n")
    else:
        output.append("\nAI Feedback: Low match. Significant improvement needed.\n")

    output.append("\n=======================================\n")

    # Print to terminal
    for line in output:
        print(line, end="")

    # Save to file
    with open("analysis_result.txt", "w", encoding="utf-8") as file:
        file.writelines(output)


if __name__ == "__main__":
    analyze_resume()
