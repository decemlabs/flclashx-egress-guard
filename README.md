<p align="center">
  <img src="docs/images/logo.svg" width="120" height="120" alt="FlClashX Egress Guard logo">
</p>

<h1 align="center">FlClashX Egress Guard</h1>

<p align="center">
  <b>A menu-bar kill switch for <a href="https://github.com/flclashx/FlClashX">FlClashX</a> on macOS.</b><br>
  When FlClashX or its TUN drops, your Mac's internet locks instead of quietly going direct. Your LAN keeps working.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-0E6F8F" alt="License: MIT"></a>
  <a href="#system-requirements"><img src="https://img.shields.io/badge/macOS-13%2B-0E6F8F?logo=apple&logoColor=white" alt="macOS 13 or later"></a>
  <a href="#system-requirements"><img src="https://img.shields.io/badge/Apple%20silicon-arm64-0E6F8F" alt="Apple silicon"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.2.0-0E6F8F" alt="Version 1.2.0"></a>
  <a href="https://github.com/flclashx/FlClashX"><img src="https://img.shields.io/badge/works%20with-FlClashX-0E6F8F" alt="Works with FlClashX"></a>
</p>

<p align="center"><b>English</b> · <a href="README.zh-CN.md">简体中文</a></p>

This fork tracks the original Guard in `main` and ships the FlClashX version from `flclashx`. [Merge upstream updates into the fork](docs/UPSTREAM.md).

<p align="center">
  <img src="docs/images/banner.svg" width="100%" alt="FlClashX Egress Guard: when FlClashX drops, the public internet locks while the LAN keeps working">
</p>

<p align="center"><img src="docs/images/ui-demo.en.gif" width="660" alt="English interface sample states: first launch, user action needed, protected, internet locked and reconnected"></p>

## Contents

