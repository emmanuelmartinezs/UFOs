# Kapso WhatsApp skills

Copied from https://github.com/gokapso/agent-skills at commit 415c1b4 (Oct 2026).

| Skill | What it does |
|---|---|
| integrate-whatsapp | Connect WhatsApp numbers, send messages and templates, build WhatsApp Flows, set up webhooks |
| automate-whatsapp | Build and run Kapso workflows (automated conversations, AI agent nodes) |
| observe-whatsapp | Look up message logs, errors and webhook deliveries to debug |
| integrate-whatsapp-calling | Set up WhatsApp voice calling |

## Setup
1. Get an API key at https://app.kapso.ai.
2. Put it in a local `.env` file (ignored by git), never in the repo:
   ```
   KAPSO_API_KEY=your-key
   KAPSO_API_BASE_URL=https://api.kapso.ai
   ```
3. In a skill folder that has a `package.json`, run `npm install` once (its only dependency is `yaml`).

To update, copy the `skills/` folder from a newer commit of the source repo and update the commit above.
