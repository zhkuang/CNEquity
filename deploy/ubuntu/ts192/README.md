# 192 张 Tushare 扩展表的历史初始化与日更

本目录随 `feat/tushare-etf` 分支分发。[配置模板](cne-192.toml)、[逐表清单](inventory.csv)、[证券代码范围](scopes.md)和[批量名单](lists/)都可以在服务器上直接使用。模板只引用由原生控制台保存的密钥文件。单独更新这套配置无需重建镜像。

## 一、范围和前提

- 请先按[Ubuntu 部署指南](../README.md)启动控制台，在网页保存并验证 Tushare 密钥。下方整份切换命令适用于初始配置，会更换配置和调度组。已自定义配置的服务器请先合并差异。不要在已有任务运行时切换。如果开过原生定时任务，先在控制台暂停，避免重启时自动取数。
- 基于当前 Fork 的分类，192 张中 124 张按日期或报告期请求且不要求证券代码，40 张能回填但要求代码，28 张只提供采集日快照。快照包括 18 张免填代码表和 10 张需代码表。接口可回填不代表已查明历史首日。清单里的“下界”来自代码，不能作为供应商覆盖保证。
- 模板显式选入 192 张并打开对应原始归档。暂停本版本其他内置日更组、事件组，保留原生的处理和维护逻辑。自动计划含 102 张交易日任务（66 张普通日期、18 张按期、18 张快照）和 40 张自然日任务。排除要求代码的 50 张，因此旧模板指定的沪深 300 也需要按第四节明确纳入。不要同时把一张表加入两个组。
- 默认新闻来源仅 cls 和财联社，分钟频率 5min。可选来源参照该版本 src/cnequity/steps/tushare_information.py。实际采集范围取决于所选来源、频率和接口提供的内容。新闻源选择变化时复核已有日期是否要重取。
- 原生模板的 Tushare 开关可能加入其他原生步骤。本文件显式指定组内步骤。升级后用 cne sync --plan 核对新增的内置组。模板不负责已经复用原生表的另外 31 个接口。

## 二、部署配置

在 Ubuntu 的 Bash 中进入已部署的仓库。下例沿用 `~/apps/CNEquity`，如安装在其他目录，请相应调整。先核对当前分支和工作区，拉取更新不会自动替换运行中的配置。

```bash
cd ~/apps/CNEquity
git status --short --branch
git branch --show-current
```

