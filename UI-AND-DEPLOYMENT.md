# Umbrella — Interface and Private Hosting

**Updated:** 2026-11-20. Interface choices below are agreed direction; the named VPN/HTTPS setup is a recommendation, not a deployed system.

## 1. Start with files and HTML

**Agreed direction:** the lowest practical footprint, the highest useful return, and a direct connection to the filesystem. Begin with an ordinary browser directory listing inspired by a Debian CD mirror. Use real files and folders, simple HTML, and a little CSS. Browsing should work without a JavaScript framework or an AI service.

The initial read-only listing follows the names-only simplicity of a plain `ls`: show the current directory, a `../` link to its parent within the exposed roots, and entries by name, with `/` marking directories. Selecting a directory opens its listing; selecting a file opens or downloads it. Omit dates, sizes, sorting controls, and other enhancements until they prove useful. Near, Touch, and Couch modes use the same layout with different text sizes and spacing.

Develop against configurable sample roots and select real roots during deployment. Browsing stays within selected roots; inaccessible folders should be reported clearly. Uploads, editing, history, and search are later capabilities.

nginx can generate a basic [HTML directory listing](https://nginx.org/en/docs/http/ngx_http_autoindex_module.html). A custom server-rendered listing can add the desired typography and controls. Raw autoindex alone does not implement uploads, editing, history, or application permissions; those require additional code.

Add capabilities in small steps:

| Capability | Supporting piece |
| --- | --- |
| Browse and download selected files | nginx or simple generated HTML |
| Upload, rename/move, edit | Small backend with explicit permissions and action handling |
| History, compare, restore | Git-backed actions and a reviewed recovery design |
| Search, classification, relationships | Derived indexing and optional analysis jobs |

No file-manager product or source fork has been selected. The [architecture](ARCHITECTURE.md#filesystem-first-starting-point) separates this first slice from the larger shared foundation.

## 2. Typography and everyday use

**Selected for the initial interface:** [JetBrains Mono](https://www.jetbrains.com/lp/mono/), served locally, with a monospace fallback, comfortable spacing, and readable file names and controls. Preserve the font's license when distributing it. Futura, Hind, Libre Baskerville, and other previously explored faces are historical alternatives, not simultaneous requirements.

The screen should hold what the user chooses and support the sense of containment and co-regulation described in the [vision](VISION.md#a-screen-that-holds-things-for-you). The web interface should work on an iPhone, at a desk, and across the room. Basic access and control must remain possible headlessly and without AI.

## 3. Screen size and viewing distance

**Accepted:** layout responds to the viewport and a manually selected viewing mode. Do not infer viewing distance from screen dimensions alone. Remember the mode per device and allow an override.

| Mode | Intended feel |
| --- | --- |
| Near | Comfortable desk use; denser information and mouse/keyboard navigation |
| Touch | Finger-friendly targets and spacing for phone/tablet use |
| Couch | Large text and targets, fewer elements, keyboard/remote navigation across the room |

Use shared HTML/CSS with tested sizes rather than separate applications. A framework has not been selected or required for this slice.

Browser chrome may still be too small under i3wm even when page content is enlarged. An optional Chromium application window can avoid relying on browser toolbars for routine navigation. An installed PWA remains a later possibility. Neither is required for ordinary browser access.

## 4. One private front door

**Agreed direction:** open one private HTTPS address over a VPN and reach the tools from there. Prefer paths such as `/files/`, `/media/`, and `/tools/` where supported. Each application must support or be adapted for its path prefix, redirects, cookies, and any WebSocket connections. Subdomains remain an exception when required, rather than a prerequisite for every tool. Shared entry does not automatically establish shared login or unrestricted data access.

```text
iPhone / desktop browser
  -> VPN
  -> private DNS name + HTTPS
  -> nginx
       -> selected filesystem content
       -> small backend / application routes as needed
            -> Git and future structured-data services
```

Restrict HTTP/HTTPS access to the VPN interface or equivalent firewall rules; keep backend listeners private. Installing a VPN alone does not restrict a public web listener. Do not serve `.git` directories, private keys, credentials, or arbitrary machine roots. VPN membership and application read/write permissions have separate roles; the application authentication model remains open. PostgreSQL is never directly exposed to browsers.

## 5. Recommended VPN: WireGuard

**Recommendation:** native [WireGuard](https://www.wireguard.com/) on the server, with the [WireGuard iOS app](https://www.wireguard.com/install/) on the iPhone. It fits the small, self-hosted direction and does not require a commercial coordination service. Run ordinary Debian services rather than introducing containers just for this deployment. This is a recommendation pending the actual network and host choice, not a change already made to any machine.

The setup needs a reachable VPN endpoint, a key per device, tunnel routes, and DNS configuration. A home server may need router UDP forwarding and dynamic DNS. Carrier-grade NAT or blocked inbound traffic may require a reachable relay/endpoint or a different approach; check this before committing to a topology. Use split-tunnel routing for Umbrella's private network unless routing all device traffic through it is wanted. See the [WireGuard quick start](https://www.wireguard.com/quickstart/).

OpenVPN remains an alternative if an existing installation or network requirements justify it. If direct WireGuard setup or reachability creates too much ongoing work, evaluate [Tailscale for managed coordination and NAT traversal](https://tailscale.com/kb/1082/firewall-ports). It introduces an external service dependency, so it is an alternative rather than a mandatory Umbrella account. See [Tailscale's open-source/service distinction](https://tailscale.com/opensource).

## 6. Recommended HTTPS: nginx and automated DNS validation

**Recommendation:** use one name under a domain the owner controls, a Let's Encrypt certificate, and nginx to terminate HTTPS. A private DNS resolver reachable through the VPN maps that name to the server's VPN address. The domain and DNS provider have not been chosen; an illustrative address is `https://umbrella.example.com/`.

Use [ACME DNS-01 validation](https://letsencrypt.org/docs/challenge-types/#dns-01-challenge): an ACME client places a temporary TXT record in public DNS to prove control of the name. The website itself stays VPN-only; public inbound ports 80 and 443 are not needed for this validation. The VPN endpoint still has its own reachability requirements.

Automate certificate issuance and renewal with an ACME client such as [Certbot with a DNS-provider plugin](https://eff-certbot.readthedocs.io/en/stable/using.html#dns-plugins). Use a DNS API that supports unattended renewal, narrowly scoped credentials kept outside Git and downloadable content, and a renewal/deploy hook that reloads nginx after a successful renewal. Confirm renewal and browser trust before treating the setup as ready. No provider-specific commands or production configuration are supplied until the domain, DNS provider, and host are known.

A publicly trusted certificate avoids installing a custom certificate authority on each iPhone. Certificate names are normally published in Certificate Transparency logs even though access to the site remains private. If no public domain is wanted, a private CA is another option, with certificate-trust enrollment and maintenance on each client. If Tailscale is chosen instead, it provides a separate [HTTPS certificate path](https://tailscale.com/docs/how-to/set-up-https-certificates).

## 7. Hosting and maintenance

**Host not selected:** the existing Debian computer and Raspberry Pi 4 remain candidates. Check actual storage, media workloads, and reachability before choosing. Start with native services and the minimum components needed for the first file-browser slice; PostgreSQL and AI are added when the capabilities using them need them.

Provide supported component versions, reproducible setup, user-controlled upgrades, and understandable rollback and restore procedures. The operating goal is a stable way to run tools, without repeated migration between hosting, containers, virtual machines, or orchestration platforms. Off-site backups, snapshot scheduling, and encryption-key recovery remain to be designed; see [data and history](DATA-AND-HISTORY.md).
