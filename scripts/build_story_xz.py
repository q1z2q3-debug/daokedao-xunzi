# -*- coding: utf-8 -*-
"""故事图 v2 生成器：导读四格 + 分幕（场景/对白/后果/史源）+ 一线 + 余波 + 读法。
用法：python3 scripts/build_story_xz.py            # 生成 DATA 里全部
      python3 scripts/build_story_xz.py xz012a     # 只生成一张
"""
import os, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """html,body{margin:0;padding:0;background:#F7F4EE;color:#3A322A;
 font-family:"Noto Serif SC","Songti SC","Source Han Serif SC",serif;-webkit-font-smoothing:antialiased}
.page{max-width:880px;margin:0 auto;padding:42px 40px 52px;box-sizing:border-box}
.head{border-bottom:1px solid #DCD5C8;padding-bottom:16px}
.kicker{font-size:11.5px;letter-spacing:.26em;color:#9A4B2A}
h1{font-size:27px;margin:10px 0 6px;letter-spacing:.06em;font-weight:600}
.sub{font-size:13px;color:#7C6D5C;letter-spacing:.04em;line-height:1.7}
.meta{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#E4DCCD;border:1px solid #E4DCCD;margin:20px 0 26px}
.meta div{background:#FBF8F1;padding:11px 13px}
.meta b{display:block;font-size:10.5px;letter-spacing:.2em;color:#9A4B2A;font-weight:500;margin-bottom:5px}
.meta span{font-size:12.5px;color:#3A322A;line-height:1.6}
.act{position:relative;border:1px solid #E2D9C8;background:#FBF8F1;padding:20px 22px 18px;margin:0 0 18px}
.act:before{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:#C9BFAC}
.act-hd{display:flex;align-items:baseline;gap:12px;border-bottom:1px dashed #E2D9C8;padding-bottom:10px;margin-bottom:12px}
.no{font-size:11px;letter-spacing:.16em;color:#9A4B2A;border:1px solid #D9B39C;padding:2px 7px;white-space:nowrap}
.act-hd h2{font-size:15.5px;margin:0;letter-spacing:.04em;font-weight:600;flex:1}
.when{font-size:11.5px;color:#8A7E6D;letter-spacing:.04em;white-space:nowrap}
.scene p{font-size:15px;line-height:1.98;margin:0 0 9px;text-align:justify;text-justify:inter-ideograph}
.dlg{margin:12px 0 4px;padding:0 0 0 14px;border-left:2px solid #C9BFAC}
.dlg .who{display:block;font-size:11.5px;letter-spacing:.1em;color:#9A4B2A;margin-bottom:3px}
.dlg .say{font-size:14.5px;line-height:1.85;color:#41382F;display:block}
.act.has-dlg .dlg{border-left-color:#D9B39C}
.step{margin:12px 0 4px;border:1px solid #E4DCCD;background:#F7F2E8}
.step div{padding:9px 13px;border-bottom:1px solid #EDE6DA;font-size:13.5px;line-height:1.8;color:#4A4038}
.step div:last-child{border-bottom:none}
.step em{font-style:normal;color:#9A4B2A;margin-right:10px;letter-spacing:.08em}
.effect{margin:14px 0 0;padding:9px 13px;background:#F2ECE0;font-size:13px;line-height:1.8;color:#5A4C3D}
.effect b{color:#9A4B2A;font-weight:600;letter-spacing:.08em;margin-right:8px}
.src{margin:11px 0 0;font-size:12px;line-height:1.8;color:#8A7E6D}
.src b{color:#6B6155;font-weight:600;letter-spacing:.08em;margin-right:8px}
.tl{margin:30px 0 26px;padding:0 6px}
.tl-h{font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:14px}
.tl-track{position:relative;display:flex;justify-content:space-between;padding-top:14px}
.tl-track:before{content:"";position:absolute;left:4%;right:4%;top:5px;height:1px;background:#DCD5C8}
.tl-item{position:relative;flex:1;text-align:center;padding:0 4px}
.tl-item:before{content:"";position:absolute;top:-12px;left:50%;transform:translateX(-50%);width:7px;height:7px;border-radius:50%;background:#9A4B2A}
.tl-item em{display:block;font-style:normal;font-size:11px;color:#9A4B2A;letter-spacing:.06em;margin-bottom:4px}
.tl-item span{font-size:12px;line-height:1.65;color:#5A4C3D}
.after{border-top:1px solid #DCD5C8;border-bottom:1px solid #DCD5C8;padding:16px 0;margin:0 0 22px}
.after b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:8px;font-weight:600}
.after p{font-size:14.5px;line-height:1.95;margin:0;text-align:justify}
.howto{background:#FBF8F1;border:1px solid #E2D9C8;padding:16px 20px}
.howto b{display:block;font-size:11.5px;letter-spacing:.2em;color:#9A4B2A;margin-bottom:9px;font-weight:600}
.howto ol{margin:0;padding-left:18px}
.howto li{font-size:13.5px;line-height:1.9;color:#4A4038;margin-bottom:5px}
.foot{margin-top:24px;font-size:11.5px;color:#8A7E6D;letter-spacing:.06em;line-height:1.8}
@media (max-width:640px){.page{padding:26px 20px 36px}.meta{grid-template-columns:repeat(2,1fr)}h1{font-size:22px}.tl-track{flex-direction:column;gap:18px;padding-top:0}.tl-track:before{display:none}.tl-item:before{display:none}.tl-item{text-align:left}}"""

