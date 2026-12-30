# Cloud Result: v52-49

- status: **failed**
- finished: 2026-12-30T03:42:19+00:00
- duration: 0.07s
- files: 1

## Files
- `job.py` (10930 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-open-05/cloud-open-05/results/v52-49/job.py", line 199, in <module>
    SPEC = {"domain": "software_freebsd", "category": "software", "base": "https://www.freshports.org/search.php?query={q}", "kind": "html_regex", "path": "", "regex": "href=\"/([a-z0-9-]+/[A-Za-z0-9_.+-]+)\"", "fields": {}, "queries": ["ai", "python"], "pages": 1, "cloud": true, "bot": false, "prefix": "https://www.freshports.org/", "opts": {}, "note": "v51 403，云端重试"}
                                                                                                                                                                                                                                                                                   ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```