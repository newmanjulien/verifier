Add Gmail address/App Password pairs to `.env` for local runs  
And `GMAIL_1_ADDRESS` / `GMAIL_1_PASSWORD` through `GMAIL_5_*` to GitHub Secrets  
Keep the repository private  
Then add schedule configuration to the YAML file  
(test first — live checks are still pending)

```sh
pip install -r requirements.txt
python main.py --check-accounts
python main.py --poll-only
```

Right now, this script politely sends up to 3 emails per run  
One recipient per domain, with 45–150 seconds between sends  
Increase that later

The prepared list has 35,733 DNS-eligible contacts and 243 DNS retries  
At 150 successful sends per week, that's about 239 weeks

`verified` means SMTP accepted the message and a successful inbox/spam poll found no bounce after 72 hours  
It doesn't prove inbox placement or rule out catch-all delivery  
Soft bounces, blocks, and unknown sends stay unresolved
Responses need exact message references; unstructured bounces need manual review
Unmatched apparent bounces hold verification settling for that account's poll

We should run ten times per weekday, rotating Gmail accounts hourly  
The schedule is inactive until testing is done  
Enable failed-workflow email notifications in GitHub Settings → Notifications → Actions

```yaml
on:
  schedule:
    - cron: '35 14-23 * * 1-5'
  workflow_dispatch:
```
