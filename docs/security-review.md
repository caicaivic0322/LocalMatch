# Security Review Checklist

- [x] JWT 私钥/公钥由 Secrets 挂载，支持轮换
- [x] 日志默认脱敏（user_hash）
- [x] 速率限制保护验证码请求
- [x] MinIO 上传使用短期签名 URL
- [ ] 与第三方内容审核对接（MVP 占位）
