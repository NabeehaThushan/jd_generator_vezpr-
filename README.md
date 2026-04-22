# Vezpr JD Generator — Internal Platform Tool

Vezpr-branded two-pass AI JD generator. Designed to embed into the Vezpr ATS platform.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy to Streamlit Community Cloud
Same steps as public app. For the boss demo, deploy both and share two links.

## For real Vezpr integration (post-demo)
The "Save to ATS" button currently shows a success message (demo mode).
In production, replace with a call to Vezpr's internal job posting API:
```python
requests.post("https://api.vezpr.com/v1/jobs", json={"description": jd_text}, headers={"Authorization": vezpr_token})
```

## Differences from public tool
- Vezpr branding (blue/white, Plus Jakarta Sans)
- Additional fields: company, department, reports_to, location
- Platform presets (LinkedIn char limit, job board, internal req)
- "Save to ATS" button (demo stub → real API in production)
- 5-step progress indicator matching Vezpr's workflow
