#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建《润泽说 道可道之荀子》卷首页与站首页。

源：book/*.md（前言、序、体例、篇目表）；篇文件 book/CJ###-*.md（有则并入目录）
产出：docs/book.html（封面·扉页·前言·序·体例·篇目表）、docs/index.html（目录入口）
用法：python3 scripts/build_book.py
"""
from datetime import date
import glob
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import daokedao_book as kit  # noqa: E402

SITE = "https://q1z2q3-debug.github.io/daokedao-xunzi"
REPO = "https://github.com/q1z2q3-debug/daokedao-xunzi"
VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
def _build_date():
    try:
        return subprocess.check_output(['git', 'log', '-1', '--format=%cd', '--date=short'],
                                       text=True).strip() or date.today().isoformat()
    except Exception:
        return date.today().isoformat()


DATE = _build_date()


def _apk_info():
    cands = sorted(glob.glob(os.path.join(ROOT, "dist", "daokedao-xunzi-*.apk")),
                   key=lambda p: [int(x) for x in os.path.basename(p).split("-v")[1].split(".apk")[0].split(".")])
    if not cands:
        return "daokedao-xunzi.apk", "—", "—"
    p = cands[-1]
    mb = os.path.getsize(p) / 1048576.0
    import hashlib
    sha = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return os.path.basename(p), ("%.1f MB" % mb), sha[:8]


APK_NAME, APK_SIZE, APK_SHA = _apk_info()
SINGLE_NAME = "道可道之荀子-v%s-全本离线.html" % open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
CSS = open(os.path.join(ROOT, "scripts/_style.css"), encoding="utf-8").read()
CSS += "\n.wrap table.t{width:100%;table-layout:fixed}\n.wrap table.t td,.wrap table.t th{word-break:break-word}\n"
book = os.path.join(ROOT, "book")
docs = os.path.join(ROOT, "docs")


def md2html(path):
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--no-highlight", path],
                          capture_output=True, text=True, check=True).stdout


COVER = kit.cover(
    title="荀子",
    sub="荀子三十二篇 · 四体分卷读本",
    tag="六 卷 · 三 十 二 篇",
    seal="荀",
    gatha_first=("學不可以已", "青取之於藍"),
    gatha_second=("涂之人可以為禹", "隆禮重法"),
    meta=["底本　王先謙《荀子集解》", "參校　楊倞注、郝懿行《荀子補注》、王念孫《讀書雜志》",
          "體例　四體分六卷 · 一篇為格 · 每格十四節 · 雙圖雙版", "v" + VER + " · 二〇二六"],
)

FRONTIS = kit.frontis(
    title="润泽说 道可道之荀子",
    sub="荀子三十二篇 · 四体分卷读本",
    lines=[
        ("底本", "《荀子》，依王先谦《荀子集解》，参校杨倞注、郝懿行《荀子补注》、王念孙《读书杂志》"),
        ("参校", "《论语》《孟子》《韩诗外传》《史记》互见之文（异文入校勘，不改原文）"),
        ("体例", "四体分六卷、一篇为一格，共三十二格（XZ001–XZ032）；每格十四节：章旨、原文、校勘与句读、字义、今译、篇旨与结构、义理四论与反证、荀学之辨、名物与制度、时代之问、跨典、真伪与晚出、双卡、少年读"),
        ("篇次", "XZ001–XZ032，依劝学修身、论士衡人、王霸君道、天论正论、解蔽正名、赋篇杂录六卷连排"),
        ("图", "图一按体分三种：论说篇用「论式图」、赋与成相用「赋体图」（标本辞与节奏）、杂录诸篇用「故事图」；图二「义理图」手写 SVG（一句断语压底）；一图一体，不混用"),
        ("版本", "v%s · 二〇二六" % VER),
    ],
)

SECTIONS = [("前言", "前言-读荀子之前.md"), ("序", "序-为什么读荀子.md"),
            ("体例", "体例.md"), ("篇目表", "卷表.md"),
            ("卷末小结 · 卷一 劝学修身", "卷末小结-卷一.md"),
            ("卷末小结 · 卷二 论士衡人", "卷末小结-卷二.md"),
            ("卷末小结 · 卷三 王霸君道", "卷末小结-卷三.md"),
            ("卷末小结 · 卷四 天论正论", "卷末小结-卷四.md"),
            ("卷末小结 · 卷五 解蔽正名", "卷末小结-卷五.md"),
            ("卷末小结 · 卷六 赋篇杂录（并全书终）", "卷末小结-卷六.md")]

body = []
for name, fn in SECTIONS:
    p = os.path.join(book, fn)
    if os.path.exists(p):
        body.append('<section class="ch" id="%s">%s</section>' % (name, md2html(p)))

TPL = open(os.path.join(ROOT, "scripts/_shell_book.html"), encoding="utf-8").read()
SHELL = (TPL.replace("__COVER__", COVER).replace("__FRONTIS__", FRONTIS)
            .replace("__BODY__", "\n".join(body))
            .replace("__VER__", VER).replace("__DATE__", DATE)
            .replace("__APK__", APK_NAME).replace("__APKSZ__", APK_SIZE))
os.makedirs(docs, exist_ok=True)
open(os.path.join(docs, "book.html"), "w", encoding="utf-8").write(SHELL)

d = json.load(open(os.path.join(book, "chapters.json"), encoding="utf-8"))
done = sum(1 for c in d["chapters"] if glob.glob(os.path.join(book, c["id"] + "-*.md")))
total = len(d["chapters"])

groups = []
for c in d["chapters"]:
    if not glob.glob(os.path.join(book, c["id"] + "-*.md")):
        continue
    if not groups or groups[-1][0] != c["公"]:
        groups.append((c["公"], []))
    groups[-1][1].append(c)
grp_html = "".join(
    '<h3>%s</h3><ul class="list">%s</ul>' % (
        g, "".join('<li><a href="%s">%s　%s</a></li>'
                   % (c["page"], c["id"], c["章题"]) for c in cs))
    for g, cs in groups) or '<ul class="list"><li class="todo">正文尚未开笔。</li></ul>'

INDEX = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>润泽说 道可道之荀子</title>
<style>%s</style>
</head>
<body>
<div class="bar"><div></div><div><span class="bname">润 泽 说 · 道 可 道 之 荀 子</span></div></div>
<div class="wrap">
<h1 class="ch">润泽说 道可道之荀子</h1>
<p>《荀子》三十二篇，是「隆礼重法」的战国晚期总结之书：有学、有政、有论、有名、有赋。此本四体分六卷、一篇为一格，共三十二格——论说篇看「主张与其证」，正名篇看「名与实」，赋与成相看「辞与节奏」，杂录看「人与事」；每格十四节，「真伪与晚出」一节必逐篇交代，不含混。</p>
<p><a href="book.html">▸ 进入卷首（封面 · 扉页 · 前言 · 序 · 体例 · 篇目表）</a></p>
<p class="t">已成 %d 章 / 共 %d 章　·　v%s</p>
<!-- apk-dl:start -->
<div class="apk-dl"><p><a class="apk-btn" href="dl/__APK__">下载安卓安装包（APK）↓　__APKSZ__</a></p>
<p class="note">零权限、断网可读，含全书全文与双图；校验值见 <a href="dl/SHA256SUMS.txt">SHA256SUMS</a>（SHA-256 __APKSHA__…）。</p>
<p class="note">也可不装包，直接读单文件全本：<a href="dl/__SINGLE__">__SINGLE__</a>（零外链，一个文件装下三十二格）。</p></div>
<!-- apk-dl:end -->
<h2>已成章目</h2>
%s
<div class="foot"><div>润泽说 道可道之荀子　v%s　（%s）</div>
<div><a href="book.html">卷首</a><a href="%s">GitHub</a></div></div>
</div>
</body>
</html>
""" % (CSS, done, total, VER, grp_html, VER, DATE, REPO)

INDEX = (INDEX.replace("__APK__", APK_NAME).replace("__APKSZ__", APK_SIZE)
         .replace("__SINGLE__", SINGLE_NAME)
         .replace("__APKSHA__", APK_SHA))
open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(INDEX)
open(os.path.join(docs, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
print("book.html / index.html 已出，已成 %d/%d 章" % (done, total))
