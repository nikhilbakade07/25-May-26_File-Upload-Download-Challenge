import os
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from config.settings import Settings


class FilePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Selectors for standard automation test fields
        self.file_input = page.locator("#file-upload")
        self.submit_btn = page.locator("#file-submit")
        self.drag_drop_zone = page.locator("#drag-drop-upload")
        self.uploaded_files_panel = page.locator("#uploaded-files")
        self.header_confirmation = page.locator("h3")

    def verify_upload_ui(self):
        expect(self.file_input).to_be_attached()
        expect(self.submit_btn).to_be_visible()

    def upload_single(self, file_path: str):
        absolute_path = os.path.abspath(file_path)
        self.logger.info(f"Injecting file target into input: {absolute_path}")
        self.file_input.set_input_files(absolute_path)
        self.submit_btn.click()

    def upload_multiple(self, file_paths: list):
        absolute_paths = [os.path.abspath(fp) for fp in file_paths]
        self.logger.info(f"Injecting multiple array targets: {absolute_paths}")
        # herokuapp takes a single target; set multiple files if testing supported components
        self.file_input.set_input_files(absolute_paths)
        self.submit_btn.click()

    def handle_drag_and_drop(self, file_path: str):
        """Injects a file object drop sequence using JavaScript execution vectors."""
        self.logger.info("Executing JavaScript drag-and-drop layer simulation.")
        js_drop_simulator = """
        const dt = new DataTransfer();
        const file = new File(['mock content'], 'sample.pdf', { type: 'application/pdf' });
        dt.items.add(file);
        const element = document.querySelector('#drag-drop-upload');
        const dropEvent = new DragEvent('drop', { dataTransfer: dt, bubbles: true });
        element.dispatchEvent(dropEvent);
        """
        self.page.evaluate(js_drop_simulator)

    def trigger_and_capture_download(self, element_text: str) -> str:
        self.logger.info(f"Awaiting file download event triggered by link text: {element_text}")
        target_link = self.page.locator(f"text={element_text}").first

        with self.page.expect_download() as download_info:
            target_link.click()

        download = download_info.value
        save_path = os.path.join("downloads", download.suggested_filename)
        download.save_as(save_path)
        self.logger.info(f"File successfully streamed down to local path target: {save_path}")
        return save_path