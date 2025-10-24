# LocalMatch Runbook

## 启动

```bash
make up
```

验证健康：访问 `http://localhost:8000/api/v1/health`。

## 常见操作
- 数据迁移：`make migrate`
- 回滚：`make rollback`
- 种子数据：`make seed`

## 故障排除
- API 无法访问：检查 `docker compose logs api`
- 消息延迟超标：查看 Grafana 面板《Chat Delivery Latency》

## 灾备
- 触发 `scripts/rollback.sh` 恢复上一版本
- MinIO 启用版本控制，必要时回滚对象
