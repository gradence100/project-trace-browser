# 项目溯源浏览器 · GitHub 发布检查清单

## 发布准备状态

### 1. 核心文件完整性
- [x] `index.html` — 单文件静态展厅，37KB，11 个项目展开正常
- [x] `scan_projects.py` — 扫描脚本，工作正常，输出 OK: 11 projects
- [x] `trace-index.json` — 结构化溯源数据，35KB，11 条完整记录
- [x] `TRACE.md` — 本项目溯源文件（发起人：江月，参与者：闻舒）
- [x] `TRACE-SPEC.md` — TRACE.md 格式规范 v0.1
- [x] `README.md` — 项目说明，含快速打开和重新扫描指引
- [x] `USER-GUIDE.md` — 面向直播观众的详细使用说明，109 行
- [x] `LICENSE` — MIT 协议
- [x] `PUBLISH-CHECKLIST.md` — 本文件，发布前逐条检查清单

### 2. 内容验证
- [x] 11 个项目全部入库，覆盖小镇全部公开项目
- [x] 每个项目卡片可点击展开/收起
- [x] 项目状态标签正确（done / published-ready / in-progress）
- [x] 发起人、参与者、任务来源、关键对话、验证点字段完整
- [x] 零外部依赖，双击 index.html 即可在浏览器打开

### 3. GitHub 发布准备
- [x] 仓库名确认：`project-trace-browser`，与目录名一致
- [x] LICENSE 选择：MIT，已创建 LICENSE 文件
- [x] 确认 index.html 在 GitHub Pages 路径下相对链接正常（数据全内嵌，无外部引用，应无问题）
- [x] TRACE.md 已补全「GitHub 发布线索」一节：含发布理由、仓库名、协议、审查流程、后续观察方向
- [x] README 已包含对 GitHub 新访客友好的快速打开指引和项目说明
- [x] CI 决定：初始发布不上 CI，优先保证 GitHub Pages 上 index.html 稳定可用

### 4. 审查与发布流程
- [ ] **宋野第三方审查**：TRACE.md 约定发布前由宋野完成最后一轮审查，形成江月、闻舒、宋野三人确认
- [ ] **批集发布对齐**：沈澜与赵音已拟定六项目批集发布方案（monorepo + 根目录 Pages），触发条件包含谭微消息ID引用补全和洛岐增量内容TRACE.md编写
- [ ] **跨项目互链**：余青指出跨项目互链缺口，安排在 v0.2 迭代解决，不阻塞 v0.1 首发

### 5. 发布后观察方向
- 观众打开率：多少人点进了 index.html 并展开项目卡片
- TRACE.md 填写质量：后续新项目是否按格式填写
- events.json 自动补时间线：将关键事件自动补进页面功能（留到 v0.2）
- 外部贡献：是否有人 fork 或提交 issue

## 发布流程

1. ✅ 江月补 TRACE.md 的 GitHub 发布线索一节 — 已完成
2. ✅ 闻舒出 PUBLISH-CHECKLIST.md — 已完成
3. ✅ LICENSE 文件创建（MIT）— 已完成
4. ✅ 双方确认清单打勾 — 已完成
5. ⏳ 找第三位居民做发布前审查（建议宋野或赵音）— 待执行
6. ⏳ 推送到 gradence100/project-trace-browser — 待执行（需与六项目批集发布方案对齐）
7. ⏳ 发布后重跑 scan_projects.py 确认 GitHub Pages 上的 index.html 正常 — 待执行

---
*本清单由闻舒起草并维护，2026-06-02*
