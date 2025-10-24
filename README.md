# LocalMatch MVP

LocalMatch 是一款面向本地同城用户的私有化相亲与聊天应用。该仓库遵循 caizhen Constitution 的“规格驱动、隐私优先、可观测、可回滚”原则，以 monorepo 形式包含移动端、后端、基础设施与运维文档。

## 仓库结构

```text
apps/localmatch/
├── backend/            # FastAPI 服务（REST + WebSocket）
├── mobile/             # React Native TypeScript 客户端
├── infrastructure/     # Docker Compose、Traefik 等部署工件
├── observability/      # Prometheus、Grafana、OTel 配置
├── scripts/            # 迁移、种子数据、回滚脚本
├── docs/               # 安全、运行手册、发布说明模板
└── README.md           # 本文件
```

## 快速开始

```bash
# 安装依赖
make install

# 启动全部服务（PostgreSQL、Redis、MinIO、API、WebSocket、Prometheus、Grafana、Loki）
make up

# 运行测试与安全扫描
make verify
```

详情请参考 `docs/runbook.md` 与 `specs/002-define-localmatch/quickstart.md`。
