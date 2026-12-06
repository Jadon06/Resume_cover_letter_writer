from pydantic import BaseModel, EmailStr, Field
from typing import Literal, Annotated
from datetime import datetime
from pathlib import Path
from pydantic import BaseModel, FilePath, AfterValidator

def is_pdf_file(path: Path) -> Path:
    with path.open("rb") as f:
        header = f.read(5)
    if header != b"%PDF-":
        raise ValueError("File is not a PDF (invalid file signature)")
    return path

PdfFile = Annotated[FilePath, AfterValidator(is_pdf_file)]

class upload_data(BaseModel):
    email: EmailStr
    highlights: Literal[ "Technical Skills",
                    "Soft Skills",
                    "Professional Skills",
                    "Leadership",
                    "Communication Skills",
                    "Problem-Solving",
                    "Analytical Skills",
                    "Industry Knowledge",
                    "Work Experience",
                    "Academic Achievements",
                    "Educational Background",
                    "Personal Projects",
                    "Technical Projects",
                    "Certifications",
                    "Achievements & Accomplishments",
                    "Quantifiable Results",
                    "Transferable Skills",
                    "Teamwork & Collaboration",
                    "Project Management",
                    "Research Experience",
                    "Creativity & Innovation",
                    "Adaptability",
                    "Professional Development",
                    "Business Acumen",
                    "Relevant Coursework",
                    "Entrepreneurial Experience",
                    "Volunteer Experience",
                    "Industry Passion & Interest",
                    "Work Ethic & Reliability",
                    "Career Potential"
                ]
    resume: PdfFile