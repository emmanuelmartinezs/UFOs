# EMMETT AI

Home for EMMETT's AI solutions: the assistants, automations and tools we build for our AI customers.

## Layout

Each solution lives in its own folder at the top level, with its own README covering what it does, how to run it, and what credentials it needs.

## Ground rules

- Never commit secrets. API keys, OAuth client files and tokens go in a local `.env` file or a secrets manager, never in the repo.
- Keep customer data out of the repo. Use sample or synthetic data for development.
- Work on a branch and merge through a pull request.
