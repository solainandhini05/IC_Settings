import pytest
from pytest_html import extras


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    summary = getattr(item, "api_status_summary", None)
    if summary:
        report.extra = getattr(report, "extra", [])
        report.extra.append(extras.text(
            f"POST Status: {summary[0]} | IC GET Status: {summary[1]} | Admin GET Status: {summary[2]} | Overall: {summary[3]}",
            name="API Status Result",
        ))
