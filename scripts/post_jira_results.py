import os
import xml.etree.ElementTree as ET
import requests

def main():
    report_path = "reports/junit-results.xml"
    jira_email = os.environ["JIRA_EMAIL"]
    jira_token = os.environ["JIRA_API_TOKEN"]
    build_url = os.environ["BUILD_URL"]
    build_number = os.environ["BUILD_NUMBER"]
    build_status = os.environ["PIPELINE_RESULT"]
    # issue_key = os.environ["JIRA_ISSUE_KEY"]
    issue_key = os.environ.get("JIRA_ISSUE_KEY")

    if not issue_key:
        print("No Jira issue key found. Skipping Jira comment.")
        return

    # issue_key = "SCRUM-8"
    jira_url = (
        "https://azharullamohammed2.atlassian.net"
        f"/rest/api/3/issue/{issue_key}/comment")

    root = ET.parse(report_path).getroot()
    if root.tag.endswith("testsuite"):
        suites = [root]
    else:
        suites = [element for element in root.iter() if element.tag.endswith("testsuite")]

    total = failures = errors = skipped = 0
    duration = 0.0
    failed_tests = []

    for suite in suites:
        total += int(suite.get("tests", 0))
        failures += int(suite.get("failures", 0))
        errors += int(suite.get("errors", 0))
        skipped += int(suite.get("skipped", 0))
        duration += float(suite.get("time", 0))

        for case in suite.iter("testcase"):
            if case.find("failure") is not None or case.find("error") is not None:
                failed_tests.append(case.get("name", "Unknown test"))

    failed = failures + errors
    passed = total - failed - skipped

    lines = [
        "Playwright API UI Automation - Test Execution Results",
        f"Jenkins Build: #{build_number}",
        f"Build Status: {build_status}",
        f"Total Tests: {total}",
        f"Passed: {passed}",
        f"Failed: {failed}",
        f"Skipped: {skipped}",
        f"Execution Duration: {duration:.2f} seconds",
        f"Jenkins Build URL: {build_url}",]

    if failed_tests:
        lines.append("Failed Test Cases:")
        lines.extend(f"- {name}" for name in failed_tests)

    content = [{"type": "paragraph","content": [{"type": "text", "text": line}],} for line in lines]
    payload = {"body": {"type": "doc","version": 1,"content": content,}}
    response = requests.post(jira_url,auth=(jira_email, jira_token),headers={"Accept": "application/json"},json=payload,timeout=30,)
    response.raise_for_status()
    comment_id = response.json().get("id")
    print(f"Jira comment successfully created: {comment_id}")


if __name__ == "__main__":
    main()
