# DocEase OFD/CAJ Toolkit · 文易通 OFD/CAJ 工具包

Version: Doc-1.0.0


> **Honest scope / 如实说明**：本仓库是**工具包/封装（toolkit/wrapper）**，不是把第三方引擎改名冒充自有核心。OFD 高保真渲染引擎与 CAJ 转换引擎均为第三方开源项目（见 [THIRD-PARTY.md](THIRD-PARTY.md)），本仓库不打包其代码/二进制，只以依赖声明引用；本仓库自有代码（OFD 解析、CAJ 调用封装、浏览器胶水、示例）按 **AGPL-3.0-only** 开源，并提供商业授权（双授权）。
>
> This repository is a **toolkit/wrapper**, not a rebranded copy of third-party engines. The OFD rendering engine and the CAJ conversion engine are third-party open-source projects (see [THIRD-PARTY.md](THIRD-PARTY.md)); they are referenced as dependencies, not vendored. Our own code (OFD parser, CAJ wrapper, browser glue, examples) is **AGPL-3.0-only**, with a commercial license available (dual licensing).

## 中文

### 能做什么
- **OFD 解析（自有代码）**：解析 OFD 包（ZIP+XML），取标题/作者、页数、页面尺寸、逐页文字（TextCode）。纯 Python 标准库，无第三方依赖。
- **CAJ/KDH/HN/C8 转 PDF（封装）**：调用你自行安装的第三方 MIT 引擎 [rwv/caj2pdf-rust](https://github.com/rwv/caj2pdf-rust) CLI；浏览器端胶水见 `src/js/caj-bridge.mjs`（需自备其 WASM 构建，不含字体包）。
- **OFD 高保真渲染转 PDF/图片/Word/HTML、OFD 合并、CAJ 阅读器等完整功能**在在线站 [docease.net](https://docease.net)（文易通），浏览器本地处理、不上传文件。OFD 渲染基于 Apache-2.0 的 [@sharp9/ofdjs](https://github.com/isee15/ofdjs) 并有本地补丁（AbbreviatedData 路径、印章渲染、DPI 缩放修正等）；补丁目前只存在于站点压缩包内、未以源码形式随本仓库发布——这是现状，不假装已开源。

### 快速开始
```bash
python examples/convert_ofd.py            # 自造最小 OFD 样例并解析
python examples/convert_ofd.py your.ofd   # 解析你的 OFD
PYTHONPATH=src python -m docease_toolkit.cli info your.ofd
PYTHONPATH=src python -m docease_toolkit.cli text your.ofd
python -m unittest discover -s tests
# CAJ（需先按 THIRD-PARTY.md 安装 caj2pdf-rust CLI）
PYTHONPATH=src python -m docease_toolkit.cli caj paper.caj paper.pdf
```

### 在线使用 / 会员（引流）
不想自己部署：[docease.net](https://docease.net) 提供 OFD/CAJ/PDF/Word 等 88 个工具，本地处理不上传。会员 **¥10 / ¥48 / ¥98**（以网站现行价格为准）。

### 企业服务
- **私有化部署**：见 [docs/private-deployment.md](docs/private-deployment.md)
- **API**：**目前不存在现成 API**，需新建，见 [docs/api.md](docs/api.md)（不要误以为已有）
- **商业授权（免 AGPL 义务）**：见 [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md) 与 [docs/pricing.md](docs/pricing.md)（建议价，待确认，未生效）
- **赞助**：见 [.github/FUNDING.yml](.github/FUNDING.yml)（GitHub Sponsors 资格取决于居住地与 Stripe Connect 支持地区，发布前需确认）

### 协议
自有代码 AGPL-3.0-only（[LICENSE](LICENSE)）；第三方组件保留原协议与署名（[THIRD-PARTY.md](THIRD-PARTY.md)）；名称/LOGO 不随代码授权（[TRADEMARK.md](TRADEMARK.md)）；贡献需同意 [CLA.md](CLA.md)。

## English

### What it does
- **OFD parsing (our code)**: parse an OFD package (ZIP+XML) for title/author, page count, page boxes and per-page text (TextCode). Pure Python standard library.
- **CAJ/KDH/HN/C8 to PDF (wrapper)**: invokes the third-party MIT-licensed [rwv/caj2pdf-rust](https://github.com/rwv/caj2pdf-rust) CLI that you install separately; browser glue in `src/js/caj-bridge.mjs` (bring your own WASM build; no font pack bundled).
- **Full-fidelity OFD rendering to PDF/image/Word/HTML, OFD merge, CAJ reader** etc. are on [docease.net](https://docease.net) (DocEase), processed locally in your browser. OFD rendering is based on Apache-2.0 [@sharp9/ofdjs](https://github.com/isee15/ofdjs) with local patches (AbbreviatedData paths, stamp rendering, DPI scaling fixes); those patches currently exist only inside the site bundle and are **not** published as source in this repo — stated plainly, not dressed up as open source.

### Quick start
```bash
python examples/convert_ofd.py
python examples/convert_ofd.py your.ofd
PYTHONPATH=src python -m docease_toolkit.cli info your.ofd
python -m unittest discover -s tests
```

### Hosted service / membership
[docease.net](https://docease.net) offers 88 OFD/CAJ/PDF/Word tools, local in-browser processing. Membership **¥10 / ¥48 / ¥98** (current site pricing prevails).

### Enterprise
Private deployment: [docs/private-deployment.md](docs/private-deployment.md) · API: **does not exist yet**, must be built — [docs/api.md](docs/api.md) · Commercial license: [COMMERCIAL-LICENSE.md](COMMERCIAL-LICENSE.md), [docs/pricing.md](docs/pricing.md) (suggested prices, to be confirmed, not in effect) · Sponsoring: [.github/FUNDING.yml](.github/FUNDING.yml).

### License
Our code: AGPL-3.0-only ([LICENSE](LICENSE)). Third-party components keep their own licenses and attribution ([THIRD-PARTY.md](THIRD-PARTY.md)). Names/logos are not licensed with the code ([TRADEMARK.md](TRADEMARK.md)). Contributions require the [CLA.md](CLA.md).
