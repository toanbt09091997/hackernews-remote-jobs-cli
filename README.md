# Hacker News Remote Jobs & Show HN — Zero-Dependency CLI + MCP Starter

Automatically locate the latest monthly **"Ask HN: Who is hiring?"** thread, filter **remote engineering jobs** by tech stack (`Python`, `TypeScript`, `Go`, `Rust`, `AI`), extract direct hiring emails & application URLs, or track trending **Show HN** launches — using **Python stdlib only**.

## Quick Start (Zero Dependencies)
```bash
# Latest remote engineering jobs from this month's Who Is Hiring thread
python hn_jobs_cli.py --mode who_is_hiring --query remote --limit 10

# Filter for Python or AI remote roles
python hn_jobs_cli.py --mode who_is_hiring --query "remote python" --limit 10

# Newly launched Show HN startups
python hn_jobs_cli.py --mode show_hn --query AI --limit 10
```

## Connect Directly to Claude Desktop / Cursor (Managed MCP Server)
Want scheduled cloud runs, up to 500 items, Ask HN buying-intent monitoring, and native Claude/Cursor MCP integration? Use our managed Apify Actor:
- **Managed Apify Store Actor:** https://apify.com/toanbd_dev/hackernews-b2b-signals-jobs-monitor

```json
{
  "mcpServers": {
    "hn-jobs-signals": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "toanbd_dev/hackernews-b2b-signals-jobs-monitor"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

## Ready-to-Import n8n Automation & Browser Kits
- **[10 Zero-API-Key n8n Workflows Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)** — HN Show HN + SEC EDGAR + FDA Recalls + EU TED Tenders + ClinicalTrials + OSV.dev CVEs + Hugging Face LLMs.
- **[B2B AI Agent & n8n Intelligence Kit ($19)](https://toanbui4.gumroad.com/l/cpxos)** — 5 managed MCP + n8n workflows.
- **[B2B Site X-Ray Chrome Extension ($15)](https://toanbui4.gumroad.com/l/fddzk)** — 1-click browser tech stack, email & CSV lead extractor.

## License
MIT
