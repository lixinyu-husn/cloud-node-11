# Cloud Result: v52-12

- status: **failed**
- finished: 2026-12-30T03:30:42+00:00
- duration: 0.09s
- files: 1

## Files
- `job.py` (11017 bytes)

## Log tail

```

[stderr]
Traceback (most recent call last):
  File "/home/runner/work/cloud-node-11/cloud-node-11/results/v52-12/job.py", line 199, in <module>
    SPEC = {"domain": "news_google_zh", "category": "text", "base": "https://news.google.com/rss/search?q={q}&hl=zh-CN&gl=CN&ceid=CN:zh-Hans", "kind": "xml_item", "path": "", "regex": "", "fields": {}, "queries": ["人工智能", "机器学习", "大模型", "芯片", "新能源", "航天", "量子计算", "网络安全", "生物医药", "数字经济"], "pages": 1, "cloud": true, "bot": false, "prefix": "", "opts": {}, "note": "Google News 中文全语种聚合"}
                                                                                                                                                                                                                                                                                                                                                        ^^^^
NameError: name 'true' is not defined. Did you mean: 'True'?

```