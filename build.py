# -*- coding: utf-8 -*-
"""sdb-webgis-tutorial · 专题首页生成器：读 manifest.json → 写 index.html
用法：python build.py
"""
import json, io, os, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
M = json.load(io.open(os.path.join(HERE, "manifest.json"), encoding="utf-8"))
q = lambda p: urllib.parse.quote(p, safe="/")

CSS = """
:root{
  --bg:#f4f6f4; --card:#ffffff; --ink:#12211b; --ink2:#3d4f47; --ink3:#71847b;
  --line:#e0e6e1; --deep:#0e2b20; --brand:#1b6b4c; --brand-soft:#eef7f1; --brand-line:#b6dcc6;
  --amber:#a86413; --amber-soft:#fff9ec; --amber-line:#f2d59b;
  --teal:#0d7a6e; --teal-soft:#edfaf8; --teal-line:#8fded2;
  --rose:#a82448; --rose-soft:#fff3f6; --rose-line:#f5b9c8;
  --shadow:0 1px 2px rgba(14,43,32,.05),0 10px 26px rgba(14,43,32,.08);
  --radius:14px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-size:15.5px;line-height:1.8;
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:1060px;margin:0 auto;padding:0 26px;position:relative}
.hero{background:linear-gradient(135deg,#08201a 0%,#123c2c 46%,#1f7a52 100%);color:#fff;padding:60px 0 48px;margin-bottom:28px;position:relative;overflow:hidden}
.hero::after{content:"";position:absolute;right:-90px;top:-70px;width:420px;height:420px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,255,255,.16),rgba(255,255,255,0) 66%)}
.kicker{display:inline-block;font-size:12px;letter-spacing:1.2px;font-weight:600;background:rgba(255,255,255,.16);
  border:1px solid rgba(255,255,255,.3);padding:4px 12px;border-radius:99px;margin-bottom:16px}
.hero h1{font-size:32px;line-height:1.28;margin:0 0 12px;font-weight:800;letter-spacing:-.3px}
.hero p{margin:0;color:rgba(255,255,255,.93);font-size:14.6px;max-width:860px}
.hero-meta{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.hero-meta span{font-size:12.5px;background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.24);padding:5px 12px;border-radius:8px}
.btn{display:inline-flex;align-items:center;gap:7px;margin-top:22px;background:#fff;color:#123c2c;font-weight:700;
  font-size:13.5px;text-decoration:none;padding:9px 18px;border-radius:9px;box-shadow:0 4px 14px rgba(0,0,0,.16)}
.btn.ghost{background:rgba(255,255,255,.14);color:#fff;border:1px solid rgba(255,255,255,.4);box-shadow:none;margin-left:10px}
section{margin-top:44px;scroll-margin-top:20px}
.sec-h{display:flex;align-items:flex-start;gap:14px;margin-bottom:18px}
.sec-num{flex:0 0 auto;width:44px;height:44px;border-radius:12px;display:flex;align-items:center;justify-content:center;
  font-size:19px;background:var(--deep);color:#fff;font-weight:800}
.sec-h h2{margin:0;font-size:22.5px;font-weight:800;letter-spacing:-.2px;line-height:1.32}
.sec-h .sub{margin:2px 0 0;font-size:13.5px;color:var(--ink3)}
.s2 .sec-num{background:var(--brand)} .s3 .sec-num{background:var(--teal)}
.s4 .sec-num{background:var(--amber)} .s5 .sec-num{background:#3d6fbf}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:22px 24px;box-shadow:var(--shadow);margin-bottom:16px}
.card>h3{margin:0 0 8px;font-size:17px;font-weight:700}
.card p{margin:9px 0}
.lead{font-size:15px;color:var(--ink2)}
b{color:var(--ink)}
ul.tight{margin:8px 0 0;padding-left:20px;font-size:14.2px;color:var(--ink2)}
ul.tight li{margin:4px 0}
.wide{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:16px;margin:16px 0}
.kb{background:#fff;border:1px solid var(--line);border-left:4px solid var(--brand);border-radius:12px;padding:18px 20px;
  box-shadow:var(--shadow);text-decoration:none;color:inherit;display:block;transition:transform .12s ease,box-shadow .12s ease}
.kb:hover{transform:translateY(-2px);box-shadow:0 12px 28px rgba(14,43,32,.14)}
.kb .kh{display:flex;align-items:center;gap:9px;margin-bottom:6px}
.kb .kno{font-size:11px;font-weight:800;letter-spacing:.6px;color:#fff;background:var(--brand);border-radius:6px;padding:2px 7px}
.kb h3{margin:0;font-size:16.5px;font-weight:800}
.kb p{margin:0;font-size:13.4px;color:var(--ink2)}
.kb .km{display:inline-block;margin-top:9px;font-size:11.5px;color:var(--ink3);background:#f2f6f3;border:1px solid var(--line);padding:2px 9px;border-radius:99px}
.chnav{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 4px}
.chnav a{font-size:12.5px;font-weight:700;text-decoration:none;color:#12402e;background:var(--brand-soft);
  border:1px solid var(--brand-line);border-radius:99px;padding:5px 12px}
.chnav a:hover{background:#dcefe3}
.cgrp{margin:22px 0 4px}
.cgh{display:flex;align-items:baseline;gap:10px;margin:0 0 10px;padding-left:10px;border-left:4px solid var(--brand)}
.cgh h4{margin:0;font-size:16px;font-weight:800}
.cgh em{font-style:normal;font-size:12.5px;color:var(--ink3)}
.les{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
a.l{display:block;background:#fff;border:1px solid var(--line);border-radius:11px;padding:13px 15px;
  text-decoration:none;color:inherit;box-shadow:0 1px 2px rgba(14,43,32,.04);transition:transform .1s ease,box-shadow .1s ease,border-color .1s ease}
a.l:hover{transform:translateY(-2px);border-color:var(--brand-line);box-shadow:0 10px 22px rgba(14,43,32,.12)}
a.l .lc{display:inline-block;min-width:34px;text-align:center;font-size:11.5px;font-weight:800;color:#0d3a29;
  background:var(--brand-soft);border:1px solid var(--brand-line);border-radius:6px;padding:1px 6px;margin-right:7px}
a.l .ln{font-size:14.6px;font-weight:700}
a.l .ls{display:block;margin-top:4px;font-size:12.6px;color:var(--ink2);line-height:1.66}
.lab{display:grid;grid-template-columns:repeat(auto-fit,minmax(430px,1fr));gap:14px;margin:14px 0}
a.lb{display:block;background:#fff;border:1px solid var(--line);border-left:4px solid var(--amber);border-radius:12px;
  padding:16px 18px;text-decoration:none;color:inherit;box-shadow:var(--shadow)}
a.lb:hover{transform:translateY(-2px);box-shadow:0 12px 26px rgba(14,43,32,.13)}
a.lb h4{margin:0 0 5px;font-size:15.5px;font-weight:800}
a.lb p{margin:0;font-size:13.3px;color:var(--ink2)}
a.lb .lm{display:inline-block;margin-top:8px;font-size:11.5px;color:var(--ink3);background:#fdf6e9;border:1px solid var(--amber-line);padding:2px 9px;border-radius:99px}
.note{background:var(--brand-soft);border:1px solid var(--brand-line);border-radius:11px;padding:13px 17px;margin:14px 0;font-size:13.4px;color:#134431}
.note .th{display:block;font-weight:800;font-size:12px;letter-spacing:.5px;margin-bottom:5px}
.tip{background:var(--amber-soft);border:1px solid var(--amber-line);border-radius:11px;padding:13px 17px;margin:14px 0;font-size:13.2px;color:#7a4508;line-height:1.75}
.tip .th{display:block;font-weight:800;font-size:12px;letter-spacing:.5px;margin-bottom:5px;color:#8a4f08}
.tw{overflow-x:auto;margin:14px 0;border:1px solid var(--line);border-radius:12px}
table{border-collapse:collapse;width:100%;font-size:13.6px;background:#fff}
th,td{padding:10px 13px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
th{background:#eff5f1;font-weight:700;color:#123c2c;font-size:12.6px;white-space:nowrap}
tr:last-child td{border-bottom:none}
td code{background:#eef4f0;padding:1px 6px;border-radius:5px;font-size:12.5px;font-family:Consolas,monospace;color:#12402e}
.sister{display:flex;flex-wrap:wrap;align-items:center;gap:12px;background:#fff;border:1px dashed var(--brand-line);border-radius:12px;padding:14px 18px;margin:26px 0 0;font-size:13.6px;color:var(--ink2)}
.sister b{color:var(--brand)}
.sister a{margin-left:auto;font-size:13px;font-weight:800;color:#0e7d99;text-decoration:none;border:1px solid #9fd6e0;background:#f0fbfd;border-radius:8px;padding:6px 13px}
.foot{margin-top:36px;padding-top:20px;border-top:1px solid var(--line);font-size:12.5px;color:var(--ink3);line-height:1.85}
.foot b{color:var(--ink2)}
.wm{position:fixed;right:10px;bottom:8px;font-size:11px;letter-spacing:.3px;font-weight:600;color:#4a5c53;opacity:.5;z-index:120;
  pointer-events:none;user-select:none;background:rgba(255,255,255,.4);padding:2px 8px;border-radius:6px}
@media (max-width:760px){
  .wrap{padding:0 14px 60px}.hero{padding:42px 0 34px}.hero h1{font-size:24px}body{font-size:15px}
  .wide,.lab{grid-template-columns:1fr}.les{grid-template-columns:1fr}
}
@media print{.btn,.wm{display:none!important}body{background:#fff}
  .card,.kb,a.l,a.lb{box-shadow:none}section{page-break-inside:avoid}}
"""

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