- [What it does](#what-it-does)
- [Quick start](#quick-start): build, install, guided setup
- [Everyday use](#everyday-use)
- [Typical scenarios](#typical-scenarios)
- [System requirements](#system-requirements) · [Settings](#settings) · [Uninstall](#uninstall)
- [FAQ](#faq) · [Verify protection](#how-to-verify-protection-works) · [Troubleshooting](#troubleshooting) · [Security and privacy](#security-and-privacy)
- [Roadmap](#roadmap) · [Feedback](#feedback) · [Acknowledgements](#acknowledgements) · [License](#license)

## What it does

With FlClashX's TUN mode on, your Mac's traffic goes through FlClashX. But if FlClashX quits, crashes, restarts for an update or loses its TUN, macOS silently switches back to a direct connection. Your apps keep working, just not through FlClashX, and nothing tells you.

FlClashX Egress Guard stops that from happening:

- **Locks the internet when FlClashX stops.** The OS notifies the guard when FlClashX's core exits, so locking is usually almost immediate. TUN and route changes are checked roughly once a second.
- **Nothing gets around FlClashX.** While connected, apps can only go online through FlClashX. That includes background services and command-line tools that ignore proxy settings.
- **Your local network keeps working.** Printers, NAS, AirPlay, your router and `localhost` stay reachable even while the internet is locked.
- **Guided reconnection.** Click **Reconnect FlClashX**, then follow the wizard to check protection and test the connection.
- **Automatic reconnect.** When enabled, Guard starts at login and reconnects whenever you or macOS open FlClashX.
- **Optional boot protection.** Every session starts locked, until you connect FlClashX.
- **Simple and private.** Your password is needed only once. FlClashX's subscriptions, rules and DNS are left untouched. There's no telemetry, and one button undoes everything.

It works with the firewall built into macOS, so there's nothing else to install.

<p align="center">
  <img src="docs/images/overview.svg" width="100%" alt="Left: with FlClashX connected, apps reach the internet only through FlClashX and the LAN works. Right: when FlClashX quits or its TUN goes down, the public internet is locked and the LAN still works.">
</p>

*The screenshots and animation render the app’s actual views with sample states; they do not record a live network change.*

## Quick start

Allow about five minutes. Follow the app's prompts to authorize it, connect FlClashX and check protection.

### Before you start

- [ ] **An Apple silicon Mac** (M1 or newer) **with macOS 13 Ventura or later.** Check under Apple menu › About This Mac.
- [ ] **FlClashX 0.5 in the main Applications folder** (`/Applications/FlClashX.app`), with **TUN** authorized and working. Use a macOS administrator account to authorize TUN. In the Chinese interface this switch is called **虚拟网卡**.
- [ ] **Your Mac's administrator password.**
- [ ] **Command Line Tools for Xcode.** If they're missing, macOS offers to install them the first time the app needs them; click **Install**.
- [ ] **No other VPN or firewall app running**, and **Internet Sharing turned off**.

### Step 1: Build from source

Run the build from this source directory.

```sh
mkdir -p build
sh app/build.sh "build/FlClashX Egress Guard.app"
```

Open the `build` folder in Finder. The app is displayed as **FlClashX Egress Guard** in English. Keep the bundle filename `FlClashX Egress Guard.app` for boot protection.

### Step 2: Move it into your personal Applications folder

Put the app in the **Applications folder inside your home folder** (`~/Applications`), not the main one, and **keep its name unchanged**. Boot protection looks for it there.

1. In Finder choose **Go › Home** (⇧⌘H).
2. Open the **Applications** folder there. If there isn't one, create a folder named exactly `Applications`.
3. Drag **FlClashX Egress Guard** into it.

<p align="center"><img src="docs/images/install-move.svg" width="100%" alt="Home folder, then Applications, then FlClashX Egress Guard.app"></p>

### Step 3: Open it the first time

The app is signed locally but **not notarized by Apple**, so macOS asks you to confirm the first launch:

1. Double-click the app. macOS says it can't verify it; click **Done**.
2. Open **System Settings › Privacy & Security**, scroll down to **Security**, and click **Open Anyway** next to *FlClashX Egress Guard*.
3. Enter your Mac password, then click **Open**.

On macOS 13 or 14 you can instead Control-click the app and choose **Open**, then **Open** again. You only do this once.

<p align="center"><img src="docs/images/install-open.svg" width="100%" alt="Illustration: double-click, click Done, then System Settings › Privacy & Security › Open Anyway, enter your password and click Open"></p>

### Step 4: Authorize once (①)

Click the menu-bar shield, then **Open panel**. At the bottom right of the **Egress protection** window, click **Authorize once** and enter your Mac password in the macOS dialog. The footer changes to **System helper authorized**. From now on, turning protection on and off won't ask for your password.

<p align="center"><img src="docs/images/ui-first-run.en.png" width="600" alt="App panel on first launch: ① Authorize once at the bottom right, ② Turn on daily protection"></p>

### Step 5: Turn on daily protection (②)

Click **Turn on daily protection**. If you skipped step 4, the app asks for authorization first and then carries on.

The panel shows four steps as it checks everything. If it says **Action needed**, do what it asks, then click **Continue**:

| The panel asks… | What to do |
| --- | --- |
| Click the FlClashX menu-bar icon and choose Quit… | Click FlClashX's menu-bar icon and choose **退出** (*Exit*). When the icon disappears, click **Continue**. The app reopens FlClashX in protected mode. |
| Open FlClashX and make sure TUN is on… | Open FlClashX, turn on **虚拟网卡** (*TUN*), then click **Continue**. |

<p align="center"><img src="docs/images/ui-step-waiting.en.png" width="600" alt="Step 2 of 4 waiting for you: quit FlClashX from its menu-bar icon, then click Continue"></p>

### Step 6: Done

When the panel shows **On** with a green dot, you're protected. The app has checked the firewall and received a public HTTPS response through FlClashX. Close the window whenever you like. Protection keeps running and the shield stays in the menu bar.

<p align="center"><img src="docs/images/ui-connected.en.png" width="600" alt="Daily protection On"></p>

> [!TIP]
> Want the Mac to *start* locked, too? Turn on [boot protection](#boot-protection-optional). It's one more click.

## Everyday use

### The menu-bar shield

Guard starts as a shield in the menu bar. Click it for a quick status, or choose **Open panel** to show the settings window. The power button quits the menu-bar app. **Quitting the app doesn't turn protection off.**

The footer's **GitHub repository** link opens the source in your default browser. **About** shows the app name, version, MIT license, repository and author profile.

<p align="center"><img src="docs/images/ui-menubar.en.png" width="348" alt="Menu-bar popover: Daily protection On, Boot protection On, buttons Refresh status and Open panel"></p>

| Icon | Panel shows | Meaning |
| :---: | --- | --- |
| <img src="docs/images/menubar-connected.en.png" height="30" alt="checkmark shield"> | **On** | Protected. Apps go online only through FlClashX. |
| <img src="docs/images/menubar-locked.en.png" height="30" alt="lock shield"> | **Internet locked** | FlClashX quit or lost its TUN. The LAN still works. Click **Reconnect FlClashX** to start the wizard. |
| <img src="docs/images/menubar-off.en.png" height="30" alt="crossed shield"> | **Off** | Protection is off. Apps use the network normally. |
| <img src="docs/images/menubar-unknown.en.png" height="30" alt="exclamation shield"> | **Not checked** / **Re-check** | Something changed, for example FlClashX just started or quit. Click the shield to check. |

### When it says Internet locked

That's the kill switch doing its job. Click the shield, then **Open panel**, then **Reconnect FlClashX** to start the four-step wizard:

1. **Check status:** the app reads the current protection rules.
2. **Connect FlClashX:** the app starts FlClashX with the dedicated identity if needed. If prompted to quit FlClashX first, quit it from its menu-bar icon, then click **Continue**. If prompted about TUN, turn on **虚拟网卡** (*TUN*) in FlClashX, then click **Continue**.
3. **Apply rules:** the app loads the protection rules and reads them back to verify them.
4. **Test connection:** the app sends HTTPS requests to Cloudflare and Google. When either responds and the firewall is still verified, the panel shows **On** in green.

<p align="center"><img src="docs/images/ui-locked.en.png" width="600" alt="Internet locked: click Reconnect FlClashX"></p>

### Boot protection (optional)

Without it, protection lasts until you restart. With it, your Mac starts with the internet locked, and the shield appears in the menu bar after you log in; open it, click **Reconnect FlClashX** and follow the wizard.

Click **Turn on boot protection**. To stop it later, click **Turn off boot protection…**; this only affects future restarts. If it ever shows **Login launch incomplete**, click **Complete login launch**.

<p align="center"><img src="docs/images/ui-boot.en.png" width="600" alt="Boot protection card with Turn on boot protection highlighted"></p>

> [!TIP]
### Automatic reconnect

Turn on **Automatic reconnect** in Guard if you launch FlClashX from Finder or have FlClashX open at login. Guard starts in the menu bar at login. When it sees FlClashX running with the ordinary user group, it locks public traffic, asks macOS to quit that instance, and reopens it with the dedicated group. It verifies TUN before restoring access.

If FlClashX quits or crashes, the firewall locks until FlClashX opens again. **Boot protection** covers the earlier period before you log in. **Remove all protection** turns automatic reconnect off.

### After a restart

- **Boot protection on:** click the shield, then **Open panel** and **Reconnect FlClashX**, and follow the wizard.
- **Boot protection off:** open **FlClashX Egress Guard** from `~/Applications`, click **Turn on daily protection** again and follow the wizard.

### Back to normal internet

**Remove all protection…** turns protection off and restores your original setup. If FlClashX is still running, quit it and click the button once more to finish cleaning up.

<p align="center"><img src="docs/images/ui-restore.en.png" width="600" alt="Remove all protection… highlighted"></p>

### Updating the app

Quit the menu-bar app (protection keeps running), replace `~/Applications/FlClashX Egress Guard.app` with the new version and open it. Click **Authorize once** again when it asks; each version needs its own authorization.

If the old version used a different bundle name, install the new one as `FlClashX Egress Guard.app`. Choose **Complete login launch** if the panel offers it, so macOS uses the new path at login.

If the previous build protected the original FlClash client, use **Remove all protection** in that build before switching to FlClashX.

**View log** shows a simple history of checks: time, check name, pass or fail.

## Typical scenarios

- **Everyday proxy use without silent leaks.** FlClashX crashes, an update restarts it, or you quit it by mistake: your Mac goes offline instead of going direct.
- **Every session starts locked.** With boot protection, apps that start at login (cloud sync, chat, browsers restoring tabs) can't get online before FlClashX is connected.
- **Keep command-line tools and background services on the proxy.** Scripts, package managers, AI coding agents and system services can only get out through FlClashX.
- **Home or office LAN while locked.** Printing, NAS, AirPlay, SSH to a Raspberry Pi and local dev servers keep working.
- **Wi-Fi with a login page** (hotels, airports). While the internet is locked, the login page can't load. Click **Remove all protection…**, log in, then turn protection back on.

## System requirements

| | |
| --- | --- |
| Mac | Apple silicon (M1 or newer). |
| macOS | 13 Ventura or later. |
| FlClashX | Version 0.5 installed at `/Applications/FlClashX.app`, with TUN (虚拟网卡) authorized and working. |
| Other | An administrator account. Command Line Tools for Xcode. No other VPN or firewall app active; Internet Sharing off. |

## Settings

| Button | What it does |
| --- | --- |
| **Authorize once** / **Revoke authorization…** | Lets the app manage protection without asking for your password, or takes that permission back. Protection itself is unaffected. |
| **Turn on daily protection** / **Reconnect FlClashX** | Starts the wizard to connect FlClashX, verify protection rules and test the connection. Protection lasts until you restart or remove it. |
| **Turn on automatic reconnect** | Starts Guard at login and reconnects on the next ordinary FlClashX launch. |
| **Turn on boot protection** / **Turn off boot protection…** | Starts every session with the internet locked. |
| **Remove all protection…** | Restores your original setup. |
| **Refresh status** · **View log** | Re-checks the status · opens the log. |

In FlClashX, just keep **虚拟网卡** (*TUN*) on. Its rules, subscriptions, proxy groups and DNS are yours to change as usual.

## Uninstall

1. In the app, click **Remove all protection…** and confirm. If FlClashX was running, quit it and click the button once more.
2. Click **Revoke authorization…**.
3. Quit the menu-bar app (shield › power button) and move **FlClashX Egress Guard** to the Trash.
4. Optional: delete `~/Library/Logs/FlClashEgressGuard` and `~/Library/Preferences/local.flclash.egressguard.control.plist`.

From now on, open FlClashX the usual way.

<details>
<summary><b>If the app won't open</b>, use Terminal</summary>

```sh
sudo "$HOME/Applications/FlClashX Egress Guard.app/Contents/Resources/egress-guard" rollback
sudo "$HOME/Applications/FlClashX Egress Guard.app/Contents/Resources/guard-authorize" remove "$(id -u)"
```

The first command removes the protection, the second removes the authorization. If the first says FlClashX is still in use, quit FlClashX and run it again.

</details>

## FAQ

<details>
<summary><b>Does it change my FlClashX settings?</b></summary>

No. Subscriptions, rules, overrides, proxy groups and DNS stay exactly as they are.
</details>

<details>
<summary><b>Does it work with other clients or VPNs (Clash Verge, ClashX, Surge…)?</b></summary>

No. It's made for FlClashX. Other VPNs generally won't work while protection is on.
</details>

<details>
<summary><b>Do I need to keep the app open?</b></summary>

No. Protection keeps running after you close the window or quit the app.
</details>

<details>
<summary><b>I quit FlClashX on purpose. Why is my internet gone?</b></summary>

That's the kill switch. Click **Reconnect FlClashX** and follow the [reconnection wizard](#when-it-says-internet-locked), or **Remove all protection…** to use the internet without it.
</details>

<details>
<summary><b>Will my printer, NAS, AirPlay or local servers keep working?</b></summary>

Yes, as long as they're on your local network. Addresses in `100.64.0.0/10` (used by Tailscale, for example) don't count as local.
</details>

<details>
<summary><b>Does protection survive a restart?</b></summary>

Daily protection doesn't, so click **Turn on daily protection** again after restarting and follow the wizard. Turn on boot protection if you want every session to start locked.
</details>

<details>
<summary><b>Why Cloudflare and Google?</b></summary>

Cloudflare at `1.1.1.1` tests HTTPS without DNS. Google tests HTTPS by hostname. One response confirms internet access. If both requests fail, step 4 reports the connectivity issue.
</details>

<details>
<summary><b>Does it work on Intel Macs?</b></summary>

No. The release is for Apple silicon only.
</details>

<details>
<summary><b>macOS said "Background Items Added". Is that normal?</b></summary>

Yes. The authorization and boot protection each add a background item. Please manage them with the app's buttons, not in System Settings.
</details>

## How to verify protection works

Don't test while something important is running. The steps below quit FlClashX on purpose, which locks the internet and cuts any session going through it.

First click **Turn on daily protection**, finish the four steps, and wait for the panel to show a green **On**. You can also click **Refresh status**. While protection is loaded, the command below should print `保护已装载，核心使用` ("Protection is loaded; the core uses") followed by a utun name. The command-line tool prints its messages in Chinese. Reading the kernel pf state needs administrator rights.

```
sudo "$HOME/Applications/FlClashX Egress Guard.app/Contents/Resources/egress-guard" status
```

If FlClashX and its TUN are still up, you can also run `preview` for a read-only check, without sudo. On success it tells you which utun the core holds. Once the internet is locked the core has exited, so this no longer applies; use `status` instead.

```
"$HOME/Applications/FlClashX Egress Guard.app/Contents/Resources/egress-guard" preview
```

Now quit FlClashX from its menu-bar icon. The shield or panel should switch to **Internet locked**. Run `status` again and it should print `公网出口已锁定；局域网和回环例外仍有效。` ("The internet is locked. LAN and loopback access remain available."). You can also list the active rules in the anchor. While locked you should see `fcg-deny`, or `fcg-boot-deny` for boot protection, and no longer `fcg-core` or `fcg-tun`.

```
sudo pfctl -a com.apple/000.flclash-egress-guard -sr
```

Next, run the same HTTPS probes the tool uses. The final rule is `block drop out`, so curl typically times out with exit code 28. A connection failure can return code 7. The Google request can also fail at DNS with exit code 6.

Test Cloudflare and Google once each:

```
curl -q --noproxy "*" --max-time 6 -o /dev/null -w "%{http_code}\n" https://1.1.1.1/cdn-cgi/trace
curl -q --noproxy "*" --max-time 6 -o /dev/null -w "%{http_code}\n" https://www.google.com/generate_204
```

The LAN and loopback should still work. For example, the command below should succeed, and your router or other LAN addresses should be reachable. If you curl a local port where nothing is listening, the connection fails right away instead of timing out.

```
ping -c 2 127.0.0.1
```

When you're done, click **Reconnect FlClashX** and follow the wizard. The panel should return to a green **On**, and `status` should again print `保护已装载，核心使用`. At least one of the curl commands should receive an HTTP status code. In the app you can also click **View log**, or open `~/Library/Logs/FlClashEgressGuard/保护日志.txt`, which records each check and whether it passed.

## Troubleshooting

The panel shows what went wrong. The most common messages:

| Message | What to do |
| --- | --- |
| Open FlClashX and make sure its core is running. | Open FlClashX, then click **Retry**. |
| FlClashX is running. Quit it manually before changing its launch identity. | Quit FlClashX from its menu-bar icon, then click **Continue**. |
| A single TUN belonging to the core could not be identified. / The core’s TUN is not enabled. | Turn on **虚拟网卡** (*TUN*) in FlClashX, wait a moment, then retry. |
| The core has an unexpected parent process or identity. | Make sure TUN works in FlClashX on its own, then retry. |
| …did not return an HTTPS response. Check the selected FlClashX node, then click Retry. | Both HTTPS probes failed. Check your FlClashX node, then retry. |
| Other active filter rules were found. Check their order; they have been left in place. / Other active address translation rules were found. Check the connection states they create. | Another VPN or firewall, or Internet Sharing, is active. Turn it off and retry. |
| Could not connect to the system helper. Click “Authorize once” to register it again. | Click **Authorize once** again (common after updating the app). |

**macOS won't open the app.** Follow [step 3](#step-3-open-it-the-first-time).

**macOS asks to install "command line developer tools".** Click **Install**, wait until it finishes, and open the app again.

**I need the internet back right now.** Click **Remove all protection…**. If the app won't open, use the Terminal commands under [Uninstall](#uninstall).

**Still stuck?** [Open an issue][issues] with your macOS version, the panel's message and the relevant log lines. Remove anything personal first: node addresses, subscription links, IP addresses, user names.

## Security and privacy

- Your password is only ever typed into macOS's own dialog; the app never sees it.
- The app never changes or removes other apps' firewall settings. If something is in the way, it stops and tells you.
- No telemetry. The app connects to Google and `1.1.1.1` for the connectivity checks.
- The log holds only times, check names and pass/fail. No addresses.
- It's a safety net, not antivirus: software that already has administrator rights could still change the firewall.

Found a security problem? Please report it privately; see [SECURITY.md](SECURITY.md).

## Roadmap

Ideas, not promises:

- Notarized releases, so the first launch needs no extra steps.
- Intel Mac support.
- Choosing your own test sites.
- FlClashX installed outside `/Applications`.

## Feedback

The source code is public in this repository. Feedback and pull requests are welcome: [report a bug or suggest a feature][issues] (see [CONTRIBUTING.md](CONTRIBUTING.md)). Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Acknowledgements

- [FlClashX](https://github.com/flclashx/FlClashX), the client this app works with.
- [mihomo](https://github.com/MetaCubeX/mihomo) (Clash.Meta), FlClashX's core.
- [Shields.io](https://shields.io) for the badges.

FlClashX Egress Guard is an independent project, not affiliated with or endorsed by FlClashX.

## License

[MIT](LICENSE) © 2026 madgiraffe1. FlClashX, mihomo and macOS are separate products covered by their own licenses.

## Friendly Links

- [LINUX DO](https://linux.do), a new ideal community.

[issues]: https://github.com/madgiraffe1/flclash-egress-guard/issues/new/choose
