#!/bin/sh
# Show the certificate chain your server really sends.
# Replace example.com with your hostname.
openssl s_client -connect example.com:443 -servername example.com -showcerts </dev/null
