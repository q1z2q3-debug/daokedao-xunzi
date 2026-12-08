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

if __name__ == "__main__":
    only = sys.argv[1:] or list(DATA)
    for k in only:
        n = story(k, **DATA[k])
        print("%s  %d bytes" % (k, n))
