# Cloud Result: omni-wiki_titles_cloud-20261223T163752Z

- status: **failed**
- finished: 2026-12-23T16:38:13+00:00
- duration: 1.52s
- files: 1

## Files
- `job.py` (3292 bytes)

## Log tail

```
/omni-wiki_titles_cloud-20261223T163752Z/job.py", line 59, in <module>
    raw_n, comp_n = gz("\n".join(ts), "shards/wiki_titles_%s.txt.gz" % lang, "Wikipedia %s titles" % lang)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/cloud-node-11/cloud-node-11/results/omni-wiki_titles_cloud-20261223T163752Z/job.py", line 34, in gz
    put(path, raw, msg)
  File "/home/runner/work/cloud-node-11/cloud-node-11/results/omni-wiki_titles_cloud-20261223T163752Z/job.py", line 24, in put
    return api("PUT", p, pl, timeout=60)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/work/cloud-node-11/cloud-node-11/results/omni-wiki_titles_cloud-20261223T163752Z/job.py", line 10, in api
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 215, in urlopen
    return opener.open(url, data, timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 521, in open
    response = meth(req, response)
               ^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 630, in http_response
    response = self.parent.error(
               ^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 559, in error
    return self._call_chain(*args)
           ^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 492, in _call_chain
    result = func(*args)
             ^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/urllib/request.py", line 639, in http_error_default
    raise HTTPError(req.full_url, code, msg, hdrs, fp)
urllib.error.HTTPError: HTTP Error 404: Not Found

```