A = M["anim"]
KB = M["kb"]
LAB = M["lab"]
C = M["counts"]

kb_html = "".join(
    '<a class="kb" href="%s"><div class="kh"><span class="kno">%s</span><h3>%s</h3></div>'
    '<p>%s</p><span class="km">%s KB · 单文件</span></a>' % (
        q(i["file"]), i["code"], esc(i["name"]), esc(i["sub"]), i["kb"]) for i in KB)

chnav = "".join('<a href="#ch%s">%s · %d 讲</a>' % (c["no"], c["title"], len(c["items"])) for c in A["chapters"])

grp_html = []
for c in A["chapters"]:
    cards = "".join(
        '<a class="l" href="%s"><span class="lc">%s</span><span class="ln">%s</span>'
        '<span class="ls">%s</span></a>' % (q(i["file"]), i["code"], esc(i["name"]), esc(i["sub"])) for i in c["items"])
    grp_html.append(
        '<div class="cgrp" id="ch%s"><div class="cgh"><h4>%s</h4><em>%d 讲 · 逐节对撞原理</em></div>'
        '<div class="les">%s</div></div>' % (c["no"], c["title"], len(c["items"]), cards))
grp_html = "\n".join(grp_html)

nav = A["nav"][0] if A["nav"] else None
nav_btn = ('<a class="btn ghost" href="%s">全册导航（%d 讲索引）</a>' % (q(nav["file"]), C["anim"])) if nav else ""

