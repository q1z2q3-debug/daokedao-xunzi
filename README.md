# 润泽说 道可道之荀子

《荀子》三十二篇的四体分卷通释读本。一篇一格（XZ001–XZ032），六卷：

| 卷 | 名 | 格 | 体 |
| --- | --- | --- | --- |
| 卷一 | 劝学修身 | XZ001–XZ005 | 论说 |
| 卷二 | 论士衡人 | XZ006–XZ010 | 论说 |
| 卷三 | 王霸君道 | XZ011–XZ016 | 论说 |
| 卷四 | 天论正论 | XZ017–XZ020 | 论说 |
| 卷五 | 解蔽正名 | XZ021–XZ024 | 名辩／论说 |
| 卷六 | 赋篇杂录 | XZ025–XZ032 | 赋体／杂录 |

- 站点：https://q1z2q3-debug.github.io/daokedao-xunzi/
- 卷本页：https://q1z2q3-debug.github.io/daokedao-xunzi/book.html
- 安卓安装包：https://q1z2q3-debug.github.io/daokedao-xunzi/dl/daokedao-xunzi-v0.1.32.apk （2.2 MB，零权限、断网可读；校验 `docs/dl/SHA256SUMS.txt`）
- 全本离线单文件：https://github.com/q1z2q3-debug/daokedao-xunzi/releases/download/apk-v0.1.32/daokedao-xunzi-v0.1.32-full.html
- 体例：[`book/体例.md`](book/体例.md)

每格十四节：章旨、原文、校勘与句读、字义、今译、篇旨与结构、义理四论与反证、荀学之辨、名物与制度、时代之问、跨典、真伪与晚出、双卡、少年读。

双图各用一体：论说篇用「论式图」（HTML，按篇内论证次序分段）；正名篇用「名实图」；成相、赋用「赋体图」；杂录六篇用「故事图」（单文件 HTML，只取旧籍实有之事）。图二「义理图」为手写 SVG，760×540，一句断语压底。

底本：王先谦《荀子集解》，参校杨倞注、郝懿行《荀子补注》、王念孙《读书杂志》。异文入「校勘与句读」，真伪入「真伪与晚出」一节，逐篇交代。

## 目录结构

```
book/      母本（一篇一文件）、ascii/（纯 ASCII 单篇）、chapters.json、卷表.md、体例.md
scripts/   构建脚本（build_story_xz.py / gen_xz_fig.py / xz_publish.py 等）
assets/    story/（图一 HTML）、fig/（图二 SVG）
docs/      GitHub Pages 站点（main:/docs）
```

## 构建

```bash
python3 scripts/build_ascii.py
python3 scripts/build_book.py
python3 scripts/build_site.py
python3 scripts/xz_publish.py --cid xz001 --ver 0.1.1 --name 劝学 --duan 学不可以已 --slug xue-bu-ke-yi-yi --acts 6
```
