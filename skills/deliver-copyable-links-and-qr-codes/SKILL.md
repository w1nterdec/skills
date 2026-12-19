---
name: deliver-copyable-links-and-qr-codes
description: "Use when delivering a link or QR code the user must copy, scan, or import on another device, when the user asks 把链接发我 or 要二维码, or when a previous link/QR delivery failed to import or scan."
license: MIT
metadata:
  version: "1.0.0"
  author: w1nterdec
---

# Deliver Copyable Links and QR Codes

## Put the link in the message body

- Paste the full URL as plain text in the message body whenever a link is the point of the message, whether the user asked for it, you are sending it proactively, or a handoff prepared it for you. Copy a prepared plain text link into the body verbatim instead of converting it into a card or a markdown link alone.

- Put a short label and the URL on the same line, or put the URL in a code block for an import link. Do not leave a bare URL alone on its own line, because the client can lift it into a link card and leave a blank line where the copyable text was.

- Treat a link card, a markdown link, a file attachment and a QR image as accompaniments only. Never let one of them stand in for the copyable URL.

- Scan the final draft before sending and confirm the URL string appears character for character in the text itself. A colon followed by a blank line, or a URL that exists only in a card or attachment, means the link is not in the message yet, so fix the draft before it goes out.

- Change the delivery form when the user repeats a request for the link. Assume the previous form was not usable and do not resend the same card with more explanation around it.

- Keep the text around the URL short. Put expiry and next step after the URL so the user can copy first and read after.

## Make the QR code scannable

- Generate the QR image square and preserve its aspect ratio through every resize, crop and attachment step.

- Keep the quiet zone around the code and avoid compression or scaling that blurs the modules.

- Decode the finished image file yourself with a local decoder before sending it and confirm the decoded payload matches the intended URL exactly.

- Send the verified original image and include the same URL as labelled plain text on one line as a fallback.

- Regenerate at a larger square size when a decode check fails or the user reports a squashed image. Do not ask the user to try scanning a distorted code again.

## Host an import file so the client can fetch it

- Open the hosted URL yourself before sending it and check the status, content type and size the importing client will receive.

- Choose a host the user's device and network can reach, not only a host that works from your own machine.

- Switch route after a timeout instead of resending the same link. Offer a local file for direct import, a smaller file, or a host the user already controls and approves.

- Warn the user before a URL import when the importing client may fetch through its old proxy or VPN settings. Tell them to pause that routing or use a direct connection first, and offer local file import as the fallback.

- Check the server log when one is available and an import fails. Separate a request that never arrived from a request the server rejected before you change anything.

## Close the loop after import

- Put a file that carries credentials behind an unguessable random path with a short expiry and send it only to the user in their private chat.

- Ask the user to confirm the import worked and treat the delivery as unfinished until they do.

- Revoke or delete the hosted copy as soon as the user confirms and tell them it is down.

- Reissue a fresh short-lived link for a second device rather than leaving the first one up, and revoke it again after that import.

## Available connectors

- Search your agent's connector/skill catalog for related capabilities before building your own.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate the QR image only after the hosted URL is final and verified, so the code never points at a link you later replace.

- Keep the file name extension and content type the importing client expects when you host or trim a configuration file.

- Ask which device the import is for when the answer changes the form, such as a QR image for a phone and a plain text URL for a computer.
