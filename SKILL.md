---
name: ai-idea-generator
description: |
  Generate validated AI startup ideas with deep market research, validation data, and go-to-market strategy.
  Triggers when user asks for startup ideas, idea validation, market research, or adjacent idea generation.
  Use proactively when user mentions building a product, starting a business, or exploring opportunities.
---

# AI Idea Generator

Generate validated AI startup ideas with comprehensive research and data-backed validation, similar to Ideabrowser's deep analysis format.

## When to Use This Skill

Use this skill when:
- You need new AI startup ideas in a specific domain or industry
- You have a rough idea and need it expanded with research, validation, and go-to-market strategy
- You want to analyze reference ideas and generate similar concepts in adjacent spaces
- You need market validation data before committing to building something
- You're looking for data-backed proof that an idea could work

## Operating Modes

This skill operates in three modes based on your input:

### Mode 1: Generate New AI Startup Ideas
When you provide a domain, industry, or problem area without a specific idea.

**Input example:** "I want AI startup ideas in the healthcare compliance space"

**Output:** 3-5 fully validated AI startup ideas with complete research packages.

### Mode 2: Expand/Validate User Ideas
When you have a rough idea that needs expansion and validation.

**Input example:** "I'm thinking of building an AI tool for tutoring - can you validate this?"

**Output:** Deep dive on your idea with market sizing, validation data, competitive analysis, and go-to-market strategy.

### Mode 3: Generate from Reference Ideas
When you provide existing ideas (like from Ideabrowser) and want similar concepts.

**Input example:** "Here's an idea I found - can you generate 3 similar ideas in adjacent markets?"

**Output:** Related ideas that follow similar patterns but target different markets or use cases.

## Output Structure

Every idea generated includes these sections:

