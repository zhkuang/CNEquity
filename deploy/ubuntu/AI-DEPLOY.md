# 交给服务器 AI 的 CNEquity 部署与使用说明

> 请在这台 Ubuntu 服务器上实际部署并验收 CNEquity。使用下方指定的 Fork、版本和原生控制台。先检查已有服务、数据盘和权限，再执行适用的步骤。不要把部署计划当成部署结果。结束时按文末格式报告，明确区分已验证、未验证和失败项。

## 交付目标

- **基础服务**：单容器运行，开机后可恢复，完整控制台只监听本机回环地址，配置和数据在仓库外持久保存。
- **数据源**：先用原生网页保存并校验用户的 Tushare 网关密钥。有密钥时完成一天交易日历的小样本验收，确认读回结果，再切换到 192 表配置并预览任务。
- **用量边界**：本次只做部署、计划预览和上述小样本。历史批量下载与开启持续调度是独立操作，只有用户明确要求时才执行第 7 节。不要执行裸 `cne init`、裸 `cne sync` 或默认全市场初始化。
- **保留现状**：不要修改应用源码、向 GitHub 推送、替换现有服务、重装已有 Docker、清空数据、打开公网端口或调整防火墙。已有安装按第 8 节处理。不要为本项目额外安装 npm、数据库服务器或宿主机定时任务。

| 项目 | 要使用的值 |
|---|---|
| Git 仓库 | https://github.com/zhkuang/CNEquity.git |
| 分支 | `feat/tushare-etf` |
| 已验证的应用与配置基线 | `d75bc36286f5125294a6b508859d4584e492761e` |
| 部署目录 | `~/apps/CNEquity/deploy/ubuntu` |
| 服务 | Compose 项目 `cnequity-home`，服务 `console` |
| 网关 | `https://tl.kaixin8.top/tushare/sdk`，使用用户指定的第三方服务 |
| 服务器端口 | `127.0.0.1:8787`，可同时监听 `[::1]:8787` |
| 本地浏览器地址 | 建立 SSH 隧道后访问 http://127.0.0.1:18787 |

