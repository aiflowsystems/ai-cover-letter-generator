# AI Cover Letter Generator

An AI-powered automation tool that generates professional, job-specific cover letters from a resume and a job description using OpenAI.

## Features

- Reads resume data from a text file
- Reads job descriptions from a text file
- Uses OpenAI to generate tailored cover letters
- Automatically saves generated cover letters
- Creates dated output files for organization
- Simple and reusable workflow

## Technologies Used

- Python
- OpenAI API
- File Handling
- Prompt Engineering
- Text Automation

## Workflow

1. Read `resume.txt`
2. Read `job_description.txt`
3. Send both files to OpenAI
4. Generate a professional cover letter
5. Save the result to a dated text file

## Example Files

```text
resume.txt
job_description.txt
cover_letter_2026-05-25.txt
```

## Project Structure

```text
ai-cover-letter-generator/
│
├── main.py
├── README.md
├── .gitignore
├── resume_example.txt
└── job_description_example.txt
```

## Future Improvements

- PDF resume support
- Multiple cover letter styles
- Cover letter templates
- Batch processing for multiple jobs
- ATS-friendly optimization
- Email delivery integration

## Example Use Cases

- Applying for remote jobs
- Freelance proposals
- Internship applications
- Career transitions
- Job search automation

## Author

Built by aiflowsystems