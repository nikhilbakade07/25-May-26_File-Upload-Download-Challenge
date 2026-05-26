import os
import logging
from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.logger = logging.getLogger(__name__)

    def navigate(self, url: str):
        self.logger.info(f"Navigating to browser target: {url}")
        self.page.goto(url, wait_until="networkidle")

    def capture_screenshot(self, trace_name: str):
        directory = "downloads/screenshots"
        os.makedirs(directory, exist_ok=True)
        path = f"{directory}/{trace_name}.png"
        self.page.screenshot(path=path)
        self.logger.info(f"Framework capture saved successfully to: {path}")