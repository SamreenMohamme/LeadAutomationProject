from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import traceback

from services.enrich import get_company_info
from services.pdf_generator import generate_pdf
from services.email_service import send_email
from services.sheets_logger import log_lead

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ----------------- MODEL -----------------
class Lead(BaseModel):
    name: str
    email: EmailStr
    company: str
    website: str


# ----------------- ROUTES -----------------
@app.get("/")
def home():
    return {"message": "Backend running"}


@app.post("/lead")
async def receive_lead(data: Lead):

    try:
        print("\n🚀 STEP 1: Request received")

        # 1. Enrichment (safe fallback)
        try:
            company_info = get_company_info(data.website)
            print("✅ STEP 2: Enrichment success")
        except Exception as e:
            print("⚠️ STEP 2 FAILED:", e)
            company_info = {
                "title": "Unavailable",
                "description": "Company information could not be retrieved"
            }

        # 2. PDF generation
        try:
            pdf_file = generate_pdf(data, company_info)
            print("✅ STEP 3: PDF generated")
        except Exception as e:
            print("❌ STEP 3 FAILED:", e)
            raise

        # 3. Email sending
        try:
            send_email(data.email, pdf_file)
            print("✅ STEP 4: Email sent")
        except Exception as e:
            print("❌ STEP 4 FAILED:", e)
            raise

        # 4. Google Sheets logging
        try:
            log_lead(data, "Success")
            print("✅ STEP 5: Logged to Sheets")
        except Exception as e:
            print("❌ STEP 5 FAILED:", e)

        return {
            "status": "success",
            "message": "Workflow completed successfully",
            "file": pdf_file,
            "company_info": company_info
        }

    except Exception as e:
        print("\n🔥 FULL ERROR TRACE START 🔥")
        traceback.print_exc()
        print("🔥 FULL ERROR TRACE END 🔥\n")

        try:
            log_lead(data, "Failed")
        except Exception as log_error:
            print("LOG ERROR:", log_error)

        raise HTTPException(
            status_code=500,
            detail=str(e) or "Unknown Error"
        )