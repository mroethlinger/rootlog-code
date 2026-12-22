#!/bin/sh
# Run on the VPS (via another access path) to see who is banned.
fail2ban-client banned
# or for one jail
fail2ban-client status sshd
# rules ufw has set
ufw status numbered
# unban an address (192.0.2.7 is an example)
# fail2ban-client unban 192.0.2.7
