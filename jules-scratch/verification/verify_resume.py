from playwright.sync_api import Page, expect
import os

def test_resume_design(page: Page):
    """
    This test verifies that the resume page has the new design.
    """
    # 1. Arrange: Go to the index.html page.
    # The file path is relative to the root of the repository.
    page.goto(f"file://{os.getcwd()}/index.html")

    # 2. Assert: Confirm the page title is correct.
    expect(page).to_have_title("My resume")

    # 3. Screenshot: Capture the final result for visual verification.
    page.screenshot(path="jules-scratch/verification/verification.png")
