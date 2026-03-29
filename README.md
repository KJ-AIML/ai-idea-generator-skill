# AI Idea Generator Skill

Generate validated AI startup ideas with deep market research, validation data, and go-to-market strategy - Ideabrowser-style analysis for AI agents.

## Install

```bash
npx skills add KJ-AIML/ai-idea-generator-skill
```

## What it does

- **Generate Ideas** - Create validated AI startup ideas with full market research
- **Validate Ideas** - Expand and validate rough ideas with data-backed analysis
- **Adjacent Ideas** - Generate similar ideas from references (like Ideabrowser)
- **Market Research** - Community sizes, competitive landscape, pricing benchmarks
- **Go-to-Market** - Distribution strategy, MVP approach, expansion paths

## Documentation Structure

Every idea includes:

```
/ai-idea-generator/
├── Core Insight           # Problem observation + timing
├── Solution              # What it does + differentiation
├── Market Validation     # Community sizes, behaviors, competition
├── Target Customers      # Buyer personas + why they pay
├── Pricing Model         # Specific price points + justification
├── MVP Approach          # What to build first + metrics
├── Distribution Strategy # Where to find first 100 customers
├── Expansion Path        # How to grow after validation
└── Data/Proof Points     # Statistics with sources
```

## Commands

| Command | Action |
|---------|--------|
| `Generate ideas in [domain]` | Create 3-5 validated startup ideas |
| `Validate [idea]` | Deep dive validation with market research |
| `Similar ideas to [reference]` | Generate adjacent ideas from pattern |
| `Research [market]` | Market size, communities, competition |

## Usage Examples

```
User: "I want AI startup ideas in healthcare compliance"
→ Generates 3 validated ideas with market research, pricing, distribution

User: "Should I build an AI tutoring platform?"
→ Validates idea with community sizes, competitors, go/no-go recommendation

User: "Generate ideas similar to Ideabrowser's tutoring outcome tracker"
→ Creates 3 adjacent ideas (personal trainers, music teachers, career coaches)
```

## Output Formats

### 1. Markdown Report
Comprehensive report with all 9 sections, formatted for reading and sharing.

### 2. Structured JSON
Machine-readable format for programmatic use:

```json
{
  "idea_name": "AuthFlow AI",
  "tagline": "Automated Prior Authorization for Specialty Clinics",
  "problem": "...",
  "solution": "...",
  "market_validation": {
    "communities": [{"name": "r/HealthIT", "members": 52266}],
    "existing_behaviors": ["..."],
    "search_demand": "..."
  },
  "pricing": {
    "tiers": [{"name": "Starter", "price": 499, "period": "month"}]
  }
}
```

## Optional: MCP Tools

For real-time research (live community sizes, competitor pricing), you can optionally set up MCP tools:

```bash
# Install MCP servers
npm install -g @modelcontextprotocol/server-playwright
npm install -g @mcp/brave-search

# Get Brave API key: https://brave.com/search/api/
# See references/mcp-usage.md for full setup
```

**Without MCP:** Uses cached/training data (fast, good for ideation)
**With MCP:** Live research verification (slower, more accurate)

## Reference Files

| File | Purpose |
|------|---------|
| `references/research-sources.md` | Industry research sources by vertical |
| `references/pricing-benchmarks.md` | SaaS pricing benchmarks by category |
| `references/community-sizes.md` | Known community sizes (50+ markets) |
| `references/mcp-usage.md` | MCP tools setup guide |

## Scripts (Optional)

Advanced users can run standalone research scripts:

```bash
# Community research
python scripts/reddit-scraper.py --subreddit r/healthcare

# Competitor analysis
python scripts/competitor-research.py --query "prior authorization software"

# Market size
python scripts/market-size.py --industry "healthcare compliance"

# Validate output
python scripts/validate-idea.py --input ideas.json
```

## License

MIT

## About

Inspired by [Ideabrowser](https://www.ideabrowser.com/) - transforming startup idea validation with AI-powered research and data-backed analysis.
