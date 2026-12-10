<p align="center">
  <img src="docs/images/logo.svg" width="120" height="120" alt="FlClashX Egress Guard logo">
</p>

<h1 align="center">FlClashX Egress Guard</h1>

<p align="center">
  <b>macOS 菜单栏里的 <a href="https://github.com/flclashx/FlClashX">FlClashX</a> 断网保护。</b><br>
  FlClashX 或虚拟网卡掉线时，Mac 不会悄悄改成直连，而是锁住公网；局域网照常可用。
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-0E6F8F" alt="许可：MIT"></a>
  <a href="#系统要求"><img src="https://img.shields.io/badge/macOS-13%2B-0E6F8F?logo=apple&logoColor=white" alt="macOS 13 及以上"></a>
  <a href="#系统要求"><img src="https://img.shields.io/badge/Apple%20silicon-arm64-0E6F8F" alt="Apple 芯片"></a>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-1.2.0-0E6F8F" alt="版本 1.2.0"></a>
  <a href="https://github.com/flclashx/FlClashX"><img src="https://img.shields.io/badge/works%20with-FlClashX-0E6F8F" alt="配合 FlClashX 使用"></a>
</p>

<p align="center"><a href="README.md">English</a> · <b>简体中文</b></p>

<p align="center">
  <img src="docs/images/banner.zh-CN.svg" width="100%" alt="FlClashX Egress Guard：FlClashX 掉线时锁住公网，局域网照常可用">
</p>

<p align="center"><img src="docs/images/ui-demo.en.gif" width="600" alt="英文界面演示：首次打开、等待操作、保护开启、公网锁定、重新接通"></p>

Guard 界面为英文。文中的中文按钮名称是对应的操作说明。

## 目录

