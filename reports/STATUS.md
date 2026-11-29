# 匹配进展

更新时间：2026-11-29T00:21:24.255921+00:00

- 原片库：6454
- 完成处理：6438
- 已确认原片：2150
- 全库覆盖率：33.31%
- 已处理原片匹配率：33.35%
- 状态：{'confirmed': 2150, 'review': 4298, 'unmatched': 5, 'invalid': 1}

- 待审中尚需扩大候选检查：15
- 已扩大检查仍待审核：4246
- 待审中搜索元数据缺失（重建丢失，状态未知，需重新搜索）：37

## 最近批次

```json
{
  "id": "20261128T131542Z",
  "selected": 1,
  "completed": 0,
  "errors": [
    {
      "vid": "3LopI4YeC4I",
      "reason": "HTTP 412: batch stopped"
    }
  ],
  "stopped": true,
  "originals": [],
  "primary_first": false,
  "deferred_candidates": 0,
  "excluded_originals": [],
  "attempted": 1,
  "unattempted": 0,
  "statuses": {
    "review": 1
  },
  "candidate_count": 40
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