**核对源码**：[部署配置](https://github.com/zhkuang/CNEquity/tree/d75bc36286f5125294a6b508859d4584e492761e/deploy/ubuntu) · [192 表操作手册](https://github.com/zhkuang/CNEquity/blob/d75bc36286f5125294a6b508859d4584e492761e/deploy/ubuntu/ts192/README.md) · [逐表清单](https://github.com/zhkuang/CNEquity/blob/d75bc36286f5125294a6b508859d4584e492761e/deploy/ubuntu/ts192/inventory.csv)。根目录的 Dockerfile 面向 MCP 示例，不能用于这次部署。

## 1. 先检查服务器

使用有 sudo 权限的普通用户和 Bash。若当前是 root，请改用部署账号，避免镜像构建时与 UID/GID 0 冲突。下文默认系统级 Docker Engine。若已有 rootless Docker，请沿用现有上下文，先确认用户映射、挂载和回环网络，不要混用两套守护进程。

```bash
id
cat /etc/os-release
uname -m
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
df -hT
ss -ltn 'sport = :8787'
command -v git curl python3 docker || true
if command -v docker >/dev/null; then
  sudo docker info --format '{{.ServerVersion}}'
  sudo docker compose version
  sudo docker compose ls -a
  sudo docker ps -a --filter label=com.docker.compose.project=cnequity-home
  sudo docker volume ls --filter label=com.docker.compose.project=cnequity-home
fi
if [ -d "$HOME/apps/CNEquity/.git" ]; then
  git -C "$HOME/apps/CNEquity" status --short --branch
  git -C "$HOME/apps/CNEquity" rev-parse HEAD
fi
```

- 已有同名项目、卷、仓库、旧数据或配置时，先查明归属。原有 crontab 可能在启动时立即触发采集。不要在另一目录并行启动同一项目。端口被其他程序占用时不要杀进程。
- 数据盘优先采用用户指定的本机持久磁盘。以下假设 `/data` 是已经挂载的数据盘。若实际为 `/mnt/storage` 等，替换第 3 节的 `DISK`。**不要在未挂载时创建同名目录冒充数据盘**。没有明确数据盘时，先报告候选挂载点和剩余容量，向用户确认存储位置。不要分区或格式化。
- 先检查 GitHub、Docker Hub、GHCR、Debian 和 PyPI 的网络可用性。首次读库还可能需要下载 DuckDB 扩展。网络失败时报告失败站点和阶段，不要关闭 TLS 验证，不要切换到未知镜像或网关。

## 2. 准备 Docker

已有可用的 Docker Engine、Compose 插件和 Buildx 时跳过安装。缺少 Git、curl、Python 3 等基础工具时只补缺失项。以下安装段适用于全新、受支持且无冲突软件包的 Ubuntu。依据 [Docker 官方 Ubuntu 安装说明](https://docs.docker.com/engine/install/ubuntu/)。

若已有 docker.io、Podman、containerd、runc、Kubernetes 或 Docker 软件源，先核实当前环境，避免替换其他业务依赖。不要在这类服务器上直接执行下面的全新安装段。

```bash
(
set -eu
sudo apt-get update
sudo apt-get install -y ca-certificates curl git python3
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
. /etc/os-release
sudo tee /etc/apt/sources.list.d/docker.sources >/dev/null <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: ${UBUNTU_CODENAME:-$VERSION_CODENAME}
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
sudo docker version
sudo docker compose version
sudo docker buildx version
)
```

## 3. 全新安装

确认没有重名项目、遗留卷或旧数据后执行。先把 `DISK` 改成第 1 节确认的挂载点。按普通用户的 UID/GID 构建。路径使用无空格的绝对路径，配置、密钥和数据都不进入 Git。

```bash
(
set -euo pipefail
umask 077
APP="$HOME/apps/CNEquity"
DISK=/data
STORE="$DISK/cnequity"
REV=d75bc36286f5125294a6b508859d4584e492761e
test "$(id -u)" -ne 0
test "$(id -g)" -ne 0
mountpoint -q "$DISK" || { echo "未找到指定挂载点 $DISK"; exit 1; }
findmnt -T "$DISK"
df -hT "$DISK"
test ! -e "$APP" || { echo "已有源码目录，先检查现状"; exit 1; }
test ! -e "$STORE" || { echo "已有数据目录，先检查现状"; exit 1; }
mkdir -p "$HOME/apps"
git clone --single-branch --branch feat/tushare-etf https://github.com/zhkuang/CNEquity.git "$APP"
cd "$APP"
# 仅更新这两份说明时保留分支，方便后续快进升级。
git cat-file -e "$REV^{commit}"
if ! git diff --quiet "$REV" HEAD -- . ':!deploy/ubuntu/README.md' ':!deploy/ubuntu/AI-DEPLOY.md'; then
  git switch --detach "$REV"
  test "$(git rev-parse HEAD)" = "$REV"
fi
git log -1 --oneline
cd deploy/ubuntu
test -f ts192/cne-192.toml
test -f ts192/lists/history-unscoped.txt
sudo install -d -m 700 -o "$(id -u)" -g "$(id -g)" "$STORE" "$STORE/home" "$STORE/lake"
install -m 600 starter.toml "$STORE/home/cne.toml"
printf 'CNE_HOME=%s\nCNE_UID=%s\nCNE_GID=%s\n' "$STORE" "$(id -u)" "$(id -g)" > .env
sudo docker compose config --quiet
sudo docker compose up -d --build --wait --wait-timeout 180
sudo docker compose ps
)
```

如果构建中途失败，保留本次生成的目录。解决原因后，从 `deploy/ubuntu` 重新执行配置校验和构建命令，避免反复克隆或覆盖配置。若分支与基线仅有这两份部署说明的差异，命令会保留当前分支。若另有改动，命令会切换到已验证的基线，此时仓库内可能没有本手册，请继续使用收到的手册链接。交付时说明实际提交和分支状态。

## 4. 服务验收和用户访问

每次重开终端，先进入部署目录并重新定义下方 `cne` 函数。容器内的手工采集必须使用 `-u cne`，防止写出 root 拥有的数据文件。

```bash
cd ~/apps/CNEquity/deploy/ubuntu
cne() { sudo docker compose exec -T -u cne console cne "$@"; }
cne config validate
sudo docker compose ps
sudo docker compose exec -T -u cne console id
sudo docker inspect "$(sudo docker compose ps -q console)" \
  --format '{{range .Mounts}}{{println .Source "->" .Destination}}{{end}}'
ss -ltn 'sport = :8787'
curl --noproxy '*' -fsS http://127.0.0.1:8787/ >/dev/null
python3 - <<'PY'
import json, urllib.request
client = urllib.request.build_opener(urllib.request.ProxyHandler({}))
with client.open("http://127.0.0.1:8787/api/ops/status", timeout=20) as r:
    m = json.load(r)["mode"]
print({k: m.get(k) for k in ("ops_enabled", "read_only", "data_root", "config_path")})
assert m["ops_enabled"] and not m["read_only"] and not m["setup"]
assert m["data_root"] == "/lake" and m["config_path"] == "/home/cne/cne.toml"
PY
```

预期容器 healthy，端口仅回环可见。核对 `/home/cne`、`/lake` 指向预期数据盘，`/var/spool/cron/crontabs` 挂载命名卷。健康检查只验证系统 cron 和端口，仍需独立验收数据与调度。

发给用户一条可在个人电脑执行的命令，替换真实 SSH 账号及地址。用户已有 SSH 别名、跳板或非标准端口时沿用其连接方式。

```powershell
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:18787:127.0.0.1:8787 用户名@服务器地址
```

保持此连接，浏览器打开 [本地控制台](http://127.0.0.1:18787)。不要开放 8787 到局域网或公网。回环控制台适用于可信的单用户主机。

## 5. 密钥与真实小样本

1. 先核对当前服务商和网关。密钥保存时，原生控制台会立即向配置的网关发送验证请求。禁止把第三方网关密钥试发到其他地址。
2. 让用户在网页「设置」中保存并验证 Tushare 密钥，启用 Tushare 数据源，暂不开日更。密钥必须通过安全输入途径提供，禁止写入聊天、命令历史、代码、镜像、.env、日志或验收报告。只检查文件是否存在和权限，不读取或输出密钥。若尚未提供密钥，先交付第 4 节的服务结果和访问方式，标明后续待验。
3. 以下请求仅覆盖 2024-07-25 的沪深交易日历。若用户只要求部署、禁止联网取数，停在 `--plan`。正式请求失败时保留错误分类，不绕过校验，不替换网关。

```bash
sudo docker compose exec -T -u cne console sh -ec '
  test -s /home/cne/.config/cnequity/keys/tushare
  stat -c "%a %U" /home/cne/.config/cnequity/keys/tushare
'
cne sync --datasets ts_trade_cal --start 2024-07-25 --end 2024-07-25 --plan
```

密钥文件应由 cne 持有，权限为 600。网页验证通过后执行一次实际采集。

```bash
cne sync --datasets ts_trade_cal --start 2024-07-25 --end 2024-07-25
python3 - <<'PY'
import json, urllib.request
client = urllib.request.build_opener(urllib.request.ProxyHandler({}))
url = "http://127.0.0.1:8787/api/datasets/ts_trade_cal/rows?period=2024-07-25&limit=10"
with client.open(url, timeout=30) as r:
    page = json.load(r)
rows = [dict(zip(page["columns"], row)) for row in page["rows"]]
assert page["total"] == len(rows) == 2, "请核对实际日期与覆盖"
assert {r["exchange"] for r in rows} == {"SSE", "SZSE"}
assert all(str(r["cal_date"])[:10] == "2024-07-25" and r["source"] == "tushare" for r in rows)
print("沪深交易日历读回通过，2 行")
PY
```

同时核对控制台任务结果。如果该日之前已有数据，读回只能证明历史数据可用，不能作为本次真实请求成功的证据。记录本次任务状态、实际写入行数和是否跳过。

## 6. 切换到 192 张表配置

**只在本次新建的初始配置上执行。** 先确认没有采集任务运行，定时任务未启用。已有自定义配置时不要整份覆盖，保留原网关、密钥路径、代码范围、备份和调度参数，按差异合并。下方命令使用第 3 节生成的未加引号的 `.env`。如果目录来自另一套部署，先用第 4 节的挂载信息核对。

```bash
(
set -euo pipefail
cd ~/apps/CNEquity/deploy/ubuntu
STORE="$(sed -n 's/^CNE_HOME=//p' .env)"
test -n "$STORE"
test -s "$STORE/home/cne.toml"
test -s "$STORE/home/.config/cnequity/keys/tushare"
mounted="$(sudo docker inspect "$(sudo docker compose ps -q console)" --format '{{range .Mounts}}{{if eq .Destination "/home/cne"}}{{.Source}}{{end}}{{end}}')"
test "$(realpath "$STORE/home")" = "$(realpath "$mounted")"
candidate="$STORE/home/cne-192.candidate.toml"
test ! -e "$candidate" || { echo "已有候选配置，请先检查"; exit 1; }
install -m 600 ts192/cne-192.toml "$candidate"
sudo docker compose exec -T -u cne console cne config validate --config /home/cne/cne-192.candidate.toml
sudo docker compose exec -T -u cne console cne sync --config /home/cne/cne-192.candidate.toml --plan
backup="$STORE/home/cne.toml.before-192-$(date +%Y%m%d-%H%M%S)"
test ! -e "$backup"
cp -p "$STORE/home/cne.toml" "$backup"
echo "记录此备份路径 $backup"
sudo docker compose stop console
mv "$candidate" "$STORE/home/cne.toml"
sudo docker compose up -d --no-build --wait --wait-timeout 180
sudo docker compose exec -T -u cne console cne config validate
)
```

重新执行第 4 节以及第 5 节的 Python 读回检查，无需重复提交真实下载。确认数据、密钥文件和网页状态仍在。用下方只读命令核实模板和进程实际加载的配置。

```bash
sudo docker compose exec -T -u cne console python - <<'PY'
import os
from cnequity.config import load_config
from cnequity.ops.catalog import backfill_datasets
cfg = load_config(os.environ["CNE_CONFIG"])
names = {n for n in backfill_datasets(cfg) if n.startswith("ts_")}
daily = set(cfg.schedule_groups["tushare"].steps) - {"compact"}
events = set(cfg.events_groups["ts_calendar"].steps) - {"compact"}
print("候选表、日更、自然日、需另配代码", len(names),len(daily),len(events),len(names-daily-events))
assert (len(names),len(daily),len(events),len(names-daily-events)) == (192,102,40,50)
assert not daily & events and daily | events <= names
PY
sudo docker compose exec -T -u cne console cne schedule status
```

| 分类 | 数量 | 执行含义 |
|---|---:|---|
| 无需证券代码，可请求历史 | 124 | 66 张交易日、40 张自然日、18 张按报告期 |
| 需要证券代码，可请求历史 | 40 | 按代码和有效期分批，含 1 张待复验 |
| 无需证券代码的快照 | 18 | 只能从采集日积累 |
| 需要证券代码的快照 | 10 | 含实时数据，其中 2 张待复验 |

192 张是配置识别数。164 张提供历史请求路径，28 张仅支持快照。默认日更组 102 张，另有 40 张自然日组。需代码的 50 张暂不进自动组，包括初始模板中的沪深 300 日线。默认新闻为 cls 和财联社，分钟频率 5min。查看 `ts192/inventory.csv` 和 `ts192/scopes.md` 决定扩展范围。不能使用当前上市名单替代完整历史股票池。`ts_rt_min`、`ts_rt_min_daily`、`ts_stk_auction_o` 曾因过期或数据冲突被拦截，单独复验前保留隔离。

**默认部署到此结束。** 输出第 9 节报告。未进入第 7 节时，明确写明未启动大规模下载和自动更新。

## 7. 后续使用，按用户指定范围执行

### 历史回填

先核对日期、磁盘、数据源额度和已有任务。以下是一个月的计划预览，不请求历史。注意不要把本节三段命令一起粘贴执行。

```bash
cd ~/apps/CNEquity/deploy/ubuntu
TABLES="$(cat ts192/lists/history-unscoped.txt)"
FROM=2024-07-01
TO=2024-07-31
sudo docker compose exec -T -u cne console cne sync \
  --datasets "$TABLES" --start "$FROM" --end "$TO" --plan > "$HOME/cnequity-history-plan.log"
```

只有用户要求执行这批真实下载时，才在同一终端运行：

```bash
sudo docker compose exec -T -u cne console cne sync \
  --datasets "${TABLES:?先设定名单}" --start "${FROM:?先设定开始日}" --end "${TO:?先设定结束日}"
```

先按月倒序试跑，按期表需要覆盖对应期末日。参照仓库 `deploy/ubuntu/ts192/README.md` 中的分组、日志、续跑与修订复核方法。已写入的普通日期可按缺口续补，指定代码和按期任务可能再次请求。检查失败日期、延期日期、覆盖起止、空响应和来源权限。长时间任务使用持久会话，给快照留出采集窗口。不要以一次作业成功宣称覆盖了所有年份。

### 自动更新

用户要求开启后，在本机控制台或下方原生命令中选择一种。确认预览范围和当前时区。命令会交互确认，不要额外安装另一套宿主机调度。

```bash
cd ~/apps/CNEquity/deploy/ubuntu
sudo docker compose exec -u cne console cne schedule install --events-group ts_calendar --events-every 720
sudo docker compose exec -T -u cne console cne schedule status
```

模板默认北京时间 20:30 日更、22:30 后补当日遗漏快照，自然日事件组另外按 720 分钟间隔检查。至少等待一次系统触发并复查最近心跳。已安装、已触发、已成功入库要分别报告。通过网页「定时任务」暂停或调整。自然日当天最后一次执行之后到达的新闻、延迟财报及历史修订仍需复查，详见仓库操作指南。

## 8. 已有部署、升级和恢复

- **仅检查或重启**。核对实际部署账号、分支、工作区、Compose 项目、数据盘及现有定时任务。如果服务健康且配置符合要求，直接复用。已存在但停止的服务要先检查旧计划是否会触发下载。确认可以启动后，在原部署目录执行 `sudo docker compose up -d --no-build --wait`。
- **仅更新配置**。从 `169fcd1d` 到 `d75bc362` 只增加配置和文档，无需重建镜像。仅在正确的干净分支上快进，先核对目标提交，不要覆盖自定义配置。拉取后按第 6 节核对再切换。
- **更新应用**。确认升级在任务范围内。暂停定时任务，等待写入结束，记录旧提交、镜像 ID、UID/GID 和计划。停服务后备份数据盘的 home、lake、部署目录 .env 和调度定义。密钥备份加密保管。确认备份可用后，再按目标版本升级、重建并重新验收。分支出现分叉或本地修改时，不自动强制覆盖、清理或重置。
- **配置回滚**。先暂停任务、等待写入结束，停服务。核对第 6 节记录的备份后，将当前配置另存，再把该备份以权限 600 恢复为同目录的 cne.toml。启动原服务并验收。配置回滚不会撤销已经入库的数据。若升级涉及存储迁移，先核对数据格式与旧镜像兼容性。
- **禁止清空持久卷**。不要执行 `docker compose down -v`、全局 Docker 清理、跨项目停机或递归重置已有数据目录权限。只在本项目范围内排障。

| 现象 | 排查顺序 |
|---|---|
| 镜像构建失败 | 检查失败的下载站点、DNS、代理、证书、磁盘和架构。保留脱敏首个错误 |
| 服务无法启动或不健康 | 核查挂载、8787 占用、`sudo docker compose ps` 和 `sudo docker compose logs --tail 80 console` |
| 网页无法访问 | 先在服务器检查回环接口，再确认电脑上的 SSH 隧道及本地 18787 端口 |
| 配置或写入权限错误 | 对比宿主机目录所有者、.env UID/GID 和容器 cne 用户，确认以整个目录挂载 |
| 网关超时、429、503 或拒绝 | 保留错误种类、接口、日期和任务编号，等待内置重试或冷却。持续失败时停止扩大请求范围 |
| 调度看似开启但未更新 | 检查 `cne schedule status`、最近心跳、研究包过滤、密钥状态、数据日期和失败批次 |

## 9. 请按此格式交付结果

只提供已核实的值，未完成项说明原因。不得粘贴密钥、完整环境变量、原始网关响应或含敏感字段的日志。

```text
部署结果：已完成 / 部分完成 / 阻塞
服务器与版本：Ubuntu 版本、架构、部署账号、分支或 detached HEAD、完整 SHA
持久化：源码目录、配置目录、数据盘挂载点、可用空间、定时卷
服务：容器健康、回环监听、ops_enabled、read_only、配置校验
访问方式：可直接复制的 SSH 隧道命令、浏览器地址
数据验收：密钥校验状态、单日请求状态、实际新增或跳过、读回日期和交易所
采集范围：识别表数、日更组、事件组、需指定代码数
自动调度：关闭 / 已安装 / 已触发 / 已验证入库，附最近时间
历史下载：未启动或已执行的精确范围、失败和待补项
回滚与遗留：备份位置、尚未验证的内容、需要用户补充的信息
```
