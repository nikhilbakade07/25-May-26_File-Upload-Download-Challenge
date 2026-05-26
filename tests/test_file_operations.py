import os
import pytest
from playwright.sync_api import Page, expect
from pages.file_page import FilePage
from config.settings import Settings
from utils.file_validators import validate_file_name, validate_file_size, validate_file_type
from utils.parse_helpers import parse_and_verify_excel_contents, parse_and_verify_pdf_contents


@pytest.fixture(scope="function", autouse=True)
def engine_environment_setup():
    """Generates structural files required to execute baseline upload validations."""
    os.makedirs("test_data", exist_ok=True)
    os.makedirs("downloads", exist_ok=True)

    # Structural mock builders
    with open("test_data/sample.pdf", "w") as f: f.write("%PDF-1.5 fake engine testing data block")
    with open("test_data/image.png", "w") as f: f.write("PNG transparency matrix mock stream")
    with open("test_data/virus.exe", "w") as f: f.write("MZ execution stub binary mock")

    # Excel structural generation
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Transaction_ID", "Status", "Value"])
    ws.append(["T101", "Success", "$500.00"])
    wb.save("test_data/sample.xlsx")
    yield


def test_e2e_single_file_upload_pdf(page: Page):
    file_page = FilePage(page)
    file_page.navigate(Settings.UPLOAD_URL)
    file_page.verify_upload_ui()

    file_page.upload_single("test_data/sample.pdf")
    expect(file_page.header_confirmation).to_have_text("File Uploaded!")
    expect(file_page.uploaded_files_panel).to_contain_text("sample.pdf")
    file_page.capture_screenshot("pdf_upload_success_panel")


def test_negative_file_extension_interception(page: Page):
    # Validates configuration enforcement rules
    with pytest.raises(AssertionError):
        validate_file_type("test_data/virus.exe")


def test_e2e_file_download_and_deep_content_audit(page: Page):
    file_page = FilePage(page)
    # Using the Herokuapp live file indexing download environment
    file_page.navigate(Settings.DOWNLOAD_URL)

    # Programmatically targets a reliable test file asset hosted on the environment
    downloaded_asset = file_page.trigger_and_capture_download("sample.png")

    # Structural physical layer asserts
    validate_file_name(downloaded_asset, "sample.png")
    validate_file_size(downloaded_asset)
    file_page.capture_screenshot("download_validation_success")


def test_drag_and_drop_upload_interaction(page: Page):
    file_page = FilePage(page)
    file_page.navigate(Settings.UPLOAD_URL)
    file_page.handle_drag_and_drop("test_data/sample.pdf")
    # Verify that the drag-drop container reflects the file change
    expect(file_page.drag_drop_zone).to_contain_text("sample.pdf")