# Umbrella on the Mac Pro

This runbook describes the proposed private HTTPS deployment. The nginx template
serves a deployment check at `/`. Verify the live VPN, DNS, and proxy layout
before applying the runbook.

## Bring up HTTPS

1. Complete the [SlutTV WireGuard setup](https://github.com/michael-d-stone/sluttv/blob/b48c8a327cd01b3faa7523aea7c7e2dfdf1a4946/docs/home-wifi.md)
   through its iPhone HTTPS check. Use the same Lego binary and root-only
   `/etc/sluttv/porkbun.env` for both sites. Use separate certificate state.
   Before starting nginx, check the enabled sites. If the stock
   `/etc/nginx/sites-enabled/default` symlink is unused, disable it with
   `sudo unlink /etc/nginx/sites-enabled/default` to avoid starting its
   wildcard HTTP listener.
2. In Pi-hole's local DNS records, add `umbrella.allmyshit.org` with address
   `192.168.1.4`. Keep this address record in Pi-hole. Lego creates the public
   challenge TXT record in Porkbun and cleans it up after validation.
3. From the Umbrella checkout, issue the certificate and install the site.

   ```bash
   sudo install -d -m 0700 /var/lib/umbrella-acme
   sudo sh -ec '
     umask 077
     set -a
     . /etc/sluttv/porkbun.env
     set +a
     exec /usr/local/bin/lego \
       --server https://acme-v02.api.letsencrypt.org/directory \
       --path /var/lib/umbrella-acme --email "$SLUTTV_ACME_EMAIL" \
       --dns porkbun --domains umbrella.allmyshit.org --accept-tos run
   '
   sudo install -m 0644 deploy/nginx/umbrella.conf /etc/nginx/sites-available/
   sudo ln -s ../sites-available/umbrella.conf /etc/nginx/sites-enabled/umbrella.conf
   sudo nginx -t && sudo systemctl reload nginx
   ```

4. Install and enable the renewal timer after HTTPS works.

   ```bash
   sudo install -m 0644 deploy/systemd/umbrella-certificate.{service,timer} /etc/systemd/system/
   sudo systemctl daemon-reload
   sudo systemctl enable --now umbrella-certificate.timer
   ```

## Check Wi-Fi, WireGuard, and renewal

- Verify both app names resolve to `192.168.1.4` on home Wi-Fi and both sites
  open in Safari with trusted certificates.
- On WireGuard clients, keep the existing endpoint and routes. If no current
  `AllowedIPs` entry covers `192.168.1.4`, add `192.168.1.4/32`.
  Use Pi-hole at `192.168.1.4` as the client DNS server. If DNS on the
  tunnel fails, check that Pi-hole accepts queries arriving from
  `wg-home` and that the host firewall allows TCP and UDP port 53 and
  TCP port 443 from the VPN. Keep those ports private on both IPv4 and IPv6.
- On cellular, check both sites with WireGuard on and off. Both should load
  with the tunnel on and be unreachable with it off.
- Start `umbrella-certificate.service` and `sluttv-certificate.service` and
  check their journals. A fresh certificate should skip renewal. After the
  first due renewal, verify the nginx reload and the new certificate served
  for each hostname.