- [它能做什么](#它能做什么)
- [快速上手](#快速上手)：构建、安装、按向导开启
- [日常使用](#日常使用)
- [典型场景](#典型场景)
- [系统要求](#系统要求) · [设置说明](#设置说明) · [卸载](#卸载)
- [常见问题](#常见问题) · [怎么验证保护生效](#怎么验证保护生效) · [故障排查](#故障排查) · [安全与隐私](#安全与隐私)
- [路线图](#路线图) · [反馈](#反馈) · [致谢](#致谢) · [许可](#许可)

## 它能做什么

FlClashX 开启虚拟网卡（TUN）后，Mac 的流量都经过 FlClashX。可一旦 FlClashX 退出、崩溃、更新重启，或者虚拟网卡掉了，macOS 会悄悄改回直连：应用照常能上网，只是不再经过 FlClashX，而且没有任何提示。

FlClashX Egress Guard就是为了防止这种情况：

- **FlClashX 停止时锁住公网。** FlClashX 核心退出时，系统通知会触发锁定，通常几乎立即生效；虚拟网卡和路由变化约每秒核对一次。
- **谁也绕不开 FlClashX。** 联网时，应用只能经 FlClashX 上网，不理会代理设置的后台服务和命令行工具也一样。
- **局域网照常可用。** 公网锁住时，打印机、NAS、AirPlay、路由器和 `localhost` 都不受影响。
- **按向导重新接通。** 点 **重新接通 FlClashX**，再按向导提示完成保护核对和联网检查。
- **自动重连。** 开启后，Guard 会在登录时启动，并在手动或由系统打开 FlClashX 时自动接通保护。
- **可选的开机保护。** 每次开机都先锁住，直到你接通 FlClashX。
- **简单、不碰隐私。** 只需输入一次密码；不改 FlClashX 的订阅、规则和 DNS；没有遥测；一个按钮就能全部撤销。

它使用 macOS 自带的防火墙，不需要额外安装任何东西。

<p align="center">
  <img src="docs/images/overview.zh-CN.svg" width="100%" alt="左：FlClashX 正常连接时，应用只能经 FlClashX 上公网，局域网可用。右：FlClashX 退出或虚拟网卡掉线时，公网锁住，局域网仍可用。">
</p>

*截图和动图由 App 的真实界面视图配合示例状态渲染，不代表执行了真实网络切换。*

## 快速上手

大约五分钟。按 App 的向导完成授权、接通 FlClashX 和保护检查。

### 开始前请确认

- [ ] **Apple 芯片的 Mac**（M1 及更新），**macOS 13 Ventura 或更新**。可在苹果菜单 ›「关于本机」查看。
- [ ] **FlClashX 0.5 装在系统的「应用程序」文件夹**（`/Applications/FlClashX.app`），并且 **虚拟网卡** 已开启、能正常使用。请使用 macOS 管理员账户给虚拟网卡授权。
- [ ] **知道这台 Mac 的管理员密码。**
- [ ] **Xcode 命令行工具。** 如果没装，App 第一次用到时 macOS 会提示安装，点「安装」即可。
- [ ] **没有运行其他 VPN 或防火墙软件**，并且 **「互联网共享」已关闭**。

### 第 1 步：从源码构建

在当前源码目录运行：

```sh
mkdir -p build
sh app/build.sh "build/FlClashX Egress Guard.app"
```

在访达中打开 `build` 文件夹，找到 **FlClashX Egress Guard**。请保留 `FlClashX Egress Guard.app` 这个文件名以使用开机保护。

### 第 2 步：放进个人的「应用程序」文件夹

把 App 放进**个人文件夹里的「应用程序」**（`~/Applications`），不是系统的那个，并且**不要改名**。开机保护会到这里找它。

1. 在访达里选「前往 › 个人」（⇧⌘H）。
2. 打开里面的「应用程序」文件夹。如果没有，就新建一个文件夹，名字写 `Applications`。
3. 把 **FlClashX Egress Guard** 拖进去。

<p align="center"><img src="docs/images/install-move.zh-CN.svg" width="100%" alt="个人文件夹 › 应用程序 › FlClashX Egress Guard.app"></p>

### 第 3 步：第一次打开

App 采用本机签名，**没有经过 Apple 公证**，所以第一次打开时 macOS 要你确认：

1. 双击 App，系统提示无法验证，先点「完成」。
2. 打开「系统设置 › 隐私与安全性」，滚动到「安全性」，在 *FlClashX Egress Guard* 旁边点「仍要打开」。
3. 输入 Mac 登录密码，再点「打开」。

macOS 13 或 14 也可以：按住 Control 点按 App，选「打开」，再点「打开」。这一步只需做一次。

<p align="center"><img src="docs/images/install-open.zh-CN.svg" width="100%" alt="示意图：双击，点「完成」，再到 系统设置 › 隐私与安全性 › 仍要打开，输入密码后点「打开」"></p>

### 第 4 步：一次授权（①）

先点菜单栏盾牌，再点 **打开面板**。在「出网保护」窗口右下角点 **一次授权**，在 macOS 弹出的窗口里输入 Mac 密码，底部会变成 **系统助手已授权**。以后开关保护都不用再输密码。

<p align="center"><img src="docs/images/ui-first-run.en.png" width="600" alt="首次打开的面板：① 右下角的「一次授权」，② 「开启日常保护」"></p>

### 第 5 步：开启日常保护（②）

点 **开启日常保护**。如果跳过了第 4 步，App 会先请你授权，再继续。

面板会按四步逐项检查。出现 **需要你操作** 时，照提示做完再点 **继续**：

| 面板提示 | 怎么做 |
| --- | --- |
| 请点菜单栏的 FlClashX 图标，选「退出」… | 点菜单栏的 FlClashX 图标选「退出」，等图标消失后点 **继续**。App 会以受保护的方式重新打开 FlClashX。 |
| 请打开 FlClashX，确认「虚拟网卡（TUN）」开关已开启… | 打开 FlClashX，打开 **虚拟网卡** 开关，再点 **继续**。 |

<p align="center"><img src="docs/images/ui-step-waiting.en.png" width="600" alt="第 2 / 4 步 · 需要你操作：先从菜单栏退出 FlClashX，再点「继续」"></p>

### 第 6 步：完成

面板显示绿色的 **已开启** 时，App 已核对防火墙，并经 FlClashX 收到公网 HTTPS 响应。窗口随时可以关掉，保护继续运行，盾牌留在菜单栏。

<p align="center"><img src="docs/images/ui-connected.en.png" width="600" alt="日常保护「已开启」"></p>

> [!TIP]
> 想让 Mac 一开机就锁住？再点一下，打开[开机保护](#开机保护可选)。

## 日常使用

### 菜单栏盾牌

Guard 启动后在菜单栏显示盾牌。点盾牌可以快速查看状态，再点 **打开面板** 可以打开设置窗口。电源按钮退出菜单栏 App。**退出 App 不会关闭保护。**

底部的 **GitHub 仓库** 链接会用默认浏览器打开源码。**关于** 显示 App 名、版本号、MIT 许可、仓库和作者主页。

<p align="center"><img src="docs/images/ui-menubar.en.png" width="348" alt="菜单栏弹窗：日常保护 已开启，开机保护 已开启，按钮「刷新状态」和「打开面板」"></p>

| 图标 | 面板显示 | 含义 |
| :---: | --- | --- |
| <img src="docs/images/menubar-connected.en.png" height="30" alt="对勾盾牌"> | **已开启** | 受保护中，应用只能经 FlClashX 上网。 |
| <img src="docs/images/menubar-locked.en.png" height="30" alt="锁形盾牌"> | **公网已锁住** | FlClashX 退出了或虚拟网卡掉了，局域网仍可用。点 **重新接通 FlClashX** 进入向导。 |
| <img src="docs/images/menubar-off.en.png" height="30" alt="叉号盾牌"> | **未开启** | 保护未开启，应用按原来的方式上网。 |
| <img src="docs/images/menubar-unknown.en.png" height="30" alt="感叹号盾牌"> | **尚未核对** / **需要复核** | 情况有变化（比如 FlClashX 刚打开或刚退出），点盾牌重新核对。 |

### 提示「公网已锁住」时

这说明断网保护正在起作用。点盾牌 › **打开面板** › **重新接通 FlClashX**，进入四步向导：

1. **核对状态：** App 读取当前保护规则。
2. **接通 FlClashX：** 需要时，App 会以专用身份打开 FlClashX。如果提示先退出 FlClashX，就从它的菜单栏图标退出，再点 **继续**；如果提示确认虚拟网卡，就在 FlClashX 里打开 **虚拟网卡（TUN）**，再点 **继续**。
3. **启用规则：** App 加载保护规则，并从系统读回核对。
4. **验证联网：** App 向 Cloudflare 和 Google 发送 HTTPS 请求。任一目标响应且防火墙核对通过后，面板显示绿色的 **已开启**。

<p align="center"><img src="docs/images/ui-locked.en.png" width="600" alt="公网已锁住：点「重新接通 FlClashX」"></p>

### 开机保护（可选）

不开时，保护只到重启为止。开启后，Mac 开机就锁住公网，登录后菜单栏自动出现盾牌，打开它点 **重新接通 FlClashX**，再按向导继续。

点 **开启开机保护** 开启。以后要取消，点 **取消开机保护…**，只影响以后的开机。如果显示 **登录启动待补全**，点 **补全登录启动**。

<p align="center"><img src="docs/images/ui-boot.en.png" width="600" alt="开机保护卡片，已标出「开启开机保护」"></p>

> [!TIP]
### 自动重连

如果你从访达打开 FlClashX，或设置了 FlClashX 登录自启动，可在 Guard 中开启 **自动重连**。Guard 会在登录后从菜单栏监视 FlClashX。发现它以普通身份启动后，Guard 会先锁住公网，请 macOS 退出该实例，再以专用身份启动，并核对 TUN 后恢复联网。

FlClashX 退出或崩溃后，公网会保持锁定，直到再次打开 FlClashX。登录前的锁定由 **开机保护** 提供。**解除全部保护** 也会关闭自动重连。

### 重启之后

- **开了开机保护：** 点盾牌 › **打开面板** › **重新接通 FlClashX**，按向导继续。
- **没开开机保护：** 从 `~/Applications` 打开 **FlClashX Egress Guard**，再点一次 **开启日常保护**，按向导继续。

### 恢复原来的上网方式

**解除全部保护…** 会关闭保护，让网络回到原来的样子。如果 FlClashX 还开着，退出它之后再点一次这个按钮，完成清理。

<p align="center"><img src="docs/images/ui-restore.en.png" width="600" alt="已标出「解除全部保护…」"></p>

### 更新 App

退出菜单栏 App（保护会继续运行），用新版替换 `~/Applications/FlClashX Egress Guard.app` 后打开。提示授权时再点一次 **一次授权**，每个版本都需要单独授权。

如果旧版使用了不同的文件名，请将新版安装为 `FlClashX Egress Guard.app`。如果面板显示 **Complete login launch**，请点它以更新登录项路径。

如果旧版保护的是原版 FlClash，请先在旧版中点 **解除全部保护**，再切换到 FlClashX。

**查看日志** 可以看到简单的检查记录：时间、检查项、通过或不通过。

## 典型场景

- **日常用代理，不怕悄悄泄漏。** FlClashX 崩溃、更新重启或被误关时，Mac 会断开公网，而不是改成直连。
- **每次开机都先锁住。** 开了开机保护，登录时自动启动的应用（网盘同步、聊天软件、恢复标签页的浏览器）在 FlClashX 接通前都上不了网。
- **让命令行工具和后台服务也走代理。** 脚本、包管理器、AI 编程助手和系统服务都只能经 FlClashX 出网。
- **锁定时照常用局域网。** 打印、NAS、AirPlay、SSH 到树莓派、本地开发服务都不受影响。
- **需要网页登录的 Wi-Fi**（酒店、机场）。公网锁住时登录页打不开。先点 **解除全部保护…**，登录后再重新开启保护。

## 系统要求

| | |
| --- | --- |
| Mac | Apple 芯片（M1 及更新）。 |
| macOS | 13 Ventura 或更新。 |
| FlClashX | 0.5 版装在 `/Applications/FlClashX.app`，虚拟网卡已授权且能正常使用。 |
| 其他 | 管理员账户；Xcode 命令行工具；没有运行其他 VPN 或防火墙软件；「互联网共享」已关闭。 |

## 设置说明

| 按钮 | 作用 |
| --- | --- |
| **一次授权** / **撤销授权…** | 让 App 管理保护时不再要密码，或收回这项授权。不影响保护本身。 |
| **开启日常保护** / **重新接通 FlClashX** | 进入向导，接通 FlClashX、核对保护规则并验证联网。保护持续到重启或解除为止。 |
| **开启自动重连** | 登录后启动 Guard，检测到普通方式打开 FlClashX 时自动接通保护。 |
| **开启开机保护** / **取消开机保护…** | 每次开机都先锁住公网。 |
| **解除全部保护…** | 恢复原来的上网方式。 |
| **刷新状态** · **查看日志** | 重新核对状态 · 打开日志。 |

FlClashX 这边只要保持 **虚拟网卡** 开启即可；分流规则、订阅、代理组和 DNS 照常由你自己设置。

## 卸载

1. 在 App 里点 **解除全部保护…** 并确认。如果 FlClashX 还开着，退出它后再点一次。
2. 点 **撤销授权…**。
3. 退出菜单栏 App（盾牌 › 电源按钮），把 **FlClashX Egress Guard** 移到废纸篓。
4. 可选：删除 `~/Library/Logs/FlClashEgressGuard` 和 `~/Library/Preferences/local.flclash.egressguard.control.plist`。

之后照常打开 FlClashX 即可。

<details>
<summary><b>App 打不开时</b>，用终端卸载</summary>

```sh
sudo "$HOME/Applications/FlClashX Egress Guard.app/Contents/Resources/egress-guard" rollback
sudo "$HOME/Applications/FlClashX Egress Guard.app/Contents/Resources/guard-authorize" remove "$(id -u)"
```

第一条解除保护，第二条撤销授权。如果第一条提示 FlClashX 仍在使用，退出 FlClashX 后再运行一次。

</details>

## 常见问题

<details>
<summary><b>会改动我的 FlClashX 设置吗？</b></summary>

不会。订阅、分流规则、覆写、代理组和 DNS 原封不动。
</details>

<details>
<summary><b>能配合其他客户端或 VPN 使用吗（Clash Verge、ClashX、Surge…）？</b></summary>

不能。它专为 FlClashX 设计；保护开启时，其他 VPN 一般也无法工作。
</details>

<details>
<summary><b>App 需要一直开着吗？</b></summary>

不需要。关掉窗口或退出 App 后，保护照样运行。
</details>

<details>
<summary><b>我是故意退出 FlClashX 的，怎么上不了网了？</b></summary>

这正是断网保护在起作用。点 **重新接通 FlClashX**，再[按向导重新接通](#提示公网已锁住时)；如果想不用 FlClashX 上网，点 **解除全部保护…**。
</details>

<details>
<summary><b>打印机、NAS、AirPlay、本地服务还能用吗？</b></summary>

能，只要它们在你的局域网里。`100.64.0.0/10` 网段的地址（例如 Tailscale 使用的）不算局域网。
</details>

<details>
<summary><b>重启后保护还在吗？</b></summary>

日常保护不会保留，重启后再点一次 **开启日常保护**，按向导继续。想让每次开机都先锁住，就打开开机保护。
</details>

<details>
<summary><b>为什么检查 Cloudflare 和 Google？</b></summary>

Cloudflare 的 `1.1.1.1` 用于验证无需 DNS 的 HTTPS 连接，Google 用于验证按域名访问。收到任一响应即可确认公网可用。两项都失败时，第 4 步会提示联网问题。
</details>

<details>
<summary><b>支持 Intel Mac 吗？</b></summary>

不支持，发布包只适用于 Apple 芯片。
</details>

<details>
<summary><b>macOS 提示「已添加后台项目」，正常吗？</b></summary>

正常。授权和开机保护各会添加一个后台项目。请用 App 里的按钮来开关，不要在系统设置里关掉它们。
</details>

## 怎么验证保护生效

不要在正在跑重要任务的时候测。下面会主动退出 FlClashX，公网会被锁住，当前走它的会话也会中断。

先点「开启日常保护」，走完四步，面板显示绿色的「已开启」。也可以点「刷新状态」。保护已装载时，用下面这条命令应能看到「保护已装载，核心使用」，后面是 utun 名称。读内核 pf 状态需要管理员权限。

```
sudo "$HOME/Applications/FlClashX Egress Guard.app/Contents/Resources/egress-guard" status
```

若 FlClashX 和虚拟网卡都还在，也可以用 `preview` 做只读核对，这一步不需要 sudo。成功时会提示当前核心持有哪一张 utun。锁定之后核心已经退出，这条就不再适用，仍以 `status` 为准。

```
"$HOME/Applications/FlClashX Egress Guard.app/Contents/Resources/egress-guard" preview
```

然后从菜单栏退出 FlClashX。盾牌或面板应变为「公网已锁住」。再跑一次 `status`，应出现「公网出口已锁定；局域网和回环例外仍有效。」也可以查看这条 anchor 里的活动规则。锁定时应能看到 `fcg-deny` 或开机锁定用的 `fcg-boot-deny`，不应再有 `fcg-core` 和 `fcg-tun`。

```
sudo pfctl -a com.apple/000.flclash-egress-guard -sr
```

接下来运行工具使用的两条 HTTPS 检查。最终规则是 `block drop out`，curl 通常会超时并返回退出码 28。连接失败也可能返回 7。Google 的请求还可能因 DNS 解析失败而返回 6。

Cloudflare 和 Google 可以各测一次：

```
curl -q --noproxy "*" --max-time 6 -o /dev/null -w "%{http_code}\n" https://1.1.1.1/cdn-cgi/trace
curl -q --noproxy "*" --max-time 6 -o /dev/null -w "%{http_code}\n" https://www.google.com/generate_204
```

局域网和回环应仍可用。例如下面这条应能通。访问局域网网关或其他局域网地址也应可达。若改用 curl 访问本机某个端口，而那里没有服务在听，连接会马上失败，一般等不到超时。

```
ping -c 2 127.0.0.1
```

测完后，点「重新接通 FlClashX」，按向导走完。面板应回到绿色的「已开启」。再跑 `status`，应再次出现「保护已装载，核心使用」。至少一条 curl 命令应收到 HTTP 状态码。App 里也可以点「查看日志」，或打开 `~/Library/Logs/FlClashEgressGuard/保护日志.txt`，里面会记下检查项和通过或不通过。

## 故障排查

面板会显示出了什么问题。最常见的提示：

| 提示 | 怎么办 |
| --- | --- |
| 需要一个正在运行的 FlClashX 及其核心。 | 打开 FlClashX，再点 **重试**。 |
| FlClashX 正在运行。切换启动身份需要你先手动退出。 | 从菜单栏图标退出 FlClashX，再点 **继续**。 |
| 核心没有可确认归属的唯一 TUN。 / 核心的 TUN 未启用。 | 在 FlClashX 里打开 **虚拟网卡**，稍等片刻再重试。 |
| 当前核心的父进程或身份不符合预期。 | 先确认 FlClashX 自己的虚拟网卡能正常使用，再重试。 |
| …没有返回 HTTPS 响应。请检查 FlClashX 里选用的节点，再点「重试」。 | 两项 HTTPS 检查均失败。检查 FlClashX 节点后重试。 |
| 发现其他活动过滤规则… / 发现其他活动的地址转换… | 有其他 VPN、防火墙或「互联网共享」在运行，关掉后重试。 |
| 未能连接系统助手。请点「一次授权」重新登记。 | 再点一次 **一次授权**（更新 App 后常见）。 |

**macOS 不让打开 App。** 按[第 3 步](#第-3-步第一次打开)操作。

**提示要安装「命令行开发者工具」。** 点「安装」，装完后重新打开 App。

**急需恢复上网。** 点 **解除全部保护…**；App 打不开时，用[卸载](#卸载)里的终端命令。

**还是解决不了？** 请[提交 issue][issues]，写明 macOS 版本、面板上的提示和相关日志。提交前请删掉个人信息：节点地址、订阅链接、IP 地址、用户名。

## 安全与隐私

- 密码只会输入到 macOS 自己的窗口里，App 看不到。
- 不会修改或清除其他软件的防火墙设置；遇到冲突就停下来告诉你。
- 没有遥测。App 连接 Google 和 `1.1.1.1` 来检查网络。
- 日志只记时间、检查项和通过/不通过，不含任何地址。
- 它是安全网，不是杀毒软件：已经拿到管理员权限的软件仍可以改动防火墙。

发现安全问题？请私下报告，见 [SECURITY.md](SECURITY.md)。

## 路线图

以下是设想，不是承诺：

- 经 Apple 公证的发布包，第一次打开不再需要额外步骤。
- 支持 Intel Mac。
- 自定义检查网站。
- 支持装在 `/Applications` 以外的 FlClashX。

## 反馈

源码已在本仓库公开，欢迎反馈和提交 PR：[报告问题或提出建议][issues]（见 [CONTRIBUTING.md](CONTRIBUTING.md)）。请遵守[行为准则](CODE_OF_CONDUCT.md)。

## 致谢

- [FlClashX](https://github.com/flclashx/FlClashX)：本 App 配合使用的客户端。
- [mihomo](https://github.com/MetaCubeX/mihomo)（Clash.Meta）：FlClashX 的核心。
- [Shields.io](https://shields.io)：徽章服务。

FlClashX Egress Guard是独立项目，与 FlClashX 项目没有隶属关系，也未获其背书。

## 许可

[MIT 许可证](LICENSE) © 2026 madgiraffe1。FlClashX、mihomo 和 macOS 是各自独立的产品，适用各自的许可证。

## 友情链接

- [LINUX DO](https://linux.do)，新的理想型社区

[issues]: https://github.com/madgiraffe1/flclash-egress-guard/issues/new/choose
