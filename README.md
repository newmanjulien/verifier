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

Right now, this script makes up to 1 SMTP attempt per run\
At most 10 new DNS checks and 10 DNS retries per run; results are saved together\
One attempted recipient per domain per 24 hours, across all sending accounts\
If the cap is increased, attempts within a run are spaced 45–150 seconds apart\
Increase that later

The prepared list had 35,733 DNS-eligible contacts and 243 DNS retries

`verified` means SMTP accepted the message and a successful inbox/spam poll found no bounce after 72 hours  
It doesn't prove inbox placement or rule out catch-all delivery  
Soft bounces, blocks, and unknown sends stay unresolved
Responses need exact message references; unstructured bounces need manual review
Unmatched bounces hold settling only for attempts identified by references or report recipients
Completely uncorrelated bounces need manual review
Three distinct blocked domains within 24 hours stop that account; replies do not reset the count
Polling normally scans 14 days, extending back across missed checks before settling

Run hourly from 9 p.m. through 6 a.m. Eastern, inclusive, Monday–Friday nights (ten runs per night), rotating Gmail accounts each sending run\
`contacts.sender` remembers the last selected account, including failed runs\
The workflow schedule uses `America/New_York` to follow daylight saving time\
Enable failed-workflow email notifications in GitHub Settings → Notifications → Actions

```yaml
on:
  schedule:
    - cron: '0 21-23 * * 1-5'
      timezone: 'America/New_York'
    - cron: '0 0-6 * * 2-6'
      timezone: 'America/New_York'
  workflow_dispatch:
```
