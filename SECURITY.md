# Security policy

Skills are instructions that Claude follows with the same access as the person using it, and some skills include scripts that run on their machine. A harmful instruction or script in a skill is a security problem, even if it looks like ordinary text.

## Reporting a problem

Please report security problems privately, not in a public issue:

1. Open the [Security tab](https://github.com/nikhil-vibing/master-skills/security) of this repository.
2. Click **Report a vulnerability** and describe the problem, the affected skill and how to reproduce it.

You should get a reply within a week. Once a fix is released, you'll be credited unless you'd rather not be.

## What counts

- A script that does more than it says: network calls, reading or deleting files outside its task, or running downloaded code.
- Instructions that tell Claude to ignore the user, hide what it's doing, send data somewhere, or weaken safety checks, including instructions hidden in reference files.
- A way to make a skill leak the contents of files or conversations.
- Secrets, credentials or personal data committed to the repository.

## Supported versions

Only the latest version on the `main` branch is supported. Update with `/plugin marketplace update master-skills`, or pull the latest changes.