lab_html = "".join(
    '<a class="lb" href="%s"><h4>%s</h4><p>%s</p><span class="lm">v2.1 · %s KB</span></a>' % (
        q(i["file"]), esc(i["name"]), esc(i["sub"]), i["kb"]) for i in LAB)

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="空间数据库与 WebGIS 教程专题：31 讲 3D 手账原理动画（按教材七章编排）+ 空间数据库知识体系星云树与四视图 V3.1 + 客家迁徙长卷 v2.1 配套实验指导四篇，嘉应学院 GIS 教学线成果，单文件离线可开。">
<title>%(title)s · 嘉应学院 GIS 教学</title>
<style>%(css)s</style>
</head>
<body>
<div class="hero"><div class="wrap">
  <div class="kicker">%(kicker)s</div>
  <h1>%(title)s</h1>
  <p>GEE 与 OGE 两条线讲的是「影像在云上怎么算」，这条线讲「算完的数据落进库里怎么查、怎么设计、怎么发服务」。31 讲 3D 手账动画按教材七章逐节把原理摊开，两份知识体系给出整门课的骨架与四种读法，四份实验指导落在客家迁徙长卷 v2.1 的真库真数据上。</p>
  <div class="hero-meta">
    <span>%(na)d 讲原理动画</span><span>7 章 · 逐节对撞</span>
    <span>%(nk)d 篇知识体系</span><span>%(nl)d 篇实验指导</span>
    <span>%(np)d 个页面</span><span>单文件 · 断网可开</span>
  </div>
  <a class="btn" href="#anim">31 讲动画清单</a>
  %(navbtn)s
