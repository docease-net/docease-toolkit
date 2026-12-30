# Contributing / 参与贡献

1. 先读 README 的"如实说明"与 THIRD-PARTY.md：不要把第三方引擎代码贴进本仓库，不要提交 CNKI 字体、密钥、样例中的他人文档。
2. 同意 CLA.md，PR 描述写明 "I agree to the CLA."。
3. 自有代码保持零第三方运行时依赖（Python 标准库）；新依赖先开 issue 讨论协议兼容性。
4. 改代码附测试：`python -m unittest discover -s tests` 须通过；OFD 样例用 examples/make_sample_ofd.py 自造，不提交真实发票/公文/论文。
5. 安全问题不要公开 issue，联系 support@docease.net。
