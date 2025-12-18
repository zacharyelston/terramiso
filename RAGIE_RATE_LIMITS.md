# Ragie API Rate Limits

Based on Ragie documentation: https://docs.ragie.ai/docs/rate-limits

## Rate Limits by Plan

Rate limits are given in **requests per minute (RPM)**.

| Endpoint | Method | Developer | Starter | Pro | Enterprise |
|----------|--------|-----------|---------|-----|------------|
| `/documents` | POST | 30/m | 50/m | 100/m | custom |
| `/documents/raw` | POST | 30/m | 50/m | 100/m | custom |
| `/documents` | GET | - | - | - | - |
| `/retrievals` | POST | - | - | - | - |

## Current Plan

Based on our upload results, we appear to be on the **Developer plan** with:
- **30 requests per minute** for document uploads
- That's **1 request every 2 seconds**

## Recommendations for Uploads

### Strategy 1: Slow and Steady (Current)
- Upload with 2-second delays between requests
- Safe for Developer plan
- ~30 files per minute
- Best for curated lists

### Strategy 2: Batch with Pauses
- Upload 25-28 files quickly
- Pause for 60 seconds
- Repeat
- Maximizes throughput while respecting limits

### Strategy 3: Upgrade Plan
- **Starter**: 50 requests/minute (~1.2 second delay)
- **Pro**: 100 requests/minute (~0.6 second delay)
- **Enterprise**: Custom limits

## Our Upload Scripts

### Curated Upload (Recommended)
```bash
python3 scripts/upload_curated.py terramiso-design
```
- 8 essential design docs
- 2-second delays
- ~20 seconds total

### Auto Upload (Use with caution)
```bash
python3 scripts/upload_to_ragie_auto.py terramiso-design
```
- All files in partition
- 2-second delays
- Will take several minutes

## Rate Limit Response

When you hit the limit, Ragie returns:
- **Status Code**: 429
- **Message**: "Too Many Requests"
- **Action**: Wait 60 seconds before retrying

## Best Practices

1. **Start Small**: Use curated lists first
2. **Add Delays**: Always add 2+ second delays between uploads
3. **Monitor**: Watch for 429 responses
4. **Batch Wisely**: Don't upload more than 25-28 files without pausing
5. **Retry Logic**: Implement exponential backoff for 429 errors

## Current Status

- ✅ **terramiso-design**: 21 files uploaded successfully (first attempt)
- ⚠️ **terramiso-minimal**: Hit rate limit after 39 files
- ⏸️ **terramiso-opentofu**: Not attempted yet

## Next Steps

1. Wait 5-10 minutes after hitting rate limit
2. Use curated upload for essential files only
3. Consider upgrading plan if frequent uploads needed
4. Implement retry logic with exponential backoff
