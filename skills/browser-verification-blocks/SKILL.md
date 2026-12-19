---
name: browser-verification-blocks
description: "Use when a live browser task hits a human-verification challenge (captcha, checkbox, 'verify you are human') or ends stuck on a verification page, or the user says 验证码, 人机验证, or 浏览器卡住了."
license: MIT
metadata:
  version: "1.0.0"
  author: w1nterdec
---

# Browser Tasks Blocked by Human Verification

## Recognise the block

- Treat a page as blocked when it shows a human verification challenge or a message that asks you to verify you are human.

- Treat verification as still blocked when the checkbox returns to unchecked or the page returns to the challenge after you try it.

- Treat a browser task that ends on a verification page as blocked even when the page keeps showing a loading message.

- Report the account as not created and the login as not complete while verification is still uncleared.

## Stop after one attempt and hand over control

- Try to pass verification once in the channel the user chose.

- Stop retrying the same page and channel after that one attempt fails.

- Tell the user in one short message which step blocked the task and what you already tried and what is still undone.

- Open the browser for the user to complete verification themselves when they ask for manual control.

- Wait for the user to say verification passed before you resume the task.

- Switch to a different browser channel only when the user asks for that channel.

- Try once more only when the user explicitly asks you to keep trying and then stop again if it still blocks.

## Protect saved logins after a block

- Do not submit a saved password or approve a saved login prompt after a verification block unless the user confirms that exact login in that moment.

- Stop and ask the user how to proceed when a saved login prompt appears after a block.

- Accept a refusal of a saved login without asking again in the same task.

## Available connectors

- Cloudflare for managing Cloudflare resources through its API once the account exists, not for creating the account through the browser.

- 1Password for choosing a saved login to sign in to websites in the agent browser.

- Search your agent's connector/skill catalog for related capabilities before building your own.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Complete verification on the user's own device first and then let Muse resume the remaining steps.

- Use an API or connector for the task when one exists instead of creating the account through the browser.

- Ask the user to create the account themselves when verification keeps blocking every channel and then help with setup after the account exists.
