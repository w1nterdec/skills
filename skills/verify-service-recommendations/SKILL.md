---
name: verify-service-recommendations
description: "Use before recommending any external service, subscription, provider, VPN/airport, or paid tool, or when the user asks 推荐, 哪家好, or 靠谱吗 about a service. Skip for products with a dedicated shopping skill."
license: MIT
metadata:
  version: "1.0.0"
  author: w1nterdec
---

# Verify Service Recommendations Before Recommending Them

## Open the source yourself

- Open each candidate link yourself with `browser.open` or `browser.browse` before you name it as an option.

- Do not present a link you have not opened in this task.

- Read the page for the exact plan, price, limits and support contact it states.

- Record what the page shows and what it does not show.

## Check age and independent evidence

- Check the domain registration date and compare it with any claimed operating history.

- Treat a mismatch between claimed age and registration as a reason to pause the recommendation.

- Search for dated independent tests, outage reports and user reports from recent months.

- Prefer dated evidence over ranking lists, affiliate roundups and undated claims.

- Note when you find no independent evidence and say so in the result.

## Confirm fit for the user

- Confirm the service works with the client, format or region the user needs before you recommend it.

- Check support responsiveness and refund terms from dated reports or the provider page.

- Compare each candidate against the constraints the user stated, such as exit location, cost and maintenance burden.

- Drop a candidate that fails a stated constraint even when a ranking list rates it highly.

## Present verified results

- Separate verified facts from provider claims in the answer.

- State what you opened, what dated evidence you found and what remains unverified.

- Recommend a small test step before any larger commitment when evidence is thin.

- Retract a candidate in the same conversation when new evidence contradicts an earlier claim.

## Available connectors

- Search your agent's connector/skill catalog for related capabilities before building your own.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to try the smallest plan first and report back before you recommend a longer commitment.

- Use an established provider with a long operating history when the user values reliability over price.

- Ask the user which constraint matters most when verified candidates trade off price, location and support.