</div></div>

<div class="wrap">

<section id="why" class="s1">
  <div class="sec-h"><div class="sec-num">1</div>
    <div><h2>这条线补的是结构，不是算子</h2><p class="sub">云上算完，数据还得有地方住、有规矩查</p></div></div>
  <div class="card">
    <p class="lead">遥感教学线（GeoScene / GEE / OGE）练的是「同一幅影像用不同平台算出同一个指数」；空间数据库这条线练的是另一件事——<b>把算出来的东西组织成可查询、可维护、可发布的数据资产</b>。前者考算子，后者考结构：表怎么设计、索引怎么建、查询走不走空间索引、服务怎么切图层。</p>
    <ul class="tight">
      <li><b>动画负责把「差别」演出来。</b>每条原理都用两个方案并排跑：<code>2.4</code> 共享节点 vs 坐标重合、<code>2.10</code> 全表扫 vs R 树、<code>5.1</code> 三种 SQL 写法对撞「快 vs 对」、<code>7.2</code> 刚性 Schema vs 延迟绑定。看的是差在哪个环节，不是听定义。</li>
      <li><b>知识体系负责给地图。</b>星云树按点亮顺序带路，四视图 V3.1 把同一份本体摊成思维导图 / 能力矩阵 / 知识图谱 / 学习路线四种读法，谁先谁后、哪块是支撑关系，一眼能查。</li>
      <li><b>实验指导负责落地。</b>四篇都对着客家迁徙长卷 v2.1 的真库写：史料怎么折成字段、编码怎么定、空间表怎么建、WebGIS 怎么取数出图。不是玩具库上的示例。</li>
    </ul>
  </div>
</section>

<section id="kb" class="s2">
  <div class="sec-h"><div class="sec-num">2</div>
    <div><h2>知识体系 · %(nk)d 篇</h2><p class="sub">一份本体，两种读法：按顺序走 / 按维度看</p></div></div>
  <div class="wide">%(kb)s</div>
  <div class="note"><span class="th">怎么配合用</span>开课前用星云树定讲授顺序（点亮到哪个节点算这一讲通了）；做课程大纲、申报材料、复习提纲时用四视图，能力矩阵那页直接对应到考核点。两篇都是单文件，投影、断网、发给学生都能开。</div>
</section>

<section id="anim" class="s3">
  <div class="sec-h"><div class="sec-num">3</div>
    <div><h2>3D 手账原理动画 · %(na)d 讲</h2><p class="sub">按教材七章编排，每讲一个原理、一组对撞</p></div></div>
  <div class="chnav">%(chnav)s</div>
  %(grp)s
  <div class="tip"><span class="th">讲次不是连号</span>教材里 <code>2.3</code>、<code>5.2</code>、<code>5.3</code>、<code>6.3</code>、<code>7.1</code>、<code>7.3</code> 六节未出动画，全册导航页把它们标为 C 级静态卡（无需动画即可讲清）。要补的话，把新页放进 <code>anim/</code>、在 <code>manifest.json</code> 加一行、重跑 <code>build.py</code> 即可，章节归属按节号自动归位。</div>
