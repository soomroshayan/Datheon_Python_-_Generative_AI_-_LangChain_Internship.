from dotenv import load_dotenv
load_dotenv()

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field
from typing import List, Optional
import streamlit as st

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


class ResumeData(BaseModel):
    full_name: str = Field(..., description="Candidate's full name")
    email: Optional[str] = Field(None, description="Candidate's email address")
    phone: Optional[str] = Field(None, description="Candidate's phone number")
    location: Optional[str] = Field(None, description="City or region of the candidate")
    skills: List[str] = Field(default_factory=list, description="Technical and soft skills")
    education: List[str] = Field(default_factory=list, description="Degrees or qualifications")
    experience_years: Optional[float] = Field(None, description="Total years of work experience")
    summary: Optional[str] = Field(None, description="Brief 1-2 sentence profile summary")



def build_pdf_resume_prompt() -> str:
    return """
You are a precise resume information extractor.
Extract structured data from the attached PDF resume and strictly match the JSON schema.
If a field is not present in the PDF, use null (or an empty list for list fields). Do not guess or invent facts.

### Few-Shot Example Output
{
  "full_name": "Shayan Ali",
  "email": "mainemail11sep@gmail.com",
  "phone": "+92-318-8985862",
  "location": "Karachi, Sindh Pakistan",
  "skills": ["PHP", "Laravel", "Pyhton", "Git/Github"],
  "education": ["Intermediate in Computer Science"],
  "experience_years": 1.5,
  "summary": "Junior developer with 1.5 years of experience and foundational web skills."
}
""".strip()


def extract_from_pdf_bytes(pdf_bytes: bytes) -> ResumeData:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY Unknown error please check .env ")
    pdf_message = (
        "Extract resume information from this PDF.\n\n"
        + build_pdf_resume_prompt()
    )
    structured_llm = llm.with_structured_output(ResumeData)
    response = structured_llm.invoke([
        (
            "human",
            [
                {
                    "type": "text",
                    "text": pdf_message
                },
                {
                    "type": "media",
                    "mime_type": "application/pdf",
                    "data": pdf_bytes
                }
            ]
        )
    ])
    if not response:
        raise RuntimeError("Model se koi response wapas nahi aaya.")
    return response





# Streamlit Page Configuration
st.set_page_config(
    page_title="PDF Resume JSON Extractor",
    page_icon="📄",
    layout="centered"
)

st.title("📄 PDF Resume to Validated JSON")

st.write(
    "Upload your CV in PDF format only."
    "extract the structured JSON data."
)

# PDF File Upload
uploaded_pdf = st.file_uploader(
    "Upload Your CV (Only PDF)",
    type=["pdf"],
    accept_multiple_files=False
)

if uploaded_pdf is not None:

    st.info(f"Selected File: **{uploaded_pdf.name}**")

    if st.button("Extract Structured JSON", type="primary"):

        with st.spinner("Wait..."):

            try:
                # Extract Resume Data
                result = extract_from_pdf_bytes(
                    uploaded_pdf.getvalue()
                )

                # Convert Pydantic Model into JSON
                json_output = result.model_dump_json(indent=2)

                st.success(
                    "JSON is successfully extract and validate!"
                )

                # Display JSON
                st.subheader("Extracted Resume Data")
                st.code(json_output, language="json")

                # Download JSON File
                st.download_button(
                    label="Download JSON",
                    data=json_output,
                    file_name="resume_extracted.json",
                    mime="application/json"
                )

            except Exception as e:
                st.error(f"Error aya: {e}")

else:
    st.warning("Upload your CV in PDF format only.")




