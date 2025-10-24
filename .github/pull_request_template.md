## Summary
- 

## Testing
- [ ] Unit tests (`pytest`, `npm test`)
- [ ] Integration / E2E (`detox`)
- [ ] Performance / Load (如适用)
- [ ] 手动验证（描述场景）

## Security & Privacy
- [ ] JWT 密钥未硬编码，轮换计划确认
- [ ] 日志不泄露 PII（仅使用 user_hash）
- [ ] MinIO 签名 URL 时效符合策略
- [ ] 反滥用 & 速率限制工作正常

## Observability
- [ ] Prometheus 指标覆盖新增路径
- [ ] Loki 日志包含 request_id
- [ ] Tracing 覆盖关键事务

## Deployment
- [ ] Alembic 迁移及回滚脚本更新
- [ ] 种子数据（如需）
- [ ] Runbook / 发布说明更新

### Checklist
- [ ] 关联 Issue 已关闭
- [ ] 文档更新
- [ ] UI 变更附截图
- [ ] QA 签字（如需）
