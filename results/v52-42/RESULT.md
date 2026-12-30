# Cloud Result: v52-42

- status: **failed**
- finished: 2026-12-30T03:32:04+00:00
- duration: 0.08s
- files: 1

## Files
- `job.py` (10943 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-node-11/cloud-node-11/results/v52-42/job.py", line 199, in <module>
    SPEC = {"domain": "software_sourceforge", "category": "software", "base": "https://sourceforge.net/directory/?q={q}", "kind": "html_regex", "path": "", "regex": "href=\"/projects/([A-Za-z0-9_.-]+)/\"", "fields": {}, "queries": ["ai", "ml", "data", "game"], "pages": 1, "cloud": true, "bot": false, "prefix": "https://sourceforge.net/projects/", "opts": {}, "note": "v51 403，云端重试"}
                                                                                                                                                                                                                                                                                          ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```