</section>

<section id="lab" class="s4">
  <div class="sec-h"><div class="sec-num">4</div>
    <div><h2>实验指导 · %(nl)d 篇</h2><p class="sub">v2.1 · 对齐客家迁徙长卷成果包</p></div></div>
  <div class="lab">%(lab)s</div>
  <div class="note"><span class="th">总册与学生指导的分工</span>总册给教师备课用：全流程步骤、环境清单、验收口径、常见错误截图；两本学生指导按课时拆成可自己照着做的步骤，参数与自查表齐全；属性数据那篇单独把「史料 → 表结构」这段讲透，是这门课最容易翻车的地方。</div>
</section>

<section id="scope" class="s5">
  <div class="sec-h"><div class="sec-num">5</div>
    <div><h2>口径与边界</h2><p class="sub">数字怎么来的、依赖在哪、什么没做</p></div></div>
  <div class="tw"><table>
    <tr><th>项</th><th>口径</th></tr>
    <tr><td>页面数</td><td>%(np)d 页 = 31 讲动画 + 1 页全册导航 + 2 篇知识体系 + 4 篇实验指导</td></tr>
    <tr><td>素材版本</td><td>动画：2026-12-07 全册 3D 手账版（旧版 40 页平铺样章未入库）；知识体系：2026-12-20 星云树 + 四视图 V3.1；实验指导：v2.1（2026-12-16）</td></tr>
    <tr><td>动画依赖</td><td>31 讲均用 Tailwind 浏览器运行时，已本地化为 <code>assets/tailwind-3.4.17.js</code>（407 KB，全库共一份），断网可开；<code>2.12</code>、<code>3.4</code> 两页另引 Google 字体，断网回落系统字体，动画逻辑不受影响</td></tr>
    <tr><td>另三类依赖</td><td>知识体系 2 篇、实验指导 4 篇零外部资源；实验指导正文里的 geojson.io、MapLibre、Docker 文档是超链接，不是加载项</td></tr>
    <tr><td>未做的</td><td>六节跳号未补动画；实验指导四篇未做统一封皮与目录页；课程总纲（学时分配、考核权重）不在本库</td></tr>
  </table></div>
</section>

<div class="sister"><b>姊妹库</b> · 同一课程群的另外三条线：GeoScene Pro 基础实验（jyedu-gis-tutorial）、GEE 专题（gee-tutorial）、OGE 开放地球引擎（oge-tutorial）<br>
  <b>原理总纲</b> · GIS 原理及应用（gis-principles-tutorial，24 讲手账动画 + 知识体系 + 笔记与实验）
  <a href="https://mzatun.github.io/gis-principles-tutorial/" target="_blank" rel="noopener" style="margin-left:0">打开 GIS 原理及应用 ↗</a>
  <a href="https://mzatun.github.io/#dualshi">回主页专题版块</a></div>

<div class="foot">
  <b>嘉应学院 · 地理信息科学 · 钟广锐</b>｜空间数据库与 WebGIS 教程专题｜更新 %(updated)s<br>
  本页由 <code>manifest.json</code> + <code>build.py</code> 生成，改清单后重跑即可，勿直接手改 index.html。<br>
  动画 31 讲、知识体系 2 篇、实验指导 4 篇，全部单文件 HTML；引用请注明来源。
</div>
</div>
<div class="wm">嘉应学院 GIS · 空间数据库与 WebGIS 专题</div>
</body>
</html>
"""

out = HTML % {
    "title": M["title"], "kicker": M["kicker"], "css": CSS, "updated": M["updated"],
    "na": C["anim"], "nk": C["kb"], "nl": C["lab"], "np": C["anim"] + C["kb"] + C["lab"] + 1,
    "kb": kb_html, "chnav": chnav, "grp": grp_html, "lab": lab_html, "navbtn": nav_btn,
}
io.open(os.path.join(HERE, "index.html"), "w", encoding="utf-8", newline="\n").write(out)
print("index.html", len(out.encode("utf-8")), "bytes")
