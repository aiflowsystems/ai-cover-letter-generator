from openai import OpenAI
from datetime import datetime

client = OpenAI(
    api_key="YOUR_API_KEY"
)

current_date = datetime.now().strftime("%Y-%m-%d")

output_filename = f"cover_letter_{current_date}.txt"

with open("resume.txt", "r", encoding="utf-8") as file:
    resume_text = file.read()

with open("job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "user",
            "content": f"""
Write a professional cover letter based on this resume and job description.

Resume:
{resume_text}

Job Description:
{job_description}
"""
        }
    ]
)

cover_letter = response.choices[0].message.content

with open(output_filename, "w", encoding="utf-8") as file:
    file.write(cover_letter)