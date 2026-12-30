# Third-party components / 第三方组件与协议

本仓库**不打包**以下第三方代码/二进制，只以依赖声明引用。使用者须自行取得并遵守其协议。核查日期：2026-12-29（以站点现行文件与上游仓库为准）。

| 组件 | 用途 | 来源 | 协议 | 传染性/义务 |
|---|---|---|---|---|
| @sharp9/ofdjs 0.1.0（OFD 渲染） | 站点 OFD 转 PDF/图片/Word/HTML 的渲染引擎，站点有本地补丁 | https://github.com/isee15/ofdjs | Apache-2.0 | 非 copyleft；保留版权/协议/NOTICE、标注修改；含专利授权条款 |
| cssomnom（随 ofdjs 打包） | CSS 解析 | Google LLC | Apache-2.0 | 同上，保留署名 |
| rwv/caj2pdf-rust（CAJ 引擎，Rust+WASM） | CAJ/KDH/HN/C8 转 PDF | https://github.com/rwv/caj2pdf-rust | MIT | 非 copyleft；保留版权与协议文本 |
| dlmalloc 0.2.13 / hashbrown 0.17.1 | caj2pdf WASM 的 Rust 依赖 | crates.io | MIT OR Apache-2.0 | 非 copyleft；保留署名 |
| CNKI 字体包（HGSS_CNKI 等） | CAJ HNC8 字体 | caj2pdf-rust fonts-v1 release | **非开源字体，权利归原权利人** | **本仓库与站点桥接均不打包**（站点以 fonts:false 调用）；使用者自行评估字体授权，勿随产品分发 |

说明：
- 站点后端（Office/PDF/电子书等）使用 LibreOffice（MPL-2.0）、Calibre（GPL-3.0）等，**不在本仓库范围内**，本仓库不含后端代码。
- 自有代码与第三方代码的边界：`src/`、`examples/`、`tests/` 为自有（AGPL-3.0-only）；上表组件为第三方。把自有代码与 Apache/MIT 组件组合分发时，第三方部分仍按原协议，自有部分按 AGPL-3.0（或商业授权）。
- 若未来把 ofdjs 本地补丁以源码发布，须保留 Apache-2.0 署名并标注修改，不得改称自有协议。
