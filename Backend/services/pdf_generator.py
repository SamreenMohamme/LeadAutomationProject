from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.pagesizes import A4
import os


def generate_pdf(data, company_info):

    file_path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "lead_report.pdf"
    )

    doc = SimpleDocTemplate(
        file_path,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    elements = []

    # -------- TITLE --------
    elements.append(
        Paragraph(
            "Lead Audit Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 25))

    # -------- PROSPECT DETAILS --------
    elements.append(
        Paragraph(
            "Prospect Details",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 10))

    table_data = [
        ["Field", "Value"],
        ["Name", data.name],
        ["Email", data.email],
        ["Company", data.company],
        ["Website", data.website]
    ]

    table = Table(
        table_data,
        colWidths=[120, 350]
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2F5597")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 12)
    ]))

    elements.append(table)
    elements.append(Spacer(1, 25))

    # -------- COMPANY OVERVIEW --------
    elements.append(
        Paragraph(
            "Company Overview",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 10))

    title = company_info.get(
        "title",
        "No title available"
    )

    description = company_info.get(
        "description",
        "No description available"
    )

    elements.append(
        Paragraph(
            f"<b>{title}</b>",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 8))

    elements.append(
        Paragraph(
            description,
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 25))

    # -------- RECOMMENDATIONS --------
    elements.append(
        Paragraph(
            "Recommendations",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 10))

    combined_text = f"{title} {description}".lower()

    if any(word in combined_text for word in
           ["ai", "artificial intelligence", "machine learning"]):

        recommendations = [
            "Focus on AI product adoption strategies.",
            "Create technical content for customer education.",
            "Track user engagement analytics."
        ]

    elif any(word in combined_text for word in
             ["network", "media", "tv", "shows", "streaming"]):

        recommendations = [
            "Strengthen digital outreach campaigns.",
            "Improve customer acquisition workflows.",
            "Use analytics to identify growth opportunities."
        ]

    else:
        recommendations = [
            "Improve online visibility and customer engagement.",
            "Explore workflow automation opportunities.",
            "Consider personalized outreach and analytics."
        ]

    for item in recommendations:
        elements.append(
            Paragraph(
                f"• {item}",
                styles["Normal"]
            )
        )

    elements.append(Spacer(1, 20))

    # -------- FOOTER --------
    footer_style = ParagraphStyle(
        "FooterStyle",
        parent=styles["Italic"],
        fontSize=8,
        leading=12,
        alignment=1
    )

    elements.append(
        Paragraph(
            "Generated Automatically<br/>by Lead Automation System",
            footer_style
        )
    )

    doc.build(elements)

    return "lead_report.pdf"