DOC = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>图一 · 故事图 · %(title)s</title>
<style>
%(css)s
</style>
</head>
<body>
<div class="page">
  <div class="head">
    <div class="kicker">图一 · %(kind)s　XUNZI</div>
    <h1>%(title)s</h1>
    <div class="sub">%(sub)s</div>
  </div>
%(meta)s
%(acts)s
%(tl)s
<div class="after"><b>余波</b><p>%(after)s</p></div>
<div class="howto"><b>读法</b><ol>%(howto)s</ol></div>
  <div class="foot">%(foot)s</div>
</div>
</body>
</html>
"""


def story(cid, title, sub, meta, acts, tl, after, howto, foot, kind="故事图", tlhead="一线 · 本年前后"):
    m = "".join('<div><b>%s</b><span>%s</span></div>' % (k, v) for k, v in meta)
    a_html = []
    for i, a in enumerate(acts, 1):
        cls = "act has-dlg" if a.get("dlg") else "act"
        parts = ['<div class="%s">' % cls,
                 '  <div class="act-hd"><span class="no">%02d</span><h2>%s</h2><span class="when">%s</span></div>'
                 % (i, a["h"], a.get("when", ""))]
        parts.append('  <div class="scene">')
        for p in a.get("ps", []):
            parts.append("    <p>%s</p>" % p)
        if a.get("steps"):
            parts.append('    <div class="step">')
            for k, v in a["steps"]:
                parts.append('      <div><em>%s</em>%s</div>' % (k, v))
            parts.append('    </div>')
        for who, say in a.get("dlg", []):
            parts.append('    <div class="dlg"><span class="who">%s</span><span class="say">「%s」</span></div>' % (who, say))
        parts.append("  </div>")
        if a.get("effect"):
            parts.append('  <div class="effect"><b>后果</b>%s</div>' % a["effect"])
        if a.get("src"):
            parts.append('  <div class="src"><b>史源</b>%s</div>' % a["src"])
        parts.append("</div>")
        a_html.append("\n".join(parts))

    t = "".join('<div class="tl-item"><em>%s</em><span>%s</span></div>' % (k, v) for k, v in tl)
    tl_html = ('<div class="tl"><div class="tl-h">%s</div><div class="tl-track">%s</div></div>' % (tlhead, t)) if tl else ""
    h = "".join("<li>%s</li>" % x for x in howto)

    doc = DOC % dict(kind=kind, title=title, css=CSS, sub=sub, meta='<div class="meta">%s</div>' % m,
                     acts="\n".join(a_html), tl=tl_html, after=after, howto=h, foot=foot)
    open(os.path.join(ROOT, "assets/story/%s.html" % cid), "w", encoding="utf-8").write(doc)
    return len(doc)


DATA = {}


DATA["xz001a"] = dict(
    title="劝学 · 学不可以已",
    sub="XZ001　卷一 劝学修身　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（格言体，多譬，无「子曰」）"), ("段", "四段"), ("表", "由 · 效 · 积 · 的"),
          ("底本", "王先谦《荀子集解》")],
    acts=[
        dict(h="学之由：青出于蓝", when="物之四喻",
             ps=["青取之于蓝而青于蓝，冰水为之而寒于水。",
                 "木直中绳，輮以为轮，其曲中规；虽有槁暴，不复挺者，輮使之然也。",
                 "故木受绳则直，金就砺则利——学能改物，故能改人。"],
             dlg=[("荀子", "君子曰：学不可以已。")],
             effect="<b>由</b>学之质在「改」：輮过之木，回不去；学过的了人，也回不去。",
             src="《荀子·劝学》首段"),
        dict(h="学之效：善假于物", when="身心之喻",
             ps=["终日而思，不如须臾之学；跂而望，不如登高之博见。",
                 "登高而招，臂非加长而见者远；顺风而呼，声非加疾而闻者彰。",
                 "假舆马者非利足而致千里，假舟楫者非能水而绝江河。"],
             dlg=[("荀子", "君子生非异也，善假于物也。")],
             effect="<b>效</b>不靠天赋靠所借：不是不够聪明，是不够会借。",
             src="《荀子·劝学》第二段"),
        dict(h="学之积：功在不舍", when="积与舍",
             ps=["积土成山，风雨兴焉；积水成渊，蛟龙生焉；积善成德，神明自得。",
                 "不积跬步，无以至千里；不积小流，无以成江海。",
                 "骐骥一跃不能十步，驽马十驾功在不舍；锲而舍之朽木不折，锲而不舍金石可镂。"],
             dlg=[("荀子", "功在不舍。")],
             effect="<b>积</b>力不足恃，时可恃——不舍是最便宜的投入。",
             src="《荀子·劝学》第三段"),
        dict(h="学之的：莫便乎近其人", when="归其人",
             ps=["礼乐法而不说，诗书故而不切，春秋约而不速。",
                 "三经各有其偏：一主法度，一主故事，一主简略。",
                 "方其人之习君子之说，则尊以遍矣，周于世矣。"],
             dlg=[("荀子", "学莫便乎近其人。")],
             effect="<b>的</b>书传其文，人传其活；文可抄，活不可抄。",
             src="《荀子·劝学》末段"),
        dict(h="三字之全", when="改·假·积",
             ps=["改者，学之质：变而不可复。",
                 "假者，学之术：不靠天生，靠所借。",
                 "积者，学之时：不靠一跃，靠不舍。"],
             dlg=[("本书", "三字既立，学之全在此；而其终归『近其人』。")],
             effect="<b>全</b>由物→由身→由积→由人：一条上升之线。",
             src="本书按语"),
        dict(h="不可逆之辨", when="反证",
             ps=["若学可已，则輮过之木可复直。",
                 "而木已輮，不可复直——故学不可已。",
                 "停学之人，也回不到学着的样；两不可逆，正是『不可以已』之实。"],
             dlg=[("本书", "学不可逆，故不可停。")],
             effect="<b>逆</b>此辨为全篇之根：不可已，非劝语，是事实。",
             src="本书按语"),
    ],
    tl=[("由", "青出于蓝"), ("效", "善假于物"), ("积", "功在不舍"),
        ("的", "近其人"), ("全", "改·假·积"), ("逆", "不可已之实")],
    tlhead="一线 · 四段与一辨",
    after="《劝学》不劝人「苦读」，只讲三件实事：学能改人且改而不可复；成事靠借不靠天生；远路靠不停不靠一跃。末段把学归到「近其人」——书传其文，人传其活。",
    howto=["先读「学之由」：輮木为轮，回不去。",
           "二读「学之效」：君子生非异，善假于物。",
           "三读「学之积」：驽马十驾，功在不舍。",
           "四读「学之的」：学莫便乎近其人。",
           "五读末辨：不可已非劝语，是事实。"],
    foot="本书按：本篇为荀书之首，学界于其亲笔无异说；「君子生非异」之「生」一本作「性」，二字古通，本书取「生」读为「性」而标异文；末段论三经之失，或疑后人所益，本书判为「结」非「伪」——法毕而归，正是荀子文法。　润泽说 道可道之荀子 · XZ001",
    kind="论式图",
)

DATA["xz002a"] = dict(
    title="修身 · 见善自存，见不善自省",
    sub="XZ002　卷一 劝学修身　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（格言体，多对句）"), ("段", "四层"), ("表", "貌 · 择人 · 主 · 度"),
          ("底本", "王先谦《荀子集解》")],
    acts=[
        dict(h="一貌：见善见不善", when="修之始",
             ps=["见善，修然必以自存也；见不善，愀然必以自省也。",
                 "善在身，介然必以自好；不善在身，灾然必以自恶。",
                 "修身之始不在行，在貌：敬则受，惧则改。"],
             dlg=[("荀子", "见善，修然必以自存也；见不善，愀然必以自省也。")],
             effect="<b>貌</b>不敬者不受，不惧者不改——貌为学之门。",
             src="《荀子·修身》首段"),
        dict(h="二择：师友贼", when="择人之界",
             ps=["非我而当者，吾师也；是我而当者，吾友也；谄谀我者，吾贼也。",
                 "判据只一个『当』字：合于实，不在顺逆。",
                 "顺我之言最便宜，也最贵——其价是日日积非。"],
             dlg=[("荀子", "故君子隆师而亲友，以致恶其贼。")],
             effect="<b>择</b>人之进退，半在所处；谄谀日进，则师友日远。",
             src="《荀子·修身》第二段"),
        dict(h="三主：役物", when="与物之界",
             ps=["志意修则骄富贵，道义重则轻王公，内省而外物轻矣。",
                 "传曰：君子役物，小人役于物。",
                 "不是外物轻，是我有所重；有所重，则外物自轻。"],
             dlg=[("荀子", "君子役物，小人役于物。")],
             effect="<b>主</b>内有所重，外物乃轻——此修身之主权。",
             src="《荀子·修身》（引传）"),
        dict(h="四度：取舍与喜怒", when="与情之界",
             ps=["身劳而心安，为之；利少而义多，为之。",
                 "君子贫穷而志广，富贵而体恭，安燕而血气不惰，劳倦而容貌不枯。",
                 "怒不过夺，喜不过予。"],
             dlg=[("荀子", "怒不过夺，喜不过予。")],
             effect="<b>度</b>喜则滥予、怒则滥夺；一失度则赏罚不信，令不行。",
             src="《荀子·修身》第三、四段"),
        dict(h="四界与一底", when="归于礼",
             ps=["与人之界（见善见不善）、择人之界（师友贼）。",
                 "与物之界（役物）、与情之界（喜怒有度）。",
                 "四界既立，修身有形；而其底归于礼：人无礼则不生。"],
             dlg=[("荀子", "人无礼则不生，事无礼则不成，国家无礼则不宁。")],
             effect="<b>底</b>修身不是修一个孤立的我，是修一个有界的我。",
             src="《荀子·修身》末段"),
        dict(h="反证：不可无度", when="自难",
             ps=["若以顺我者为忠，则谄谀日进，师友日远。",
                 "若外物可决定人，则富贵者必骄、贫贱者必屈。",
                 "而君子贫穷志广、富贵体恭——故外物不能决定。"],
             dlg=[("本书", "对外人易修，对己之喜怒难修；难处正是功夫处。")],
             effect="<b>逆</b>三反证皆立，则四界为实，非虚语。",
             src="本书按语"),
    ],
    tl=[("貌", "见善自存"), ("择", "师友贼"), ("主", "役物"),
        ("度", "喜怒有节"), ("底", "归于礼"), ("逆", "无度之辨")],
    tlhead="一线 · 四界与一底",
    after="《修身》讲的是「有界的我」：见善要存、见不善要省；顺我者未必是友，逆我者未必是敌；内有所重则外物自轻；喜怒有度则赏罚可信。四界既立，末归一句：人无礼则不生。",
    howto=["先读「一貌」：敬则受，惧则改。",
           "二读「师友贼」：判据只一个『当』字。",
           "三读「役物」：内有所重，外物自轻。",
           "四读「度」：喜不过予，怒不过夺。",
           "五读四界归礼与三反证。"],
    foot="本书按：本篇为荀子亲笔，学界无异说；『君子役物，小人役于物』原文有『传曰』二字，本书判为引传，不据为荀子自创；『事乱君而通，必穷而……』下有阙文，标阙不补；『人无礼则不生』三句与《礼论》《劝学》近语重出，本书判为荀子自重其语，非后人附益。　润泽说 道可道之荀子 · XZ002",
    kind="论式图",
)

DATA["xz003a"] = dict(
    title="不苟 · 唯其当之为贵",
    sub="XZ003　卷一 劝学修身　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（格言体，以「当」为尺）"), ("段", "四层"), ("表", "当 · 容 · 境 · 伪"),
          ("底本", "王先谦《荀子集解》")],
    acts=[
        dict(h="一尺：三不贵一贵", when="以当为尺",
             ps=["行不贵苟难，说不贵苟察，名不贵苟传，唯其当之为贵。",
                 "苟者，但求其然，不问其当。",
                 "难是成本，当是价值；成本高而价值低，则为浪费。"],
             dlg=[("荀子", "唯其当之为贵。")],
             effect="<b>尺</b>一字立全篇：该不该，比难不难更重。",
             src="《荀子·不苟》首段"),
        dict(h="二容：八对皆有度", when="度之于身",
             ps=["宽而不僈，廉而不刿，辩而不争，察而不激。",
                 "寡立而不胜，坚强而不暴，柔从而不流，恭敬谨慎而容。",
                 "每一对，皆一守一度；有守无度，则宽为纵、廉为苛。"],
             dlg=[("荀子", "君子宽而不僈，廉而不刿。")],
             effect="<b>度</b>每一德皆有其过；过不是另一德，是同一德之失度。",
             src="《荀子·不苟》第二段"),
        dict(h="三境：两进两废", when="度之于境",
             ps=["君子大心则天而道，小心则畏义而节；知则明通而类，愚则端悫而法。",
                 "见由则恭而止，见闭则敬而齐；喜则和而理，忧则静而理；通则文而明，穷则约而详。",
                 "小人则反是：见由则兑而倨，见闭则怨而险；通则骄而偏，穷则弃而偃。"],
             dlg=[("荀子", "君子两进，小人两废。")],
             effect="<b>境</b>境不能移人，只能显人：顺境人人皆君子，逆境才见真样。",
             src="《荀子·不苟》（引传）"),
        dict(h="四戒：盗名", when="度之失为伪",
             ps=["富贵者则类傲之，贫贱者则求柔之。",
                 "是非仁人之情也，是奸人将以盗名于晻世者也。",
                 "盗名者不止盗一名，还盗了众人对名的信——险莫大焉。"],
             dlg=[("荀子", "险莫大焉。")],
             effect="<b>伪</b>苟难、苟察、苟传，其终皆归于盗名。",
             src="《荀子·不苟》末段"),
        dict(h="四层放大", when="自一字而万象",
             ps=["第一层一字：当，为尺度。",
                 "第二层八对：用于身；第三层十四对：用于境。",
                 "第四层一戒：尺度失则为伪。"],
             dlg=[("本书", "当立则容正，容正则两进，两进则名不盗。")],
             effect="<b>放</b>自一字而万象，自万象而一戒——结构极整。",
             src="本书按语"),
        dict(h="反证：难非贵", when="自难",
             ps=["若难即贵，则尾生抱柱当为圣，而其实不合于义。",
                 "若境能移人，则同境者必同；而同境而异，故境只显人。",
                 "二反证立，则『当』为实尺，非虚语。"],
             dlg=[("本书", "看一个人，要看他在得不到的时候的样子。")],
             effect="<b>逆</b>反证既立，则八对与十四对皆有所本。",
             src="本书按语"),
    ],
    tl=[("尺", "唯其当之为贵"), ("容", "八对皆有度"), ("境", "两进两废"),
        ("伪", "盗名之险"), ("放", "一层至四层"), ("逆", "难非贵之辨")],
    tlhead="一线 · 一字至四层",
    after="《不苟》只立一把尺：当。八对言「容」——每一德都有其过；十四对言「境」——境不移人只显人；末以「盗名」为戒——苟难苟察苟传，终归于伪。今日之病多不在「不够难」，在「不够当」。",
    howto=["先读一尺：该不该比难不难重。",
           "二读八对：宽而不僈，廉而不刿。",
           "三读十四对：逆境才见真样。",
           "四读盗名：对上谄、对下傲，同一副算。",
           "五读四层放大与二反证。"],
    foot="本书按：本篇为荀子亲笔，八对十四对之排比为荀子独有文法；『君子两进，小人两废』原文有『传曰』，判为引传；尾生抱柱之例本篇未明言，注中标『传说』不入正文；『田仲、史鰌不如盗』评甚苛，本书判为荀子之苛而非后人附加——严与苛乃同一尺度之两面。　润泽说 道可道之荀子 · XZ003",
    kind="论式图",
)

DATA["xz004a"] = dict(
    title="荣辱 · 先义后利者荣",
    sub="XZ004　卷一 劝学修身　论说体｜非史事，为篇内论证之结构",
    meta=[("体", "论说（判体，以先后定荣辱）"), ("段", "四层"), ("表", "言 · 序 · 三荣三辱 · 同材异道"),
          ("底本", "王先谦《荀子集解》")],
    acts=[
        dict(h="一层：言之荣辱", when="荣辱之先",
             ps=["与人善言，暖于布帛；伤人之言，深于矛戟。",
                 "憍泄者，人之殃也；恭俭者，偋五兵也。",
                 "不是刀枪不入，是不招刀枪——礼是最好的防身。"],
             dlg=[("荀子", "善言暖于布帛，恶言深于矛戟。")],
             effect="<b>言</b>荣辱之感，最先来自言；先学不伤人，再学暖人。",
             src="《荀子·荣辱》首段"),
        dict(h="二层：义利之先后", when="一个次序定荣辱",
             ps=["先义而后利者荣，先利而后义者辱。",
                 "荣者常通，辱者常穷；通者常制人，穷者常制于人。",
                 "荣辱不在得利与否，在义利之先后。"],
             dlg=[("荀子", "先义而后利者荣。")],
             effect="<b>序</b>结果可偶然，次序不可偶然：一时得利可，一世乱序不可。",
             src="《荀子·荣辱》第二段"),
        dict(h="三层：三荣三辱", when="剥去势与苟",
             ps=["有义荣，有势荣，有苟荣；有义辱，有势辱，有苟辱。",
                 "志意修、德行厚、知虑明，荣之由中出者也，是为义荣。",
                 "爵列尊、贡禄厚、形势胜，荣之从外至者也，是为势荣。"],
             dlg=[("荀子", "荣之由中出者也，夫是之谓义荣。")],
             effect="<b>剥</b>势荣是借来的会还，义荣是自有的不会失。",
             src="《荀子·荣辱》第三段"),
        dict(h="四层：同材异道", when="荣辱之权还给人",
             ps=["材性知能，君子小人一也。",
                 "好荣恶辱，好利恶害，是君子小人之所同也。",
                 "若其所以求之之道则异矣。"],
             dlg=[("荀子", "材性知能，君子小人一也。")],
             effect="<b>同</b>不是你不能，是你的道还没换——此句最鼓人。",
             src="《荀子·荣辱》末段"),
        dict(h="剥三层", when="自外而内",
             ps=["第一层剥去势：爵禄形势，外至也。",
                 "第二层剥去苟：偷生得之，不当也。",
                 "第三层留下义：由中出也。"],
             dlg=[("本书", "三层剥尽，只剩一句：先义后利。")],
             effect="<b>尽</b>结构是一个「剥」：剥到只剩内在次序。",
             src="本书按语"),
        dict(h="反证：势不足判人", when="自势",
             ps=["若势荣即荣，则失势必辱；而失势者未必辱。",
                 "若小人天生不足，则其为小人无责；而荀子谓其可为君子。",
                 "二反证立，则责在道不在材。"],
             dlg=[("本书", "别人不给你位子，不叫辱。")],
             effect="<b>证</b>反证既立，三荣三辱各归其位。",
             src="本书按语"),
    ],
    tl=[("言", "善言暖于布帛"), ("序", "先义后利者荣"), ("剥", "三荣三辱"),
        ("同", "材性知能一也"), ("尽", "剥到只剩义"), ("证", "势不足判人")],
    tlhead="一线 · 自外而内",
    after="《荣辱》只立一个次序：先义后利。势荣势辱从外来，会还；义荣义辱由中出，不失。末以「材性知能一也」把荣辱之权还给每个人——不是不能，是道不同。",
    howto=["先读言：善言暖于布帛，恶言深于矛戟。",
           "二读序：先义后利者荣。",
           "三读三荣三辱：剥去势与苟。",
           "四读同材异道：你与君子同材。",
           "五读剥三层与二反证。"],
    foot="本书按：本篇为荀子亲笔，三荣三辱之分与《性恶》『涂之人可以为禹』相通；『仁者之好告人也，其言也讱』一句文气属《非相》，判为错简，不入本篇正文；『群居而无分则争』一段判为荀子自引其礼论之纲，非伪。　润泽说 道可道之荀子 · XZ004",
    kind="论式图",
)

DATA["xz005a"] = dict(
    title="非相 · 相形不如论心",
    sub="XZ005　卷一 劝学修身　论说体（破体）｜非史事，为篇内论证之结构",
    meta=[("体", "论说（先破后立）"), ("段", "四层"), ("表", "破相 · 三不如 · 史证 · 文质"),
          ("底本", "王先谦《荀子集解》")],
    acts=[
        dict(h="一层：破相", when="相人无据",
             ps=["相人，古之人无有也，学者不道也。",
                 "姑布子卿、唐举，相人形状颜色而知吉凶，世俗称之。",
                 "古人无有，学者不道——荀子一开口就把这门术请出学门。"],
             dlg=[("荀子", "相人，古之人无有也。")],
             effect="<b>破</b>先倒掉最外的形，再立三层。",
             src="《荀子·非相》首段"),
        dict(h="二层：三不如", when="一层深一层",
             ps=["相形不如论心，论心不如择术。",
                 "形不胜心，心不胜术。",
                 "术正而心顺之，则形相虽恶而心术善，无害为君子也。"],
             dlg=[("荀子", "形不胜心，心不胜术。")],
             effect="<b>深</b>形是看外，心是看内，术是看内之所由。",
             src="《荀子·非相》第二段"),
        dict(h="三层：史证", when="以史倒之",
             ps=["桀纣长巨姣美，天下之杰也，然而身死国亡，为天下大僇。",
                 "徐偃王目可瞻马，仲尼面如蒙倛，周公身如断菑，皋陶色如削瓜。",
                 "禹跳，汤偏，尧舜参牟子——形恶而德圣。"],
             dlg=[("荀子", "长短大小善恶形相，非吉凶也。")],
             effect="<b>证</b>形恶不碍德全，形美不救德亡。",
             src="《荀子·非相》第三段"),
        dict(h="四层：文质", when="自相推于言",
             ps=["凡言而非也者，是以文乱质。",
                 "文过则掩质，如形过则掩心。",
                 "文是质之衣，不是质之代。"],
             dlg=[("荀子", "以文乱质。")],
             effect="<b>推</b>非相之法可推于一切以表判里之术。",
             src="《荀子·非相》末段"),
        dict(h="倒与立", when="结构",
             ps=["先倒最外的形：相人无据。",
                 "再立三层：形 < 心 < 术。",
                 "再以史倒之，末以文质立之。"],
             dlg=[("本书", "看人如此，看文亦如此。")],
             effect="<b>整</b>非相不止非相，其法可推于一切。",
             src="本书按语"),
        dict(h="反证：形不定人", when="自形",
             ps=["若形定吉凶，则桀纣当吉而其亡忽焉，禹汤当凶而其圣久焉。",
                 "若心善即可，则世有心善而行谬者，其术不正也。",
                 "二反证立，则术为心之轨。"],
             dlg=[("本书", "不是你的形决定你，是你的术决定你。")],
             effect="<b>证</b>反证既立，三不如确为递进。",
             src="本书按语"),
    ],
    tl=[("破", "相人古无有"), ("深", "形不勝心心不勝術"), ("證", "桀纣美而亡"),
        ("推", "以文乱质"), ("整", "倒与立"), ("證", "形不定人")],
    tlhead="一线 · 先破后立",
    after="《非相》先倒掉最外的形，再立三层：相形不如论心，论心不如择术。桀纣长巨姣美而亡忽焉，禹跳汤偏而圣——形非吉凶。末以「以文乱质」推于言：看人如此，看文亦如此。",
    howto=["先读破相：相人古无有，学者不道。",
           "二读三不如：形 < 心 < 术。",
           "三读史证：桀纣美而亡，禹汤残而圣。",
           "四读文质：文是质之衣，不是质之代。",
           "五读倒与立及二反证。"],
    foot="本书按：本篇主体为荀子亲笔，三不如之递进与《劝学》《修身》同一手，文质一段文气稍异或为他篇搀入；『仲尼面如蒙倛』非后人附加，正见荀子非相之彻——不因尊孔而讳其形；『以文乱质』判为本篇末章而非错简，因其自相推于言，同一法之扩。　润泽说 道可道之荀子 · XZ005",
    kind="论式图",
)

DATA["xz006a"] = dict(
    title="非十二子 · 六对一正",
    sub="XZ006　卷二 论士衡人　论说体（判体）｜非史事，为篇内论证之结构",
    meta=[("体", "论说（六对一正，十二次称量）"), ("段", "四层"), ("表", "冒 · 六对 · 一正 · 贱儒"),
          ("底本", "王先谦《荀子集解》")],
    acts=[
        dict(h="总冒：饰邪说文奸言", when="定全篇之眼",
             ps=["假今之世，饰邪说，文奸言，以枭乱天下。",
                 "矞宇嵬琐——诡诈、夸大、险怪、猥碎。",
                 "可怕的不是邪，是邪被『饰』与『文』。"],
             dlg=[("荀子", "使天下混然不知是非治乱之所存者，有人矣。")],
             effect="<b>眼</b>已定：十二子之失，多在持之有故、言之成理。",
             src="《荀子·非十二子》首段"),
        dict(h="六对：十二次称量", when="每对先述后判",
             ps=["它嚣魏牟：纵情性，不足以合文通治。",
                 "陈仲史鰌：忍情性，不足以合大众明大分；墨翟宋钘：上功用大俭约而僈差等。",
                 "慎到田骈：尚法而无法，倜然无所归宿；惠施邓析：玩琦辞，辩而无用。"],
             dlg=[("荀子", "其持之有故，其言之成理，足以欺惑愚众。")],
             effect="<b>秤</b>不骂人，是称量：先认其有分量，再判其不够秤。",
             src="《荀子·非十二子》六对段"),
        dict(h="一正：仲尼子弓", when="全篇之砣",
             ps=["总方略，齐言行，壹统类。",
                 "群天下之英杰而告之以大古，教之以至顺。",
                 "无此一砣，则六对皆为破，不成立。"],
             dlg=[("荀子", "总方略，齐言行，壹统类。")],
             effect="<b>正</b>十一次称量之后，须有一物压得住秤。",
             src="《荀子·非十二子》正段"),
        dict(h="四·贱儒三辨", when="秤用到门内",
             ps=["弟佗其冠，神襢其辞，禹行而舜趋，是子张氏之贱儒也。",
                 "正其衣冠，齐其颜色，嗛然而终日不言，是子夏氏之贱儒也。",
                 "偷儒惮事，无廉耻而耆饮食，是子游氏之贱儒也。"],
             dlg=[("荀子", "是子游氏之贱儒也。")],
             effect="<b>内</b>对外有秤，对内亦有秤——此见其严为公不为私。",
             src="《荀子·非十二子》末段"),
        dict(h="五·结构：一个秤", when="两层判",
             ps=["第一次秤其『持之有故，言之成理』——判其有分量。",
                 "第二次秤其『不足以……』——判其不够秤。",
                 "而『一正』为砣，贱儒为自清。"],
             dlg=[("本书", "不是骂人，是称量。")],
             effect="<b>整</b>结构极整，为全书判学之首出。",
             src="本书按语"),
        dict(h="反证：有理不足以自立", when="自理",
             ps=["若有理即可从，则十二子皆当从；而荀子谓其足以欺惑愚众。",
                 "若判据在其说之美恶，则无标准；而荀子之标准只有一个：能不能合于治。",
                 "二反证立，则统为理之归。"],
             dlg=[("本书", "每句都对，合起来不成一个世界。")],
             effect="<b>证</b>反证既立，十二次称量皆有所据。",
             src="本书按语"),
    ],
    tl=[("冒", "饰邪说文奸言"), ("秤", "六对十二次"), ("正", "仲尼子弓"),
        ("内", "贱儒三辨"), ("整", "一个秤"), ("证", "有理不足以自立")],
    tlhead="一线 · 六对一正",
    after="《非十二子》不是骂人，是称量：每对先认其「持之有故，言之成理」，再判其「不足以合文通治」。六对之后独标仲尼子弓为砣，末以三种贱儒自清门内。其要在八字：有理而不当，比无理更危。",
    howto=["先读总冒：邪被饰与文才可怕。",
           "二读六对：十二次称量。",
           "三读一正：仲尼子弓为砣。",
           "四读贱儒三辨：对内亦有秤。",
           "五读结构两判与二反证。"],
    foot="本书按：本篇主体为荀子亲笔，六对排比与十二次『不足以』其法整而严；『子思孟轲之罪』一段判为亲笔而所非有限——所指者是『案往旧造说谓五行』之学之一偏，非二人之全，故照录全文而分二层读；近年马王堆帛书《五行》篇出土，荀子所非在学之方不在五行之名；『贱儒』三辨非搀入，乃本篇之收。　润泽说 道可道之荀子 · XZ006",
    kind="论式图",
)

DATA["xz007a"] = dict(
    title="仲尼 · 大节与大知",
    sub="XZ007　卷二 论士衡人　论说体（辨体）｜非史事，为篇内论证之结构",
    meta=[("体", "论说（一问一答，两问两答）"), ("段", "四层"), ("表", "羞称 · 三达 · 限 · 人主之危"),
          ("底本", "王先谦《荀子集解》")],
    acts=[
        dict(h="一问：五伯可羞乎", when="列其实",
             ps=["仲尼之门人，五尺之竖子，言羞称乎五伯。",
                 "齐桓杀兄争国，姑姊妹不嫁者七人，般乐奢汰，以齐之分奉之而不足。",
                 "外则诈邾袭莒，并国三十五——其事行险污淫汰。"],
             dlg=[("荀子", "彼诚可羞称也。")],
             effect="<b>罪</b>不虚贬，列罪以证；功过不相抵。",
             src="《荀子·仲尼》首段"),
        dict(h="二问：何以霸", when="举其大",
             ps=["倓然见管仲之能足以托国，是天下之大知也。",
                 "安忘其怒，出忘其仇，遂立以为仲父，是天下之大决也。",
                 "与之书社三百，而富人莫之敢距——是天下之大节也。"],
             dlg=[("荀子", "夫齐桓公有天下之大节焉，夫孰能亡之？")],
             effect="<b>大</b>识人是大知，忘仇是大决，敢托是大节。",
             src="《荀子·仲尼》第二段"),
        dict(h="三限：管仲未为知道", when="能与道分两层",
             ps=["管仲之能，非不足也；然而不能令其君为尧舜。",
                 "能霸其国，而不及于君；能止于国，不及于道。",
                 "事功之极与德性之极，是两座山。"],
             dlg=[("荀子", "管仲，犹未为知道者也。")],
             effect="<b>限</b>非苛，乃分：不以事功代德性。",
             src="《荀子·仲尼》第三段"),
        dict(h="四落：人主之危", when="归于势与道",
             ps=["人主不务得道而广有其势，是其所以危也。",
                 "势是外壳，道是内核。",
                 "壳大而核空，则一击即碎。"],
             dlg=[("荀子", "不务得道而广有其势，是其所以危也。")],
             effect="<b>危</b>先问你往哪里去，再问你走多快。",
             src="《荀子·仲尼》末段"),
        dict(h="五·结构：两问", when="一问一答",
             ps=["第一问：五伯可羞乎？答：可羞——列其实。",
                 "第二问：既可羞，何以霸？答：有大节——举其大。",
                 "两问之后落一句：管仲未为知道。"],
             dlg=[("本书", "借孔门之尺，量当世之事。")],
             effect="<b>整</b>全篇不称仲尼之德，只用其门羞称五伯为开头。",
             src="本书按语"),
        dict(h="反证：功不足赎", when="自功",
             ps=["若功可掩行，则凡成事者皆可为；而荀子谓其可羞。",
                 "若霸业在兵强，则何必言三大；而齐桓之强实自得管仲始。",
                 "二反证立，则功过各记其实。"],
             dlg=[("本书", "功是功，过是过，不相抵，不相掩。")],
             effect="<b>证</b>反证既立，两问之答皆有所据。",
             src="本书按语"),
    ],
    tl=[("罪", "五伯可羞"), ("大", "大知大决大节"), ("限", "管仲未为知道"),
        ("危", "广有其势则危"), ("整", "两问两答"), ("证", "功不足赎")],
    tlhead="一线 · 两问两答",
    after="《仲尼》用两问两答分两层：五伯可羞（列其实）、何以能霸（举三大）。末落一句管仲未为知道——能把国做强，不能把君做正。收在「不务得道而广有其势，是其所以危也」。",
    howto=["先读一问：五伯可羞，列其实。",
           "二读二问：大知、大决、大节。",
           "三读三限：能与道是两层。",
           "四读四落：势广而道不务则危。",
           "五读两问结构与反证。"],
    foot="本书按：本篇为荀子亲笔，一问一答之体与《劝学》《非相》稍异而其两问之法仍是本色；『诈邾袭莒并国三十五』史无明文，判为荀子据当时传说而书，照录不强断；『管仲未为知道』非苛乃分，正见荀学不以事功代德性。　润泽说 道可道之荀子 · XZ007",
    kind="论式图",
)

if __name__ == "__main__":
    only = sys.argv[1:] or list(DATA)
    for k in only:
        n = story(k, **DATA[k])
        print("%s  %d bytes" % (k, n))
