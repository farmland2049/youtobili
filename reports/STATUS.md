# 匹配进展

更新时间：2026-11-28T06:12:56.541330+00:00

- 原片库：6454
- 完成处理：6410
- 已确认原片：2088
- 全库覆盖率：32.35%
- 已处理原片匹配率：32.53%
- 状态：{'confirmed': 2088, 'review': 4360, 'unmatched': 6}

- 待审中尚需扩大候选检查：3
- 已扩大检查仍待审核：4287
- 待审中搜索元数据缺失（重建丢失，状态未知，需重新搜索）：70

## 最近批次

```json
{
  "id": "20261127T124653Z",
  "selected": 25,
  "completed": 2,
  "errors": [
    {
      "vid": "AJgY9FtDLbs",
      "reason": "URLError"
    }
  ],
  "stopped": false,
  "originals": [
    "s9fByRmAHgU",
    "vs41JrnGaxc"
  ],
  "primary_first": false,
  "deferred_candidates": 0,
  "excluded_originals": [],
  "attempted": 3,
  "unattempted": 22,
  "statuses": {
    "review": 3
  },
  "candidate_count": 115
}
```

## 最近公开线索核验

```json
{
  "id": "2026-11-27T11:49:54.653352+00:00",
  "source": "cached-identity-leads.json",
  "attempted": 1,
  "completed": 1,
  "confirmed": 1,
  "errors": [],
  "stopped": false
}
```

搜索仍有受阻条目；保留断点，不自动反复请求。详情见 summary.json 的 blocked_searches。
