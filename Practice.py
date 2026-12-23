# *args
from pathlib import Path


def calculate_sum(*numbers):
    total = 0
    for number in numbers:
        total = total + number
        # sum += number
    return total

calculate_sum(10, 20)
# Output: 30

calculate_sum(10, 20, 30, 40)
# Output: 100

calculate_sum(5)
# Output: 5

calculate_sum()
# Output: 0

def find_maximum(*numbers):
    if not numbers:
        return None
    maximum = numbers[0]
    for number in numbers:
        if number > maximum:
            maximum = number
    return maximum

print(find_maximum(10, 40, 20, 50))
# Output: 50

print(find_maximum(100, 25))
# Output: 100

print(find_maximum(-10, -5, -20))
# Output: -5

print(find_maximum())
# Output: None


def filter_failed_tests(*testResults):
    failed_tests = []
    for test in testResults:
        if test == "FAIL":
            failed_tests.append(test)
    return failed_tests


filter_failed_tests("PASS", "FAIL", "PASS", "FAIL")
print(filter_failed_tests("PASS", "PASS"))
print(filter_failed_tests("FAIL", "FAIL", "FAIL"))
print(filter_failed_tests())


def employee_details(**details):
    if details:
        print("Details:")
        for key, value in details.items():
            print(f" {key}: {value}")


employee_details(
    name="Azhar",
    role="QA Architect",
    experience=14,
    location="Bangalore"
)
employee_details(
    name="John123",
    department="Testing"
)
employee_details()

# How do you remove duplicate values from a list while preserving order?

users = ["A", "B", "A", "C", "B"]
result = list(dict.fromkeys(users))
print(result)

# How do you find duplicate elements in a list?

from collections import Counter
data = [1, 2, 3, 2, 4, 1, 5]
duplicates = [
    item for item, count in Counter(data).items()
    if count > 1]

print(duplicates)

# How do you reverse a string without using reverse()?

value = "Playwright"
result = value[::-1]
print(result)

# How do you find the second-largest number?

numbers = [10, 20, 5, 40, 30]
unique = sorted(set(numbers))
second_largest = unique[-2]
print(second_largest)

# How do you count character occurrences?

text = "automation"
result = Counter(text)
print(result)

from playwright.sync_api import Playwright, expect, Page


def test_fileUpload(playwright:Playwright):
    browser = playwright.chromium.launch(channel="chrome", headless=False, args=["--start-maximized"])
    context = browser.new_context()
    page = context.new_page()
    try:
        page.goto("https://the-internet.herokuapp.com/upload")
        with page.expect_file_chooser() as f:
            page.locator("#file-upload").click()
        file_chooser = f.value
        file_chooser.set_files("requirements.txt")
        page.get_by_role("button",name="Upload").click()
        expect(page.get_by_text("File Uploaded!")).to_be_visible()
        expect(page.locator("#uploaded-files")).to_have_text("requirements.txt")
    except Exception as e:
        print(f"Test execution failed: {e}")
        raise
    else:
        print("File upload test PASSED")
    finally:
        if browser is not None:
            browser.close()
        print("Browser cleanup completed")

def test_fileDownload(page:Page):
    try:
        page.goto("https://the-internet.herokuapp.com/download")
        with page.expect_download() as d:
            page.get_by_text("requirements.txt").click()
        download = d.value
        # Define download location
        desktop = Path(r"C:\Users\HI\Desktop\Testing")
        # Construct complete file path
        file_path = desktop / download.suggested_filename
        # Save file to Desktop
        download.save_as(file_path)
        # Validate downloaded file
        assert file_path.exists()
        assert file_path.stat().st_size > 0
        print(f"File downloaded successfully: {file_path}")
    except Exception as e:
        print(f"Download failed: {e}")
        # Create screenshots directory
        screenshot_dir = Path("screenshots")
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        # Capture screenshot
        try:
            page.screenshot(path=str(screenshot_dir / "failure.png"),full_page=True)
            print("Failure screenshot captured")
        except Exception as screenshot_error:
            print(f"Could not capture screenshot: {screenshot_error}")
        raise
    else:
        print("File download test PASSED")
    finally:
        if page is not None:
            page.close()
        print("Browser cleanup completed")