### 1. The Core Insight
- The problem observation (what's broken or missing)
- Why existing solutions don't work
- The timing factor (why now?)

### 2. The Solution
- What the product/service does
- How it works at a high level
- The key differentiation

### 3. Market Validation
- **Community Sizes:** Subreddit member counts, Discord servers, forum activity
- **Existing Behaviors:** Proof people already do this manually or with inadequate tools
- **Search Demand:** Google Trends, keyword volumes (when available)
- **Competitive Landscape:** Who else is doing this and gaps in their approach

### 4. Target Customers
- Primary buyer persona
- Why they pay (the pain point)
- Secondary markets

### 5. Pricing Model
- Specific price points with justification
- Revenue structure (subscription, per-use, tiered)
- Expected LTV and pricing psychology

### 6. MVP Approach
- What to build first (minimal version)
- Validation metrics to track
- Success criteria before scaling

### 7. Distribution Strategy
- Where to find first 100 customers
- Communities to engage with
- Content/partnership opportunities

### 8. Expansion Path
- How to grow after initial validation
- Adjacent markets
- Platform/ecosystem opportunities

### 9. Data/Proof Points
- Statistics with sources
- Analogous success stories
- Risk factors and mitigations

## Research Framework

When generating ideas, follow this research process:

### Step 1: Problem Validation
1. Search Reddit for communities discussing the problem (r/[topic])
2. Check if people are posting "ISO" (in search of) requests
3. Look for existing workarounds (spreadsheets, manual processes, hiring)
4. Find complaints about current solutions

### Step 2: Market Sizing
1. Identify relevant subreddits and their member counts
2. Check Discord server sizes for relevant communities
3. Look for industry reports or market size data
4. Estimate TAM/SAM/SOM based on available data

### Step 3: Competitive Analysis
1. Search for existing solutions (Product Hunt, G2, Capterra)
2. Identify what they do well and where they fall short
3. Find gaps in positioning or features
4. Note pricing of competitors

### Step 4: Distribution Research
1. Identify where target customers congregate online
2. Find relevant newsletters, podcasts, influencers
3. Look for partnership opportunities
4. Check SEO opportunities (keyword research)

### Step 5: Pricing Research
1. Find what customers currently spend on alternatives
2. Check competitor pricing tiers
3. Identify willingness-to-pay signals
4. Model unit economics at different price points

## Output Formats

This skill produces two outputs:

### 1. Detailed Markdown Report
A comprehensive report with all sections above, formatted for reading and sharing.

### 2. Structured JSON
Machine-readable format for programmatic use:

```json
{
  "idea_name": "string",
  "tagline": "string",
  "problem": "string",
  "solution": "string",
  "market_validation": {
    "communities": [{"name": "string", "members": "number", "url": "string"}],
    "existing_behaviors": ["string"],
    "search_demand": "string"
  },
  "target_customers": {
    "primary": "string",
    "secondary": ["string"]
  },
  "pricing": {
    "tiers": [{"name": "string", "price": "number", "period": "string"}],
    "model": "string"
  },
  "mvp": {
    "features": ["string"],
    "validation_metrics": ["string"]
  },
  "distribution": {
    "channels": ["string"],
    "first_100_strategy": "string"
  },
  "expansion": ["string"],
  "proof_points": ["string"],
  "risks": ["string"]
}
```

## Key Principles

### 1. Specificity Over Generality
- Bad: "AI for healthcare"
- Good: "AI prior authorization assistant for independent orthopedic clinics"

### 2. Validation Before Ideation
- Don't start with the solution
- Start with the problem and prove it exists
- Show evidence people are already trying to solve it

### 3. Distribution is Part of the Idea
- An idea without a clear path to customers is just a feature
- Always include specific distribution channels
- Identify community hubs and influencers

### 4. Pricing Anchors to Value
- Price based on value delivered, not cost to build
- Show the ROI calculation for customers
- Compare to current alternatives

### 5. MVP is About Learning
- Define what you need to learn, not what to build
- Include specific validation metrics
- Set clear success/failure criteria

## Using Bundled Resources

This skill includes reference files for specific research tasks:

- `references/research-sources.md` - Curated list of research sources by industry
- `references/pricing-benchmarks.md` - SaaS pricing benchmarks by category
- `references/community-sizes.md` - Known community sizes for common markets
- `references/mcp-usage.md` - MCP tools setup guide (optional advanced features)

Read these files when you need specific data points for validation.

## Using MCP Tools (Optional)

This skill can optionally use MCP servers for real-time research and validation. See `references/mcp-usage.md` for setup.

### Available MCP Tools

| Tool | Purpose | Free Tier |
|------|---------|-----------|
| Playwright | Browser automation (Reddit, competitors) | Unlimited |
| Brave Search | Web search (market data, trends) | 2K searches/mo |
| Fetch | HTTP requests (APIs, structured data) | Unlimited |

### How Research Works

1. **Cache Check** - Check if data is fresh (based on TTL)
2. **Live Fetch** - If stale, use MCP tools for fresh data
3. **Cache Update** - Store new data with timestamp
4. **Cross-Validation** - Verify across multiple sources

### Caching Strategy

| Data Type | Cache Duration |
|-----------|---------------|
| Community sizes | 30 days |
| Pricing data | 7 days |
| Market reports | 90 days |

**Force fresh research:** Add "ignore cache" or "fresh data" to your request.

## Example Workflows

### Workflow 1: New Idea Generation

1. User provides: "I'm interested in AI for education"
2. You:
   - Ask clarifying questions (which segment? K-12, higher ed, corporate training?)
   - Research education technology pain points
   - Generate 3-5 ideas with full validation
   - Present ideas in markdown + JSON format

### Workflow 2: Idea Validation

1. User provides: "Should I build an AI content writer for real estate agents?"
2. You:
   - Research real estate agent pain points
   - Analyze existing AI writing tools for real estate
   - Find community sizes (r/realtor, Facebook groups)
   - Validate or challenge the idea with data
   - Provide go/no-go recommendation with reasoning

### Workflow 3: Adjacent Idea Generation

1. User provides: "I like this Ideabrowser idea about tutoring outcomes - what are 3 similar ideas?"
2. You:
   - Analyze the pattern (outcome tracking + proof for service providers)
   - Identify adjacent markets (personal trainers, music teachers, therapists)
   - Generate ideas following the same pattern
   - Validate each with market data

## Research Tips

### Finding Community Sizes
- Reddit: r/[topic] shows member count on sidebar
- Discord: Use Disboard.org or Discord.me search
- Facebook: Group member counts are public
- LinkedIn: Check group sizes for professional communities

### Finding Validation Signals
- Search "ISO" or "in search of" in community forums
- Look for "how do I..." or "what tool..." questions
- Check if people are hiring for solutions on Upwork/Fiverr
- Find complaints about existing tools on Twitter/Reddit

### Finding Pricing Data
- Check competitor pricing pages directly
- Look for reviews mentioning price on G2/Capterra
- Search "[tool name] pricing" or "[tool name] cost"
- Check Product Hunt launches for pricing announcements

### Finding Market Size Data
- Google "[industry] market size 2024" or "2025"
- Check Statista, Grand View Research, IBISWorld
- Look for industry association reports
- Check public company S-1 filings for TAM data

## Quality Checklist

Before presenting ideas, verify:
- [ ] Each idea has at least 3 data-backed proof points
- [ ] Community sizes are specific (not "many people")
- [ ] Pricing is anchored to value or alternatives
- [ ] Distribution strategy names specific channels
- [ ] MVP includes measurable validation criteria
- [ ] Risks are acknowledged with mitigations
- [ ] Both markdown and JSON outputs are complete

## Common Pitfalls to Avoid

1. **Vague Markets:** "Small businesses" is too broad. "Independent dental practices with 2-5 locations" is specific.

2. **Solution Looking for a Problem:** Don't start with "AI can do X" - start with "people struggle with Y."

3. **Ignoring Distribution:** The best idea fails without a path to customers. Always include distribution strategy.

4. **Unrealistic Pricing:** $10/month won't work for B2B ideas that save hours. Price appropriately.

5. **No Validation Metrics:** "Build it and see" isn't a strategy. Define what success looks like upfront.

---

This skill is designed to produce Ideabrowser-quality startup ideas with research depth and actionable go-to-market strategies. Use it whenever you need to generate, validate, or expand AI startup concepts with data-backed confidence.
