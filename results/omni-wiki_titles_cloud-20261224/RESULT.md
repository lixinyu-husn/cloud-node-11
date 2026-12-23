# Cloud Result: omni-wiki_titles_cloud-20261224

- status: **failed**
- finished: 2026-12-23T16:33:20+00:00
- duration: 2.4s
- files: 1

## Files
- `job.py` (3262 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-node-11/cloud-node-11/results/omni-wiki_titles_cloud-20261224/job.py", line 59, in <module>
    raw_n, comp_n = gz("\n".join(ts), "shards/wiki_titles_%s.txt.gz" % lang, "Wikipedia %s titles" % lang)
                       ^^^^^^^^^^^^^
TypeError: sequence item 5000: expected str instance, dict found

```