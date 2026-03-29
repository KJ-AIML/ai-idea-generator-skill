# MCP Setup Guide (Optional)

This skill can optionally use MCP (Model Context Protocol) servers for real-time research and validation. Without MCP, the skill uses cached data and training knowledge (fast, good for ideation). With MCP, it fetches live data (slower, more accurate).

## Free Tier Limits

| Service | Free Tier | Paid Upgrade |
|---------|-----------|--------------|
| Playwright | Unlimited | Free forever |
| Brave Search | 2,000 searches/month | $3/month for 20K |
| Fetch | Unlimited | Free forever |

**Most users stay within free tier** - 2K searches = ~67 searches/day.

## Step 1: Install MCP Servers

```bash
# Playwright (browser automation)
npm install -g @modelcontextprotocol/server-playwright
npx playwright install  # Downloads browsers (~5 min, 100MB)

# Brave Search (web search)
npm install -g @mcp/brave-search

# Fetch (HTTP requests - no install needed, runs via npx)
```

## Step 2: Get Brave API Key

1. Visit https://brave.com/search/api/
2. Click "Get Started" or "Sign Up"
3. Create free account
4. Go to dashboard: https://brave.com/search/api/dashboard/
5. Copy your API key

**Free tier:** 2,000 searches/month (resets monthly)

## Step 3: Configure MCP

### Option A: Merge into Claude Desktop Config

**Windows:** `C:/Users/kjsc/AppData/Roaming/Claude/claude_desktop_config.json`

Add this to your existing config:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-playwright"],
      "env": {
        "PLAYWRIGHT_BROWSERS_PATH": "C:\\\\Users\\\\kjsc\\\\.ms-playwright"
      },
      "type": "stdio"
    },
    "brave-search": {
      "command": "npx",
      "args": ["-y", "@mcp/brave-search"],
      "env": {
        "BRAVE_SEARCH_API_KEY": "YOUR_API_KEY_HERE"
      },
      "type": "stdio"
    },
    "fetch": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-fetch"],
      "type": "stdio"
    }
  }
}
```

### Option B: Set Environment Variable

**Windows (PowerShell):**
```powershell
[Environment]::SetEnvironmentVariable("BRAVE_SEARCH_API_KEY", "your-key-here", "User")
```

**Mac/Linux (bash):**
```bash
export BRAVE_SEARCH_API_KEY="your-key-here"
```

Add to `~/.bashrc` or `~/.zshrc` for persistence.

## Step 4: Test Installation

```bash
# Test Playwright (navigates to Reddit)
python scripts/reddit-scraper.py --subreddit r/healthcare --test

# Test Brave Search
python scripts/market-size.py --industry "healthcare" --test

# Check cache status
python scripts/cache-manager.py --status
```

## Troubleshooting

### Playwright browsers not found
```bash
npx playwright install
```

### Brave API key invalid
- Check key at: https://brave.com/search/api/dashboard/
- Ensure no extra spaces in key
- Verify key is active (not expired)

### MCP server connection failed
- Check config JSON syntax (no trailing commas)
- Restart Claude Code
- Check file permissions on config file

### Rate limit exceeded
- Wait for next month (Brave resets monthly)
- Or upgrade to paid tier ($3/month for 20K)

## Cache Management

The skill automatically caches research data:

| Data Type | Cache Duration |
|-----------|---------------|
| Community sizes | 30 days |
| Pricing data | 7 days |
| Market reports | 90 days |

**Force fresh research:** Add "ignore cache" or "fresh data" to your request.

**Manual cache operations:**
```bash
# Check cache status
python scripts/cache-manager.py --status

# Refresh stale entries
python scripts/cache-manager.py --refresh

# Clear all cache
python scripts/cache-manager.py --clear
```

## Cost Monitoring

**Free tier should be sufficient for most users:**

- 2,000 Brave searches/month = ~67 searches/day
- Average idea generation uses 5-10 searches
- **~200-400 ideas/month on free tier**

**Monitor usage:**
- Check dashboard: https://brave.com/search/api/dashboard/
- Set up email alerts at 80% usage

## When to Use MCP

### Use MCP When:
- Validating ideas for serious investment decisions
- Need current competitor pricing
- Researching emerging markets (post-training data)
- User explicitly requests "live data" or "current research"

### Skip MCP When:
- Quick ideation/brainstorming
- Historical pattern analysis
- User wants fast responses
- Testing/development

## Security Notes

- API keys stored in environment variables (not in config files)
- Cache sanitized (no PII stored)
- Playwright respects robots.txt
- Rate limiting enforced (1-2s delays between requests)
