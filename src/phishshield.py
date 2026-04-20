import pandas as pd
import re

data = pd.read_csv('../data/urls.csv')

# ---------- RULE ENGINE ----------
def rule_score(url):
    score = 0
    
    if len(url) > 25:
        score += 2
    if "@" in url:
        score += 3
    if re.search(r"(login|verify|account)", url):
        score += 2
    if url.count('.') > 3:
        score += 2
        
    return score

# ---------- SIGNATURE ENGINE ----------
def signature_score(url):
    signatures = ["paypal", "bank", "secure", "account", "verify"]
    score = 0
    
    for s in signatures:
        if s in url:
            score += 2
            
    return score

# ---------- DECISION ENGINE ----------
def classify(url):
    r_score = rule_score(url)
    s_score = signature_score(url)
    
    total_score = r_score + s_score
    
    if total_score >= 5:
        return "Phishing", total_score
    else:
        return "Safe", total_score

# ---------- EXECUTION ----------
for url in data['url']:
    result, score = classify(url)
    print(f"{url} → {result} (Risk Score: {score})")