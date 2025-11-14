#!/usr/bin/env python3
import sys
import os
import xml.etree.ElementTree as ET
import requests

def parse_junit(path):
    tree = ET.parse(path)
    root = tree.getroot()
    if root.tag == "testsuites":
        tests = failures = errors = skipped = 0
        time = 0.0
        for ts in root.findall("testsuite"):
            tests += int(ts.attrib.get("tests", 0))
            failures += int(ts.attrib.get("failures", 0))
            errors += int(ts.attrib.get("errors", 0))
            skipped += int(ts.attrib.get("skipped", 0))
            time += float(ts.attrib.get("time", 0.0))
    else:
        ts = root
        tests = int(ts.attrib.get("tests", 0))
        failures = int(ts.attrib.get("failures", 0))
        errors = int(ts.attrib.get("errors", 0))
        skipped = int(ts.attrib.get("skipped", 0))
        time = float(ts.attrib.get("time", 0.0))
    return {"tests": tests, "failures": failures, "errors": errors, "skipped": skipped, "time": time}

def build_message(summary, repo=None, run_url=None):
    status = "SUCCESS" if summary["failures"] == 0 and summary["errors"] == 0 else "FAILURE"
    text = f"*Test results for* `{repo}`\n"
    text += f"> *Status:* {status}\n"
    text += f"> *Total tests:* {summary['tests']}\n"
    text += f"> *Failures:* {summary['failures']}\n"
    text += f"> *Errors:* {summary['errors']}\n"
    text += f"> *Skipped:* {summary['skipped']}\n"
    text += f"> *Time:* {summary['time']:.2f}s\n"
    if run_url:
        text += f"\n<{run_url}|Open GitHub Actions run>\n"
    return text

def post_slack(webhook_url, text):
    payload = {"text": text}
    resp = requests.post(webhook_url, json=payload, timeout=10)
    try:
        resp.raise_for_status()
    except Exception as e:
        print("Failed to send Slack message:", e)
        print("Response:", resp.text)
        return 1
    return 0

def main():
    if len(sys.argv) < 3:
        print("Usage: notify_slack.py <junit-xml-path> <slack-webhook-url>")
        sys.exit(2)
    xml_path = sys.argv[1]
    webhook = sys.argv[2]
    summary = parse_junit(xml_path)
    repo = os.environ.get("GITHUB_REPOSITORY", "local")
    run_id = os.environ.get("GITHUB_RUN_ID")
    server = os.environ.get("GITHUB_SERVER_URL")
    run_url = None
    if run_id and server:
        run_url = f"{server}/{repo}/actions/runs/{run_id}"
    message = build_message(summary, repo=repo, run_url=run_url)
    print("Slack message:\n", message)
    rc = post_slack(webhook, message)
    sys.exit(rc)

if __name__ == "__main__":
    main()
