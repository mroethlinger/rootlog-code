**English** · [Deutsch](README.de.md)

# TIL: Alexa skill TLS handshake error and the certificate chain

Published: 2026-12-17

📖 **Read the article on the blog:** [TIL: Alexa skill TLS handshake error and the certificate chain](https://www.xabasul.de/en/2026/home-assistant/til-alexa-skill-tls-kette/) ([in German](https://www.xabasul.de/2026/home-assistant/til-alexa-skill-tls-kette/))

A custom Alexa skill failed the TLS handshake because the served chain lacked a cross-signed intermediate. These snippets show the chain, append the missing certificate and renew via ACME.

## Files

| File | Purpose |
|---|---|
| [check-chain.sh](check-chain.sh) | Show the chain the server sends |
| [append-cross-cert.sh.example](append-cross-cert.sh.example) | Append the cross-signed intermediate |
| [lego-ionos.sh.example](lego-ionos.sh.example) | Renew via ACME with the IONOS DNS challenge |

## Requirements

- OpenSSL; lego for the renewal
- A web server with your own certificate

## Adjust before use

Replace `example.com`, file names, e-mail and the ACME credentials (`IONOS_API_KEY`, `EAB_KID`, `EAB_HMAC`) with your own.

---

⬅️ **Back to the article:** [TIL: Alexa skill TLS handshake error and the certificate chain](https://www.xabasul.de/en/2026/home-assistant/til-alexa-skill-tls-kette/)
