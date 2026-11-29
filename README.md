# roost

**Never miss what your documents say is due.** Roost finds deadlines in bills, leases and bookings, shows the line each date came from, and emails you when something is due within a week.

[Try Roost](https://roost-b6xbd.sprites.app) · Built for [Hacksgiving 2026](https://fly.io/hacksgiving/)

## Try it

1. Sign in with an emailed code or link.
2. Choose **Try sample documents**, add a PDF, Word (.docx), Markdown or text file, or forward an email from your sign-in address to `roost-nest@agentmail.to`. Roost reads the email body.
3. Open **Coming up** for your deadlines. Use **Ask** to find an answer in your documents and **Settings** to manage reminders or delete your account.

Demo files are stored in the owner's Box account. Use sample files or documents without sensitive information. The demo holds 40 accounts, with 10 files and 10 MB per account. User data is deleted after judging on Dec 1, 2026.

## How it works

A **Fly.io Sprite** runs the Python standard-library service. Fixed rules extract deadlines, and GitHub Actions triggers the morning reminder run.

- **Box** stores files in a folder per user.
- **Pinecone** embeds and reranks passages to find the right document for Ask.
- **AgentMail** receives forwarded emails and sends sign-in codes and reminders.

The Sprite reaches all three through Sprites connectors.

## Develop

```sh
python3 -m unittest discover -s tests -t .
python3 scripts/preview.py
```

Tests use fakes. The preview serves local pages at [localhost:8765](http://localhost:8765) and uses the live API. Sign-in there creates a real demo account.

[Setup, deployment and operations](AGENTS.md#sprite-setup) · [Design](DESIGN.md) · [Development plan](development_plan.md)
