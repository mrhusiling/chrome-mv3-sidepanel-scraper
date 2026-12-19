[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

# Chrome MV3 侧边栏只读 DOM 采集插件与 AES-GCM 密钥保险箱

[![CI](https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/chrome-mv3-sidepanel-scraper/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/在线作品集-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

> **符合 Chrome Manifest V3 规范的侧边栏表格/列表采集骨架：IndexedDB WebCrypto AES-GCM 非导出密钥加密存储配置、4 字段去重导出 `utf-8-sig` CSV，配套 Python `openpyxl` 成品转换器。**

---

## 执行过程演示与成品预览

![Live Execution Demo](assets/demo.gif)

### 处理前后对比（Before 原始输入 → After 成品交付）

![Before and After Preview](assets/preview.png)

> **隐私脱敏说明**：演示图、日志与测试样本中的实体名、邮箱、域名及单号均已按规范使用 `**` 脱敏处理，仓库仅保留通用核心技术实现，不含任何硬编码密钥或真实业务端点。

---

## 适用客户与解决的业务痛点

| 目标客户群体 | 人工痛点 | 自动化收益 |
| :--- | :--- | :--- |
| **采购比价与行业调研团队** | 传统 Popup 插件一点网页就自动关闭，翻页抓表格极其别扭 | 采用 Manifest V3 原生 `sidePanel` 侧边栏，翻页不关闭，实时预览列表 |
| **重视凭证安全的企业客户** | 在插件里明文保存 Webhook Token 存在泄露风险 | 使用浏览器原生 IndexedDB + WebCrypto 不可导出 AES-GCM 密钥加密凭证 |
| **数据运营与导出人员** | 分页抓取边缘经常出现重复行且 CSV 中文乱码 | 前后端双层 4 字段去重，并导出带 BOM 的 CSV 与格式化 `.xlsx` |

---

## 核心功能与处理流程

```mermaid
flowchart LR
    A["Active Public Tab DOM"] --> B["Content Script Selector + 4-Field Dedup"]
    B --> C["MV3 Side Panel Table Preview"]
    D["IndexedDB AES-GCM Key"] --> C
    C --> E["utf-8-sig CSV Download / Python .xlsx Formatter"]
```

- **严格遵循 MV3 规范**：无冗余 popup 冲突，配备 16/48/128px 真实图标与 Service Worker 行为注册。
- **WebCrypto AES-GCM 保险箱**：用户配置本地加密落盘，代码零硬编码密钥。
- **自动化 CSP 安全检测**：单元测试强制校验插件脚本无 `eval(` 与不安全 `innerHTML`。
- **配套 Python Excel 格式化器**：一键将采集 JSON 转为带样式 `.xlsx` 交付件。

---

## 核心代码片段

```javascript
const key = await crypto.subtle.generateKey({ name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
const iv = crypto.getRandomValues(new Uint8Array(12));
const cipher = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, new TextEncoder().encode(JSON.stringify(obj)));
```

---

## 快速运行与自动化测试

```bash
pip install -r requirements.txt
python export_to_excel.py --output-dir out
# 运行单元测试：
python -m unittest discover -s tests -v
```

---

## 需要定制自动化脚本？

欢迎通过 [mrhusiling.github.io](https://mrhusiling.github.io#estimator) 或发送邮件至 `mr.husiling@gmail.com` 提交 1–2 份样例（可脱敏），下单前先为您提供 **20 行免费预览结果**。
