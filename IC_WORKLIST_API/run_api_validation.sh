#!/bin/bash
set -e
cd "$(dirname "$0")"
pytest -v test_critical_finding_settings.py test_sending_preferences.py --html=api_test_report.html --self-contained-html
