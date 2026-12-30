# Cloud Result: v52-19

- status: **failed**
- finished: 2026-12-30T03:35:22+00:00
- duration: 0.04s
- files: 1

## Files
- `job.py` (10864 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-open-05/cloud-open-05/results/v52-19/job.py", line 199, in <module>
    SPEC = {"domain": "social_reddit_rss", "category": "text", "base": "https://www.reddit.com/r/technology/.rss?limit=100", "kind": "xml_entry", "path": "", "regex": "", "fields": {}, "queries": ["tech"], "pages": 1, "cloud": true, "bot": true, "prefix": "", "opts": {}, "note": "v51 403，改 RSS + 云端出口"}
                                                                                                                                                                                                                                   ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```