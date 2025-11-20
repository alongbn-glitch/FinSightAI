from pathlib import Path
from cvs.crew import RestaurantInsightsCrew


def markdown_to_pdf(md_path="report.md", pdf_path="report.pdf"):
    # Optional: convert markdown to PDF if pandoc exists
    try:
        import pypandoc
        pypandoc.convert_file(md_path, "pdf", outputfile=pdf_path)
        print("PDF created:", pdf_path)
    except Exception as e:
        print("Pandoc/pypandoc not available. PDF skipped.")
        print("Error:", e)


if __name__ == "__main__":
    # project root = .../cv_crew
    ROOT = Path(__file__).resolve().parents[3]

    excel_path = ROOT / "cvs" / "knowledge" / "restaurant_financials_3y_realistic.xlsx"

    crew = RestaurantInsightsCrew().crew()
    result = crew.kickoff(inputs={"file_path": str(excel_path)})

    # tasks.yaml מגדיר output_file=report.md, אבל נשמור גם פה
    report_md = result.raw
    (ROOT / "report.md").write_text(report_md, encoding="utf-8")

    markdown_to_pdf(str(ROOT / "report.md"), str(ROOT / "report.pdf"))
    print("Done. Files saved in project root: report.md (+ report.pdf if pandoc exists)")