确认当前分支为 `feat/tushare-etf`。如本次更新也包含应用代码或镜像依赖，按[升级说明](../README.md#跟随主项目升级)重建服务后再切换。

```bash
git pull --ff-only origin feat/tushare-etf
cd deploy/ubuntu
grep '^CNE_HOME=' .env
grep '^api_url' ts192/cne-192.toml
df -h "$(sed -n 's/^CNE_HOME=//p' .env)"
```

确认 `.env` 的 `CNE_HOME` 指向本项目的数据盘，且 `api_url` 是当前密钥对应的网关。若网关不同，请先在仓库外的配置副本上改好地址，再相应调整下面的 install 源路径。

以下从 .env 读取路径，校验候选文件并备份原配置后再替换，不删除数据。已有自定义设置请手工合并，勿整份替换。

```bash
(
set -eu
cd ~/apps/CNEquity/deploy/ubuntu
STORE="$(sed -n 's/^CNE_HOME=//p' .env)"
test -n "$STORE" && test -d "$STORE/home" || exit 1
test -s "$STORE/home/.config/cnequity/keys/tushare" || { echo '先通过网页保存并验证密钥'; exit 1; }
test -s "$STORE/home/cne.toml"
test -f ts192/cne-192.toml
install -m 600 ts192/cne-192.toml "$STORE/home/cne-192.candidate.toml"
sudo docker compose exec -T -u cne console cne config validate --config /home/cne/cne-192.candidate.toml
sudo docker compose exec -T -u cne console cne sync --config /home/cne/cne-192.candidate.toml --plan
backup="$STORE/home/cne.toml.before-192-$(date +%Y%m%d-%H%M%S)"
cp -p "$STORE/home/cne.toml" "$backup"
echo "原配置备份 $backup"
sudo docker compose stop console
mv "$STORE/home/cne-192.candidate.toml" "$STORE/home/cne.toml"
sudo docker compose up -d --no-build --wait
sudo docker compose exec -T -u cne console cne config validate
)
```

若需恢复，暂停定时任务，等当前写入完成，停服务，把刚才输出的备份复制回同目录 cne.toml，再执行 docker compose up -d --no-build --wait。仅恢复配置不会还原或删除已入库的数据。

## 三、历史回填

从以下命令开始。后续每个新终端都先定义 cne 函数。

```bash
cd ~/apps/CNEquity/deploy/ubuntu
cne() { sudo docker compose exec -T -u cne console cne "$@"; }
cne config validate
cne sync --plan
cne sync --datasets ts_trade_cal,ts_fund_daily,ts_anns_d --start 2024-07-25 --end 2024-07-25 --plan
```

删除末尾 --plan 才会下载。先跑上面三张的单日样本，再看运行记录、沪深日历、基金条数、公告日期和磁盘。下面以一个月为例，分别执行预览和实际命令。大区间建议在 tmux 等持久会话中运行。

```bash
TABLES="$(cat ts192/lists/history-unscoped.txt)"
FROM=2024-07-01
TO=2024-07-31
cne sync --datasets "$TABLES" --start "$FROM" --end "$TO" --plan > "$HOME/cnequity-history-plan.log"
```

```bash
cne sync --datasets "$TABLES" --start "$FROM" --end "$TO"
```

上面会真的请求 124 张表。可以替换为 dates-session.txt、dates-calendar.txt、dates-month.txt、dates-quarter.txt、dates-week.txt、dates-year.txt 分开跑。日期包含首尾。按期请求要覆盖期末日，例如季度表不能只给 7 月。按月从最近完整月份往前补，避免大量接口在早于实际首日时连续失败。最后补当前月截至昨天。并非所有接口在历史上同时上线。

按月批量示例。先按实际需要改首尾，下面默认仅一月。记录失败月份，不将命令返回成功当作完整性证明。中断后可调整首尾重跑。每批都有日志，使用 tmux 时先进入会话再定义函数。若频繁限流或密钥异常，应停止大批次，检查后再继续。

```bash
(
set -euo pipefail
export TZ=Asia/Shanghai
first=2024-07-01
month=2024-07-01
tables="$(cat ts192/lists/history-unscoped.txt)"
logs="$HOME/cnequity-history-logs/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$logs"
while [[ "$month" > "$first" || "$month" == "$first" ]]; do
  next=$(date -d "$month +1 month" +%F)
  end=$(date -d "$next -1 day" +%F)
  if ! cne sync --datasets "$tables" --start "$month" --end "$end" > "$logs/$month.log" 2>&1; then
    echo "$month" >> "$logs/failed.txt"
    echo "该批有异常 $logs/$month.log，先检查，避免持续请求"
    exit 1
  fi
  month=$(date -d "$month -1 month" +%F)
done
)
```

核对原生控制台的数据集、日期、行数和最近任务。普通日期按缺口续补，按期和指定代码任务可能重新请求。逐项处理 failed_days、days_deferred、coverage_status，确认空数据是真空还是权限、限流或日期问题。连续失败会提前停止日期遍历。必须按源核对最早可用日、有效证券范围、交易日缺口和重复数据，才可声明历史完整。

## 四、需要证券代码的表

参看[分组清单](scopes.md)。先取得各市场包含历史退市品种的代码及有效起止日，按实际存续期和品种分批。不能将今天仍在交易的股票名单直接倒推到十年前。配置中的示例都是注释，不会发起请求。代码与历史日期应匹配，否则有的接口会因个别代码无数据拒绝整批。不要把所有代码直接填给所有日期。

示例为在已有 [sources.tushare.symbols] 下启用 index = ["000300.SH"]，确认变更后执行下列命令。这里仅覆盖沪深 300，不代表所有指数。

```bash
STORE="$(sed -n 's/^CNE_HOME=//p' .env)"
nano "$STORE/home/cne.toml"
cne config validate && sudo docker compose restart console
cne sync --datasets ts_index_daily --start 2024-07-01 --end 2024-07-31 --plan
```

确认后去掉 --plan。按范围选择 lists/history-index.txt 等分组，或只选单表。批量按日、按代码、按页请求的量级相乘。分钟、筹码和财务表要分别估算容量，不建议和普通日线一起跑。只有在对应范围稳定后，才按 scopes.md 将合格表加入原生任务组，保留 compact 在末尾。实时快照需在相应市场交易时段采集，历史分钟线不能还原当时的所有实时状态。

[scoped-ready.txt](lists/scoped-ready.txt) 列出 39 张有过样本且需代码的历史表，未填齐有效代码和期间前不能直接使用。[review](review/) 下是包含待验表的完整股票清单，仅供查阅。ts_stk_auction_o 有竞价冲突，ts_rt_min 和 ts_rt_min_daily 有过期行情，保留拦截，单独验收通过后再考虑纳入。

## 五、每天更新

快照不可回补。验收通过后优先开始留存，不必等全部历史下载完成。先完成一次小批测试，确认没有正在跑的历史任务。原生计划按北京时间 20:30 日更，22:30 之后补当日漏掉的快照，ts_calendar 额外按自然日每 720 分钟检查一次。已有研究包选择可能限制日更组，应在页面确认未限定研究包。安装命令会显示确认范围。

```bash
cd ~/apps/CNEquity/deploy/ubuntu
sudo docker compose exec -u cne console cne schedule install --events-group ts_calendar --events-every 720
sudo docker compose exec -T -u cne console cne schedule status
```

隔一两分钟再看状态和控制台。只使用一套调度，不额外装宿主机 cron。长时间历史任务应错开运行窗口，尤其不要挤掉不可重建的快照。自然日定时采集不保证当天最后一次运行后的信息都被捕获。停机、晚到信息、历史修订需重查，按期任务正常只看最近已结束的期间。

核对最近几日的自然日数据，按需重新请求已覆盖日期。--redo all 是显式重取，先看计划，确认后再执行。建议将财报复查范围扩大到最近几个报告期。模板没有额外安装滚动重抓程序。

```bash
cne sync --datasets ts_news,ts_major_news,ts_anns_d,ts_idx_anns,ts_cctv_news,ts_npr,ts_monetary_policy \
  --start "$(TZ=Asia/Shanghai date -d '3 days ago' +%F)" \
  --end "$(TZ=Asia/Shanghai date -d yesterday +%F)" --redo all --plan
```

快照表禁止使用历史日期回填。实际覆盖以入库证据和人工抽查为准。配置和预览已用临时目录验证，未使用真实密钥采集上述历史。
