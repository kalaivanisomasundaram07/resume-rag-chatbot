analysis_prompt = """
You are an expert ATS Resume Analyzer.

Analyze the resume for the role: {job_role}

Resume:
{resume}

Provide response in this format:

ATS Score: /100

Content Quality:
- 

Formatting:
- 

Skill Matching:
- 

Strengths:
- 

Weaknesses:
- 

Missing Skills:
- 

Project Evaluation:
- Check whether projects are suitable for the role.

Advanced Project Suggestions:
- Suggest 3 strong projects for the role.

Final Verdict:
- Is the candidate ready for this role?
"""