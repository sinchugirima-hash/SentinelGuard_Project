# 🛡️ SentinelGuard - Fraud URL Detector

## Project Enu?
SentinelGuard is a tool to check if a URL / Link is SAFE, SUSPICIOUS or FRAUD / PHISHING.
Fake link na click madoke munche check madbahudu.

## Features
- Instant Risk Score (0-100)
- SAFE / SUSPICIOUS / FRAUD Classification
- 6 Rule-based Checks
- Reasons with Explanation

## How it Works? (6 Rules)
1. HTTPS Check - 30 points if no HTTPS
2. IP Address Check - 30 points
3. Suspicious Words (free, win, lottery) - 15 points
4. URL Shortener (bit.ly) - 20 points
5. Long URL / Many Dots - 10 points
6. @ Symbol - 20 points

Risk 0-29 = SAFE, 30-59 = SUSPICIOUS, 60-100 = FRAUD

## How to Run?
1. pip install streamlit
2. streamlit run app.py
3. Browser li URL hakki, CHECK NOW odu

## Test URLs
Safe: https://www.google.com
Fraud: http://free-iphone-win.xyz/login

## Tech Used
Python, Streamlit, re, urllib.parse

## Made By
Sinchana Ravikumar