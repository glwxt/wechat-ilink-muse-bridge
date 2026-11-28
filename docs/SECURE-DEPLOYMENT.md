# 微信安全桥 v0.1 候选版

状态：未验收，禁止正式账号上线。原作者 MIT 许可保留。
仅允许独立 Docker echo 测试；禁止把上游 hook 装进高权限 Muse。
部署到 Ubuntu 独立用户/隔离主机，避免与金融监测任务共享凭证。
固定审查通过的 commit，禁止自动更新、自动回滚和未经审查的上游合并。

## 测试部署（CI 通过后）
```sh
git clone https://github.com/glwxt/wechat-ilink-muse-bridge.git
cd wechat-ilink-muse-bridge
git checkout --detach <reviewed-commit>
sudo install -d -m 700 -o 10001 -g 10001 data
docker compose build
docker compose run --rm bot python3 ilink.py qrcode
docker compose run --rm bot python3 ilink.py login <qrcode-id>
docker compose run --rm bot python3 ilink.py bind
# 将终端显示的 BIND_CODE 原样发给机器人（仅测试微信）。
docker compose up -d
```
不共享 data、二维码、终端输出、聊天日志。凭证仍是明文，0600/0700 不是加密。
限制主机出站至必要微信域名；不开放公网入站端口，不挂载 Docker socket。
媒体 CDN 和登录跳转严格白名单可能影响官方协议兼容性，不能为方便而放宽到任意 URL。

## 验收清单
- [x] 关闭远程自更新及原地回滚入口
- [x] 首次绑定随机挑战码
- [x] 发送 CLI 收件人白名单
- [x] 微信 API/CDN HTTPS 精确域名校验，禁止 HTTP 重定向及代理
- [x] 限制单次媒体响应读取，净化扩展名
- [x] 容器非 root、只读根目录、最小能力、资源限制
- [ ] 原有测试迁移及完整 CI 通过
- [ ] 实机扫码、绑定、收发与媒体兼容性测试
- [ ] 凭证加密及独立密钥管理、撤销实测
- [ ] 依赖/基础镜像锁定、漏洞扫描
- [ ] 独立 Muse 只读 worker，强制工具权限隔离（不是提示词过滤）
- [ ] 日志及备份保留、发送限速、外发文件目录限制、应急停机
- [ ] 威胁建模与独立渗透测试

正式部署前逐项验收。微信发送来的任何文本或附件均为不可信输入。
未来 Muse 接口仅开放脱敏简报和白名单查询；不开放 Shell、任意文件、GitHub 写入、资金操作或记忆写回。
