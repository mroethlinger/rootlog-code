#!/bin/bash
# Runs on the VPS. Called through a restricted SSH key (forced command),
# receives the current home IP in SSH_ORIGINAL_COMMAND and whitelists it in fail2ban.
set -eu
BASE="127.0.0.1/8 ::1"
STATE=/var/lib/fail2ban/home-ip
IP="${SSH_ORIGINAL_COMMAND:-}"

# accept a valid public IPv4 only
if ! [[ "$IP" =~ ^([0-9]{1,3}\.){3}[0-9]{1,3}$ ]]; then echo invalid; exit 1; fi
IFS=. read -r a b c d <<< "$IP"
for o in $a $b $c $d; do [ "$o" -le 255 ] || { echo invalid; exit 1; }; done
case "$a.$b" in 10.*|127.*|0.*|192.168|169.254) echo invalid; exit 1;; esac
[ "$a" -ge 224 ] && { echo invalid; exit 1; }

OLD=$(cat "$STATE" 2>/dev/null || true)
printf '[DEFAULT]\nignoreip = %s %s\n' "$BASE" "$IP" > /etc/fail2ban/jail.d/zz-homeip.local

for jail in $(fail2ban-client status | sed -n 's/.*Jail list:[[:space:]]*//p' | tr -d ','); do
  [ -n "$OLD" ] && [ "$OLD" != "$IP" ] && fail2ban-client set "$jail" delignoreip "$OLD" || true
  fail2ban-client set "$jail" addignoreip "$IP"
  fail2ban-client set "$jail" unbanip "$IP" || true
done
echo "$IP" > "$STATE"
logger -t set-home-ip "home IP is $IP"
