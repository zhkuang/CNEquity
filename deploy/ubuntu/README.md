# Ubuntu 单机部署

交给另一台服务器上的 AI 执行时，请直接转发 [AI 部署与验收手册](AI-DEPLOY.md)。手册包含环境检查、密钥配置、单日入库验证、192 张表的配置切换和回滚步骤。

在 Ubuntu 上用 Docker Engine 和 Compose v2 运行本地 Fork。Compose 只启动一个服务。容器内的 cron 提供系统定时触发，CNEquity 管理任务、进度、失败重试、快照和历史回填。控制台与采集任务都用普通用户 cne 运行，只有 cron 守护进程需要 root。无需 npm，也无需在宿主机再安装定时任务。

默认使用六张扩展表完成首次验证。需要批量回填时，按 [192 张 Tushare 扩展表指南](ts192/README.md) 切换配置。模板和名单已随仓库提供，拉取代码不会改动数据盘上的配置或自动启动下载。

## 第一次启动

准备包含本 Fork 改动的完整源码树。仅复制本目录、仓库根目录的 MCP 镜像或未包含定制改动的公开版本都无法运行这套扩展。以下命令在仓库的 `deploy/ubuntu` 目录下，用能运行 Docker 的普通用户执行。首次构建需要访问镜像仓库、Debian 和 Python 包源。

先把 `store` 换成服务器本地数据盘上当前用户可写的绝对路径。数据目录应在仓库外。下方命令只初始化新目录，不覆盖已有配置。

```bash
store="$HOME/.local/share/cnequity-home"
umask 077
mkdir -p "$store/home" "$store/lake"
test -e "$store/home/cne.toml" || install -m 600 starter.toml "$store/home/cne.toml"
test -e .env || printf 'CNE_HOME=%s\nCNE_UID=%s\nCNE_GID=%s\n' "$store" "$(id -u)" "$(id -g)" > .env
docker compose config --quiet
docker compose up -d --build --wait
docker compose exec -u cne console cne config validate
```

`.env` 只保存路径和当前用户的 UID/GID，已由仓库忽略。单独挂载整个用户目录，控制台可以安全替换配置文件。密钥在网页中填写，由 CNEquity 保存到 `$store/home/.config/cnequity/keys/`，不写入镜像。配置在 `$store/home/cne.toml`，数据和任务记录在 `$store/lake`。请限制这两个目录的访问权限。

只在 Ubuntu 的回环地址监听 8787，适合可信的单用户主机。请勿将控制台直接转发到公网。电脑上保持以下 SSH 隧道运行，然后打开 [控制台](http://127.0.0.1:18787)。

```bash
ssh -N -L 18787:127.0.0.1:8787 user@server
```

## 从一个交易日开始

1. 先核对 `cne.toml` 中的 `sources.tushare.api_url`。默认指向本项目使用的第三方 HTTPS 网关。确认与密钥匹配后，在网页设置中保存密钥并检查，通过后开启 Tushare，暂不开启日更。保存密钥时就会向配置的网关发起验证。
2. 在「操作 → 补数」选择 `ts_trade_cal`，起止均选 2024-07-25，预览后确认。检查任务日志、数据集日期和沪深两行记录。也可以只看命令行计划。
   ```bash
   docker compose exec -u cne console cne backfill ts_trade_cal --start 2024-07-25 --end 2024-07-25 --plan
   ```
3. 模板在内置默认值上选入交易日历、场内基金日线、基金复权、沪深 300 日线、公告和新闻联播六张扩展表。按需编辑持久化配置的 `datasets.best_effort`、`raw_archive.datasets` 和品种范围，参考 [批量配置](../../configs/tushare-batch.example.toml)。手工编辑后执行配置校验并用 `docker compose restart console` 重载。历史补数按表和日期分段预览。快照只能从实际采集日起积累。
4. 如果计划切换到 [192 张表配置](ts192/README.md)，请先切换，再按该指南启用日更和自然日事件组。继续使用初始模板时，确认采集范围后，在设置里打开「Tushare 参与日更」，再在「定时任务」预览并启用自动日更。**原生日更还会包含已启用的内置组，并不限于六张扩展表。** 先核对日更预览，尤其是其他数据源和事件流。需要时用原生 `job.daily.groups.<组名>` 的 `enabled = false` 停用不需要的组。日更按交易日运行，周末公告和新闻需另行检查覆盖、按日期补缺。
5. 约一两分钟后检查定时状态和最近触发时间。容器健康只说明 cron 和端口可用，实际成功与否以运行记录和数据覆盖为准。

```bash
docker compose ps
docker compose logs --tail 80 console
docker compose exec -u cne console cne schedule status
```

## 跟随主项目升级

保留同一个 Compose 项目名、UID/GID、`.env` 和数据目录。升级前确认没有运行中的写任务，安排在定时触发窗口外，停服务后备份 `home`、`lake` 和 `.env`，密钥备份要加密。记录旧版本和定时配置。在开发机合并上游并验证 Fork，再把完整的新版本同步到服务器。不要用模板覆盖已保存的 `cne.toml`。

```bash
docker compose stop
# 在此完成备份和源码更新，再回到 deploy/ubuntu
docker compose up -d --build --wait
docker compose exec -u cne console cne config validate
docker compose exec -u cne console cne config upgrade --dry-run
docker compose exec -u cne console cne schedule status
```

调度定义存在 Docker 命名卷 `crontabs` 中，重建容器会保留。不要执行 `docker compose down -v`。换机或命名卷丢失时，在原生页面重新保存定时计划并确认心跳。升级后检查数据集列表和一小段历史，再恢复正常运行。涉及存储迁移时以对应版本的迁移说明为准，回退时同时核对数据格式和备份。

如果曾部署旧版只读方案，先停用宿主机的旧 `./lake update` 任务和旧容器。沿用备份后的数据目录，按旧 `job.toml` 核对需要保留的差异，移除旧的 `/run/secrets/` 密钥引用，改由网页保存密钥。不要同时运行两个写入同一数据湖的部署。
