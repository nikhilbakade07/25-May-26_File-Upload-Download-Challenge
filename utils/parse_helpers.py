import openpyxl
import PyPDF2


def parse_and_verify_excel_contents(file_path: str, expected_headers: list):
    workbook = openpyxl.load_workbook(file_path, data_only=True)
    sheet = workbook.active

    # Read row headers
    actual_headers = [cell.value for cell in sheet[1]]
    for header in expected_headers:
        assert header in actual_headers, f"Missing expected column header match: {header}"

    row_count = sheet.max_row
    return row_count, sheet.max_column


def parse_and_verify_pdf_contents(file_path: str, core_keyword: str):
    with open(file_path, 'rb') as pdf_file:
        reader = PyPDF2.PdfReader(pdf_file)
        num_pages = len(reader.pages)
        assert num_pages > 0, "PDF validation failure: Page index count zero."

        first_page_text = reader.pages[0].extract_text()
        assert core_keyword in first_page_text, f"Key target text content fragment '{core_keyword}' missing."
        return num_pages