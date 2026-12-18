"""Gera deck.html do Empório da Estética a partir do template Uai Sô! (head/tail do deck da Soma).
Logos: se existir assets/brand-<chave>.png usa a imagem oficial; senão, usa um selo tipográfico.
Uso: python3 make.py && python3 build.py"""
import os, pathlib, html
here = pathlib.Path(__file__).parent
tpl = (here.parent.parent / "soma-nutricao-animal" / "src" / "deck.html").read_text(encoding="utf-8")
a = tpl.index('<div id="viewport"><div id="stage">') + len('<div id="viewport"><div id="stage">')
b = tpl.index('</div></div>\n\n<div id="ui">')
head = tpl[:a].replace("<title>Diagnóstico Soma Nutrição Animal</title>", "<title>Diagnóstico Empório da Estética</title>")
tail = tpl[b:].replace("'soma-diag-checklist'", "'emporio-diag-checklist'")

BRANDS = {
    "emporio": ("Empório da Estética", "font-family:'Cormorant DS',serif;font-weight:600;letter-spacing:.01em"),
    "adcos": ("ADCOS", "font-family:'Manrope DS',sans-serif;font-weight:700;letter-spacing:.28em"),
    "belcol": ("Bel Col", "font-family:'Cormorant DS',serif;font-weight:600;font-style:normal;letter-spacing:.04em"),
    "extratos": ("Extratos da Terra", "font-family:'Manrope DS',sans-serif;font-weight:700;letter-spacing:.02em"),
    "alur": ("Alur", "font-family:'Cormorant DS',serif;font-weight:600;letter-spacing:.12em"),
    "galderma": ("GALDERMA", "font-family:'Manrope DS',sans-serif;font-weight:700;letter-spacing:.22em"),
}

SCALE = {"emporio": 1.0, "adcos": 1.0, "extratos": 1.5, "belcol": 1.35, "galderma": 0.5, "alur": 1.0}
def logo(key, h=40, color="#190779", invert=False):
    name, style = BRANDS[key]
    fname = f"brand-{key}-white.png" if (invert and (here / "assets" / f"brand-{key}-white.png").exists()) else f"brand-{key}.png"
    f = here / "assets" / fname
    if f.exists():
        flt = "filter:brightness(0) invert(1);" if (invert and not fname.endswith("-white.png")) else ""
        hh = int(h * SCALE.get(key, 1))
        return f'<img src="{{{{IMG:{fname}}}}}" alt="{name}" style="height:{hh}px;max-width:100%;object-fit:contain;display:block;{flt}">'
    return f'<span class="wm" style="{style};font-size:{int(h*0.62)}px;color:{"#fff" if invert else color}">{name}</span>'

FOOT_INK = '<div class="foot"><img src="{{IMG:logo_ink.png}}" alt=""><div class="act">%s</div></div>'
FOOT_W = '<div class="foot"><img src="{{IMG:logo_white.png}}" alt=""><div class="act">%s</div></div>'
def act(n):
    names = ["Diagnóstico", "Estratégia", "Plano"]
    if n == 0: return '<span class="cur">Contexto</span>'
    return "".join(f'<span class="cur">{x}</span>' if i == n - 1 else f"<span>{x}</span>" for i, x in enumerate(names))
def fi(n): return FOOT_INK % act(n)
def fw(n): return FOOT_W % act(n)
def li(items, size=16): return "".join(f'<div class="li" style="font-size:{size}px">{x}</div>' for x in items)

S = []
CSS = """
<style>
@font-face{font-family:"Cormorant DS";src:url({{FONT:cormorant-garamond-latin-600-normal.woff2}}) format("woff2");font-weight:600;font-display:swap}
@font-face{font-family:"Manrope DS";src:url({{FONT:manrope-latin-400-normal.woff2}}) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Manrope DS";src:url({{FONT:manrope-latin-700-normal.woff2}}) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Sora DS";src:url({{FONT:sora-latin-600-normal.woff2}}) format("woff2");font-weight:600;font-display:swap}
:root{--em-navy:#190779;--em-navy2:#292B50;--em-gold:#7773C7;--em-sand:#E6E5F3}
.wm{display:inline-block;line-height:1;white-space:nowrap}
.shot{border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 24px 48px -26px rgba(23,20,17,.35);border:1px solid var(--line)}
.shot img{width:100%;display:block}
.shot .cap{font-size:12.5px;color:var(--ink-mute);padding:8px 12px;background:#FBF8F3;border-top:1px solid var(--line)}
.pmd{font-family:var(--label);font-weight:700;font-size:13px;letter-spacing:.2em;color:#fff;background:var(--ink);padding:6px 12px;border-radius:8px;display:inline-block}
.col-h{font-family:var(--label);font-weight:700;font-size:13px;letter-spacing:.18em;text-transform:uppercase;color:var(--red);padding-bottom:10px;border-bottom:2px solid var(--red);margin-bottom:14px}
.li{display:flex;gap:10px;align-items:flex-start;font-size:16px;line-height:1.4;color:var(--ink-2);padding:7px 0}
.li::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--orange);margin-top:7px;flex:none}
.brand-tile{border-radius:22px;background:#fff;box-shadow:0 20px 40px -26px rgba(23,20,17,.3);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:22px;gap:12px}
.chk{display:flex;align-items:center;gap:14px;padding:16px 20px;border-radius:16px;background:#fff;box-shadow:0 10px 24px -18px rgba(23,20,17,.3)}
.chk .q{font-size:17px;color:var(--ink-soft);flex:1}.chk .a{font-family:var(--display);font-size:22px}
.ok{color:#1E7A3E}.mid{color:#B86E00}.no{color:var(--red)}
[data-ck] .ck{padding:16px 4px;grid-template-columns:34px 1fr}[data-ck] .ck .tx{font-size:20px;line-height:1.3}[data-ck] .ck .bx{width:28px;height:28px}
.big .li{font-size:20px;padding:10px 0}
</style>
"""
S.append(CSS)

# 01 CAPA
S.append(f'''
<section class="slide" data-title="Capa" data-act="0" style="background:#151515;color:#fff">
  <div style="position:absolute;right:0;top:0;bottom:0;width:640px;background:url({{{{IMG:mascote.jpg}}}}) right bottom/cover no-repeat;-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 30%);mask-image:linear-gradient(90deg,transparent 0%,#000 30%);opacity:.95"></div>
  <div style="position:relative;max-width:900px;margin-top:60px">
    <span class="kicker rv"><span class="dot"></span>Diagnóstico &amp; planejamento · 2027</span>
    <div class="rv" style="margin-top:34px">{logo("emporio", 92, invert=True)}</div>
    <h1 class="h-mega rv" style="margin-top:26px;font-size:104px">Empório<br><em>da Estética</em></h1>
    <p class="lede rv" style="max-width:720px">O parceiro técnico da esteticista de Joinville: o que investigamos, a estratégia e o plano dos primeiros 90 dias.</p>
  </div>
  <div class="foot"><img src="{{{{IMG:logo_white.png}}}}" alt="Uai Sô! Marketing com porquê"><span>Joinville · SC</span></div>
</section>''')

# 02 ROTEIRO
S.append(f'''
<section class="slide paper" data-title="O que veremos aqui" data-act="0">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>O que veremos aqui</span>
  <h2 class="h2">Do cenário ao plano, <em>em três atos.</em></h2>
  <div class="grid g3 mt48">
    <div class="glass pad rv" style="min-height:450px"><div class="num" style="font-size:120px;color:var(--red)">01</div><h3 class="h3 mt16">Diagnóstico</h3><p class="p mt16">Marca, portfólio, objetivos, escopo e a concorrência: Farma Hof, Goreti e Dermalink.</p></div>
    <div class="glass pad rv" style="min-height:450px"><div class="num" style="font-size:120px;color:var(--orange)">02</div><h3 class="h3 mt16">Estratégia</h3><p class="p mt16">Personas, arquétipo, diagnóstico de branding e o PEMD de tráfego pago.</p></div>
    <div class="glass pad rv" style="min-height:450px"><div class="num" style="font-size:120px;color:var(--ink)">03</div><h3 class="h3 mt16">Planejamento tático</h3><p class="p mt16">O plano de 90 dias em quatro fases e os próximos passos de cada lado.</p></div>
  </div>
  <div class="foot"><img src="{{{{IMG:logo_ink.png}}}}" alt=""><span>Empório da Estética · 2027</span></div>
</section>''')

# 03 HISTÓRIA
S.append(f'''
<section class="slide paper" data-title="Breve história da marca" data-act="0">
  {{{{TOPO}}}}
  <div class="row" style="justify-content:space-between;align-items:flex-start"><div><span class="kicker"><span class="dot"></span>Breve história da marca</span><h2 class="h2">Mais do que um fornecedor, <em>desde 2006.</em></h2></div><div style="margin-top:8px">{logo("emporio", 52)}</div></div>
  <div class="grid mt40" style="grid-template-columns:420px 1fr;gap:36px;align-items:stretch">
    <div class="glass pad rv" style="background:linear-gradient(170deg,#C9203A,#9C0E25);color:#fff;display:flex;flex-direction:column;justify-content:space-between">
      <div><div class="label" style="color:rgba(255,255,255,.7)">Desde</div><div class="num" style="font-size:120px">2006</div><div class="h3">Joinville e região</div></div>
      <p style="font-size:17px;line-height:1.45;opacity:.92">Deise trouxe para o balcão o que aprendeu na universidade e na cabine, para atender quem trabalha com saúde e beleza.</p>
    </div>
    <div class="grid rv" style="gap:16px;align-content:start">
      <div class="grid g2" style="gap:16px">
        <div class="glass pad"><div class="num red-t" style="font-size:40px">1</div><div class="h4 mt8">Distribuição exclusiva</div><p class="p mt8" style="font-size:16px">Marcas profissionais de dermocosméticos.</p></div>
        <div class="glass pad"><div class="num red-t" style="font-size:40px">2</div><div class="h4 mt8">Cursos na própria sede</div><p class="p mt8" style="font-size:16px">Para que a cliente saia sabendo usar o que comprou.</p></div>
      </div>
      <div class="glass pad" style="padding:22px 26px"><div class="label">A decisão para 2027</div>
        <div class="grid g3 mt16" style="gap:12px">
          <div style="padding:14px;border-radius:14px;background:var(--paper-2)"><div class="h4" style="font-size:16px">Concentrar em Joinville</div></div>
          <div style="padding:14px;border-radius:14px;background:var(--paper-2)"><div class="h4" style="font-size:16px">Apostar na nova linha Bel Col</div></div>
          <div style="padding:14px;border-radius:14px;background:var(--paper-2)"><div class="h4" style="font-size:16px">Retomar a Extratos da Terra</div></div>
          <div style="padding:14px;border-radius:14px;background:var(--paper-2)"><div class="h4" style="font-size:16px">Receber a Galderma em fevereiro</div></div>
          <div style="padding:14px;border-radius:14px;background:var(--paper-2)"><div class="h4" style="font-size:16px">Injetáveis a partir de fevereiro</div></div>
          <div style="padding:14px;border-radius:14px;background:rgba(192,24,49,.08)"><div class="h4 red-t" style="font-size:16px">Menos dependência da ADCOS</div></div>
        </div>
      </div>
    </div>
  </div>
  {fi(0)}
</section>''')

# 04 PORTFÓLIO DE MARCAS
def tile(key, role, note, accent="var(--red)", big=False):
    return f'''<div class="brand-tile rv" style="{'grid-column:span 2;' if big else ''}border-top:5px solid {accent}"><div style="height:70px;display:flex;align-items:center">{logo(key, 56 if big else 46)}</div><span class="pill" style="background:rgba(0,0,0,.05);color:var(--ink-2)">{role}</span><p class="p" style="font-size:15.5px">{note}</p></div>'''
S.append(f'''
<section class="slide paper" data-title="As marcas do Empório" data-act="0">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Portfólio</span>
  <h2 class="h2">Marcas fortes, <em>e uma estratégia para cada uma.</em></h2>
  <div class="grid mt40" style="grid-template-columns:repeat(4,1fr);grid-auto-rows:230px;gap:18px">
    {tile("adcos","Porta de entrada","Hoje concentra as vendas. Passa a abrir caminho para as outras linhas em kits e protocolos.","var(--ink)")}
    {tile("belcol","Aposta de 2027","Nova linha. Em janeiro, em kits de protocolo.","var(--red)")}
    {tile("extratos","Retomada","Volta ao portfólio. Em janeiro, em kits de protocolo.","var(--orange)")}
    {tile("alur","Marca forte","Parte das marcas fortes do portfólio.","#5E8AB4")}
    {tile("galderma","Entra em fevereiro","Marca de peso para a entrada em injetáveis, a partir de fevereiro.","#0A2748", big=True)}
    <div class="glass pad rv" style="grid-column:span 2;background:linear-gradient(160deg,#C9203A,#9C0E25);color:#fff;display:flex;flex-direction:column;justify-content:center"><div class="label" style="color:rgba(255,255,255,.75)">Portfólio além da ADCOS</div><p class="mt8" style="font-size:20px;line-height:1.4">ADCOS como porta de entrada para Bel Col, Extratos da Terra e Galderma, em kits e protocolos.</p></div>
  </div>
  {fi(0)}
</section>''')

# 05 OBJETIVO DE NEGÓCIO
S.append(f'''
<section class="slide dark" data-title="Objetivo de negócio" data-act="0">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Objetivo de negócio</span>
  <h2 class="h2">Gerar novas contas <em>e crescer de forma mais sólida.</em></h2>
  <div class="grid g3 mt32" style="gap:18px">
    <div class="glass pad rv" style="background:linear-gradient(160deg,#C9203A,#9C0E25)"><div class="label" style="color:rgba(255,255,255,.75)">Leads qualificados por mês</div><div class="num mt8" style="font-size:84px;color:#fff">50–80</div></div>
    <div class="glass pad rv"><div class="label">Conversão</div><div class="num or-t mt8" style="font-size:84px">10–15%</div></div>
    <div class="glass pad rv"><div class="label">Vendas por mês vindas dos leads</div><div class="num or-t mt8" style="font-size:84px">8–12</div></div>
  </div>
  <div class="label mt32">Subir o ticket médio</div>
  <div class="grid g3 mt16" style="gap:18px">
    <div class="glass pad rv" style="padding:20px 24px"><div class="h4" style="color:#fff">Home care</div><div class="num or-t mt8" style="font-size:34px">R$ 250 a R$ 400</div></div>
    <div class="glass pad rv" style="padding:20px 24px"><div class="h4" style="color:#fff">Produtos profissionais e protocolos</div><div class="num or-t mt8" style="font-size:34px">R$ 450 a R$ 800</div></div>
    <div class="glass pad rv" style="padding:20px 24px"><div class="h4" style="color:#fff">Equipamentos</div><div class="num or-t mt8" style="font-size:34px">R$ 5 mil a R$ 15 mil</div></div>
  </div>
  <div class="grid g3 mt24" style="gap:18px">
    <div class="rv"><div class="label">Reduzir a concentração</div><p class="p mt8">Menos dependência de poucos clientes e de uma única marca.</p></div>
    <div class="rv"><div class="label">Entrar em injetáveis</div><p class="p mt8">A partir de fevereiro, com a Galderma como marca de peso.</p></div>
    <div class="rv"><div class="label">Trade-off aceito</div><p class="p mt8">Crescer mais devagar e de forma sólida, sem atrair o cliente que só compra por preço.</p></div>
  </div>
  {fw(0)}
</section>''')

# 06 OBJETIVO DE MARKETING
S.append(f'''
<section class="slide paper" data-title="Objetivo de marketing" data-act="0">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Objetivo de marketing</span>
  <h2 class="h2">O parceiro técnico <em>da esteticista de Joinville.</em></h2>
  <div class="grid g4 mt32" style="gap:16px">
    <div class="glass pad rv" style="background:linear-gradient(170deg,#C9203A,#9C0E25);color:#fff"><div class="num" style="font-size:40px">01</div><div class="h4 mt16">Posicionamento claro</div><p class="mt8" style="font-size:15.5px;line-height:1.45;opacity:.9">Premium acessível: marcas reconhecidas, protocolo ensinado em curso e consultoria.</p></div>
    <div class="glass pad rv"><div class="num red-t" style="font-size:40px">02</div><div class="h4 mt16">Portfólio além da ADCOS</div><p class="p mt8" style="font-size:15.5px">ADCOS como porta de entrada para Bel Col, Extratos da Terra e Galderma em kits e protocolos.</p></div>
    <div class="glass pad rv"><div class="num red-t" style="font-size:40px">03</div><div class="h4 mt16">Atendimento que não deixa o lead esfriar</div><p class="p mt8" style="font-size:15.5px">Respostas prontas, triagem por linha e CRM registrando cada conversa.</p></div>
    <div class="glass pad rv"><div class="num red-t" style="font-size:40px">04</div><div class="h4 mt16">Autoridade com rosto</div><p class="p mt8" style="font-size:15.5px">Deise, Stefany e colaboradores nos vídeos e depoimentos de dermatologistas como prova.</p></div>
  </div>
  <div class="label mt32">Quatro entradas de funil</div>
  <div class="grid g4 mt16" style="gap:16px">
    <div class="glass rv" style="overflow:hidden"><div style="background:var(--ink-2);color:#fff;padding:14px 18px" class="h4">Cursos e workshops</div><p class="p pad" style="padding:16px 18px;font-size:15.5px">Captação de profissionais novos.</p></div>
    <div class="glass rv" style="overflow:hidden"><div style="background:var(--red);color:#fff;padding:14px 18px" class="h4">Protocolos e home care</div><p class="p pad" style="padding:16px 18px;font-size:15.5px">Reposição e aumento de ticket.</p></div>
    <div class="glass rv" style="overflow:hidden"><div style="background:var(--orange);color:#2B231C;padding:14px 18px" class="h4">Equipamentos HTM e KLD</div><p class="p pad" style="padding:16px 18px;font-size:15.5px">Ticket alto, decisão consultiva.</p></div>
    <div class="glass rv" style="overflow:hidden"><div style="background:#0A2748;color:#fff;padding:14px 18px" class="h4">Injetáveis e Galderma</div><p class="p pad" style="padding:16px 18px;font-size:15.5px">A partir de fevereiro.</p></div>
  </div>
  {fi(0)}
</section>''')

# 07 ESCOPO
items = ["Gestão de tráfego pago (Meta Ads e Google Ads)", "Inteligência de dados e acompanhamento comercial", "Roteiros de gravação para vídeos", "Desenvolvimento de criativos de anúncios", "Implementação, treinamento e acompanhamento do CRM", "Campanhas de lançamento: Galderma e injetáveis"]
cards = "".join(f'<div class="glass pad rv" style="min-height:190px{";background:linear-gradient(170deg,#C9203A,#9C0E25);color:#fff" if i==5 else ""}"><div class="num {"" if i==5 else "red-t"}" style="font-size:44px">{i+1:02d}</div><div class="h4 mt16" style="font-size:20px">{t}</div></div>' for i, t in enumerate(items))
S.append(f'''
<section class="slide paper" data-title="Escopo de trabalho" data-act="0">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Qual é o nosso escopo de trabalho?</span>
  <h2 class="h2">Seis frentes, <em>da mídia ao CRM.</em></h2>
  <div class="grid g3 mt48" style="gap:18px">{cards}</div>
  {fi(0)}
</section>''')

# 08 DIVISOR 1
S.append(f'''
<section class="slide red" data-title="Ato 1 · Diagnóstico" data-act="1">
  {{{{TOPO}}}}
  <div style="position:absolute;right:88px;top:50%;transform:translateY(-50%);font-family:var(--display);font-size:520px;line-height:.8;color:rgba(255,255,255,.08);letter-spacing:-.06em">01</div>
  <div style="position:relative;margin-top:200px"><span class="kicker"><span class="dot"></span>Ato 1</span><h2 class="h-mega mt24">Diagnóstico</h2>
  <p class="lede" style="max-width:820px">Quem disputa a mesma profissional em Joinville: distribuidora local, loja online e distribuidora de injetáveis.</p></div>
  {fw(1)}
</section>''')

# 09 FARMA HOF
S.append(f'''
<section class="slide paper" data-title="Concorrente · Farma Hof" data-act="1">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Concorrentes · Farma Hof</span>
  <h2 class="h2">Farma Hof: <em>a concorrente mais direta em injetáveis.</em></h2>
  <div class="grid mt40" style="grid-template-columns:1fr 1fr;gap:28px;align-items:start">
    <div class="rv">
      <div class="glass pad"><div class="label">Quem é</div><p class="p mt8" style="font-size:18px">Distribuidora de medicamentos em Joinville (Pirabeiraba). Está na lista de distribuidores homologados Galderma para estética injetável (outubro de 2026).</p></div>
      <div class="grid g3 mt16" style="gap:12px">
        <div class="glass pad" style="padding:18px"><div class="label">Site</div><div class="num mt8" style="font-size:28px">“em breve”</div></div>
        <div class="glass pad" style="padding:18px"><div class="label">Catálogo e preço</div><div class="num mt8" style="font-size:28px">não</div></div>
        <div class="glass pad" style="padding:18px"><div class="label">Anúncios Meta (15/12)</div><div class="num red-t mt8" style="font-size:40px">0</div></div>
      </div>
    </div>
    <div class="grid rv" style="gap:16px">
      <div class="glass pad"><div class="label">Em dermocosméticos</div><p class="p mt8" style="font-size:18px">Não é ameaça.</p></div>
      <div class="glass pad"><div class="label">Em injetáveis</div><p class="p mt8" style="font-size:18px">É a concorrente mais direta: está na mesma cidade e já vende Galderma.</p></div>
      <div class="glass pad" style="background:linear-gradient(160deg,#C9203A,#9C0E25);color:#fff"><div class="label" style="color:rgba(255,255,255,.75)">Vantagem do Empório</div><p class="mt8" style="font-size:20px;line-height:1.4">A comunicação e os cursos, que a Farma Hof não tem.</p></div>
    </div>
  </div>
  {fi(1)}
</section>''')

def comp(key, name, dom, head, stats, txt, opp, img, cap, kw=False):
    st = "".join(f'<div class="glass" style="padding:14px 16px"><div class="label">{a}</div><div class="num mt8" style="font-size:32px">{v}</div></div>' for a, v in stats)
    stats_html = f'<div class="grid g2" style="gap:10px">{st}</div>' if stats else ""
    return f'''
<section class="slide paper" data-title="{name}" data-act="1">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Concorrentes · {dom}</span>
  <h2 class="h2">{head}</h2>
  <div class="grid mt24" style="grid-template-columns:1fr 500px;gap:32px;align-items:start">
    <div class="shot rv" style="{'max-width:820px' if kw else ''}"><img src="{{{{IMG:{img}}}}}" alt="{cap}" style="width:100%;height:auto"><div class="cap">{cap}</div></div>
    <div class="rv">{stats_html}
      <p class="p mt24" style="font-size:16.5px">{txt}</p>
      <div class="glass pad mt24" style="padding:18px 22px;background:linear-gradient(160deg,#C9203A,#9C0E25);color:#fff"><div class="label" style="color:rgba(255,255,255,.75)">Para o Empório</div><p class="mt8" style="font-size:17px;line-height:1.45">{opp}</p></div>
    </div>
  </div>
  <div class="src">Números do painel: prints do Semrush (Brasil, 14/12/2026) e Biblioteca de Anúncios da Meta (15/12).</div>
  {fi(1)}
</section>'''

S.append(comp("goreti", "Concorrente · Goreti", "Goreti · goreti.com.br", "Goreti: <em>e-commerce completo, guerra de preço.</em>",
    [("Anúncios ativos Meta", "18"), ("Authority Score", "20"), ("Tráfego orgânico", "2,5 mil"), ("Tráfego pago", "0")],
    'Loja de Itajaí, “desde 1997”, com e-commerce completo: equipamentos, cosméticos, móveis e itens de HOF. Frete grátis no Sul e Sudeste acima de R$ 499,90, entrega local no mesmo dia, 12x sem juros e outlet com descontos de 5% a 75%. Anúncios: “Hibridi HTM com desconto especial à vista”, “Entrega Expressa”, “Natal Goreti”.',
    "Disputa o mesmo equipamento HTM por preço e prazo. Não vale entrar na guerra de desconto. O Empório ganha em demonstração, consultoria e curso de uso do aparelho.",
    "goreti-overview.jpg", "Print Semrush · visão geral de goreti.com.br"))
S.append(comp("goreti", "Palavras-chave · Goreti", "Goreti · palavras-chave", "Goreti: <em>vive da própria marca e de páginas de produto.</em>",
    [("Termos orgânicos", "1.743")],
    "A Goreti vive da própria marca e de páginas de produto como Dysport, GHK-Cu e Restylane, inclusive em buscas com “preço”.",
    "Cadastrar as linhas foco na loja, com preço e estoque, e ocupar buscas locais como “distribuidora de estética em Joinville”, que ela não trabalha.",
    "goreti-keywords-top.jpg", "Print Semrush · principais palavras-chave orgânicas (recorte)", kw=True))
S.append(comp("dermalink", "Concorrente · Dermalink", "Dermalink · dermalink.com.br", "Dermalink: <em>a referência em procedência de injetáveis.</em>",
    [("Authority Score", "11"), ("Tráfego orgânico", "2,5 mil"), ("Tráfego pago", "0"), ("Visibilidade IA", "15")],
    "Distribuidora de injetáveis e correlatos (Galderma, Merz, Rennova e linha própria), com centros de distribuição em Curitiba, Osasco e Itajaí. Promessa: “injetáveis e correlatos com procedência”. Venda restrita a profissionais com cadastro aprovado.",
    "É a referência de como o mercado de injetáveis se comunica (procedência e regularidade). Com CD em Itajaí, entrega rápido em Joinville; o Empório precisa somar o que ela não oferece: curso presencial e atendimento consultivo.",
    "dermalink-overview.jpg", "Print Semrush · visão geral de dermalink.com.br"))
S.append(comp("dermalink", "Palavras-chave · Dermalink", "Dermalink · palavras-chave", "Dermalink: <em>ranqueia pelo nome comercial dos injetáveis.</em>",
    [("Termos orgânicos", "823")],
    "A Dermalink ranqueia em injetáveis buscados pelo nome comercial, como Radiesse, Profhilo e Juvederm, com baixa dificuldade.",
    "Criar desde já páginas Galderma voltadas a Joinville para a entrada em fevereiro, já que a Farma Hof não tem presença digital.",
    "dermalink-keywords-top.jpg", "Print Semrush · principais palavras-chave orgânicas (recorte)", kw=True))

# 14 LEITURA GERAL
opps = [("Joinville como argumento", "“Pediu hoje, recebe hoje” e retirada na sede são promessas que nenhum concorrente online consegue fazer."),
        ("Cursos como porta de entrada", "Cada inscrição é uma conta nova, com nome e telefone."),
        ("Kits de protocolo", "Bel Col ou Extratos da Terra com ADCOS por queixa (acne, melasma, flacidez)."),
        ("Galderma e injetáveis", "Comunicar a distribuição autorizada e o curso, não o produto: anúncio de medicamento com prescrição tem restrição na Meta."),
        ("Vitrine antes de tráfego", "Atualizar preço e estoque das linhas foco, ou levar os anúncios direto ao WhatsApp.")]
oc = "".join(f'<div class="glass pad rv" style="padding:18px 20px"><div class="num red-t" style="font-size:30px">{i+1:02d}</div><div class="h4 mt8" style="font-size:17px">{t}</div><p class="p mt8" style="font-size:14.5px">{d}</p></div>' for i, (t, d) in enumerate(opps))
S.append(f'''
<section class="slide paper" data-title="Leitura geral e oportunidades" data-act="1">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Leitura geral e oportunidades</span>
  <h2 class="h2">O espaço pago em Joinville <em>está quase livre.</em></h2>
  <div class="grid mt32" style="grid-template-columns:1fr 1fr 1fr;gap:16px">
    <div class="glass pad rv"><div class="label">Anúncios ativos na Meta</div>
      <div class="hbars mt16">
        <div class="hb" style="grid-template-columns:120px 1fr 40px"><span class="nm">Goreti</span><div class="tr"><div class="fl grow" style="width:100%;background:var(--orange)"></div></div><span class="vl">18</span></div>
        <div class="hb" style="grid-template-columns:120px 1fr 40px"><span class="nm">Farma Hof</span><div class="tr"><div class="fl" style="width:0"></div></div><span class="vl">0</span></div>
        <div class="hb me" style="grid-template-columns:120px 1fr 40px"><span class="nm">Empório</span><div class="tr"><div class="fl" style="width:0"></div></div><span class="vl">0</span></div>
      </div><p class="small mt16">A Goreti é a única distribuidora com anúncios ativos, concentrados em equipamentos com desconto.</p></div>
    <div class="glass pad rv" style="background:linear-gradient(170deg,#C9203A,#9C0E25);color:#fff"><div class="label" style="color:rgba(255,255,255,.75)">Loja virtual do Empório</div><div class="num" style="font-size:96px;margin-top:8px">1 <span style="font-size:40px">de 39</span></div><p style="font-size:16.5px;opacity:.9">produtos cadastrados tem preço e estoque. A loja não sustenta tráfego.</p></div>
    <div class="glass pad rv"><div class="label">Dermocosméticos e cursos</div><p class="p mt8" style="font-size:18px">Espaço pago quase livre em Joinville. O Empório não tem nenhum anúncio ativo.</p></div>
  </div>
  <div class="grid g5 mt16" style="gap:12px">{oc}</div>
  <div class="src">Fonte: Biblioteca de Anúncios da Meta (15/12).</div>
  {fi(1)}
</section>''')

# DIVISOR 2
S.append(f'''
<section class="slide dark" data-title="Ato 2 · Estratégia" data-act="2">
  {{{{TOPO}}}}
  <div style="position:absolute;right:88px;top:50%;transform:translateY(-50%);font-family:var(--display);font-size:520px;line-height:.8;color:rgba(255,151,42,.10);letter-spacing:-.06em">02</div>
  <div style="position:relative;margin-top:200px"><span class="kicker"><span class="dot"></span>Ato 2</span><h2 class="h-mega mt24">Estratégia</h2>
  <p class="lede" style="max-width:820px">Com quem vamos falar, com que voz, como a marca se apresenta e o PEMD do tráfego pago.</p></div>
  {fw(2)}
</section>''')

def persona(img, name, age, label, facts, quer, afasta, extra=""):
    fx = "".join(f"<div><b>{k}:</b> {v}</div>" for k, v in facts)
    return f'''
<section class="slide paper" data-title="Persona · {name}" data-act="2">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Com quem vamos falar · {label}</span>
  <div class="grid mt24" style="grid-template-columns:430px 1fr;gap:44px;align-items:start">
    <div class="rv">
      <div style="border-radius:28px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(0,0,0,.4)"><img src="{{{{IMG:{img}}}}}" alt="{name}" style="width:100%;height:420px;object-fit:cover;object-position:center 20%;display:block"></div>
      <div class="h2" style="margin-top:20px;font-size:44px">{name}, <em>{age}</em></div>
    </div>
    <div class="rv">
      <div class="glass pad" style="padding:22px 26px"><div class="grid" style="gap:8px;font-size:16.5px;color:var(--ink-2);line-height:1.45">{fx}</div></div>
      <div class="grid g2 mt16" style="gap:16px">
        <div class="glass pad" style="padding:20px 24px;background:linear-gradient(170deg,#C9203A,#9C0E25);color:#fff"><div class="col-h" style="color:#fff;border-color:rgba(255,255,255,.5)">O que quer</div>{"".join(f'<div class="li" style="color:#fff">{x}</div>' for x in quer)}</div>
        <div class="glass pad" style="padding:20px 24px"><div class="col-h">O que afasta</div>{li(afasta)}</div>
      </div>
    </div>
  </div>
  {fi(2)}
</section>'''

S.append(persona("persona-ricardo.jpg", "Ricardo", 46, "Persona 1 · Dono de clínica",
    [("Profissão", "dono de clínica de estética com 3 a 5 profissionais em Joinville"), ("Renda", "investe de R$ 5 mil a R$ 15 mil em equipamento"), ("Estilo de vida", "decide junto com a profissional que vai operar o aparelho. É influenciado por representantes de marca, outras clínicas, feiras e eventos"), ("Comportamento", "decide devagar, pede demonstração e faz conta de retorno. Compara o mesmo equipamento em várias lojas e negocia condição. Compra dermocosméticos em volume para a equipe e para revenda")],
    ["Equipamento que se pague em poucos meses", "Treinamento da equipe", "Um parceiro que entenda o negócio, não só um vendedor", "Status com tecnologia e marcas de prestígio"],
    ["Comprar sem demonstração ou suporte depois", "Parcelamento curto ou condição pouco clara", "Atendimento que só fala de desconto", "Assistência técnica distante ou demorada"]))
S.append(persona("persona-marcia.jpg", "Márcia", 47, "Persona 2 · Esteticista",
    [("Perfil", "esteticista com espaço próprio em Joinville, atende de 6 a 10 clientes por dia"), ("Renda média", "pedidos de R$ 450 a R$ 800 em produto profissional e de R$ 250 a R$ 400 em home care. Decide sozinha"), ("Influências", "professoras de curso, colegas, influenciadoras da área e produtos em alta"), ("Comportamento de compra", "compra por reposição, muitas vezes com urgência. Chama no WhatsApp perguntando “tem pronta entrega?” e “qual o prazo?”. Testa linha nova quando alguém de confiança mostra como usar")],
    ["Resultado visível na cliente para fidelizar e ser indicada", "Marcas reconhecidas que justifiquem o preço", "Alguém que indique o melhor custo-benefício", "Receber rápido, sem parar a agenda"],
    ["Não saber preço, prazo e pagamento antes de chamar", "Demora na resposta", "Linha nova sem explicação de protocolo", "Sentir que está sendo empurrada para o mais caro"]))
S.append(persona("persona-rafaela.jpg", "Rafaela", 29, "Persona 3 · Biomédica esteta",
    [("Perfil", "biomédica esteta em Joinville e região, ampliando a atuação em injetáveis, com consultório próprio ou sala em clínica"), ("Renda", "média alta (pedidos de injetáveis acima de R$ 1.000). Decide sozinha"), ("Influências", "professores, colegas, dermatologistas e a procedência do distribuidor"), ("Comportamento de compra", "compara distribuidores por procedência, regularidade e prazo. Tem cadastro em mais de um e compra de quem responde primeiro. Valoriza curso prático e suporte técnico depois da compra")],
    ["Procedência garantida e nota fiscal em tudo", "Atualização técnica e reconhecimento profissional", "Fornecedor próximo, sem depender só do correio", "Status de trabalhar com marcas como Galderma"],
    ["Qualquer dúvida sobre origem ou armazenamento", "Cadastro profissional lento e burocrático", "Falta de estoque com paciente agendada", "Preço sem condição de pagamento clara"]))

# ARQUÉTIPO
S.append(f'''
<section class="slide paper" data-title="Arquétipo · Cuidador" data-act="2">
  {{{{TOPO}}}}
  <div class="grid" style="grid-template-columns:520px 1fr;gap:48px;align-items:start">
    <div class="rv">
      <span class="kicker"><span class="dot"></span>Arquétipo principal</span>
      <h2 class="h-mega" style="font-size:100px;margin-top:16px">Cuidador</h2>
      <p class="lede" style="font-size:20px;margin-top:10px">A voz do cuidado, da consultoria e do sucesso da profissional.</p>
      <div style="border-radius:28px;overflow:hidden;margin-top:24px;box-shadow:0 30px 60px -30px rgba(0,0,0,.4);height:380px;background:#E9DCC8"><img src="{{{{IMG:arq-cuidador.jpg}}}}" alt="Ilustração do arquétipo Cuidador" style="width:100%;height:100%;object-fit:cover;object-position:center 20%;display:block"></div>
    </div>
    <div class="rv">
      <div class="glass pad" style="padding:22px 26px"><div class="label">Papel na comunicação</div><p class="p mt8" style="font-size:17px">Representa o parceiro que indica o produto certo para a realidade dela, ensina o protocolo no curso e está perto quando o estoque acaba.</p></div>
      <div class="glass pad mt16" style="padding:18px 24px;display:flex;gap:16px;align-items:center"><span class="pill o">Arquétipo de apoio</span><p class="p"><b>Sábio</b>, a autoridade técnica e acadêmica da Deise.</p></div>
      <div class="grid g2 mt16" style="gap:16px">
        <div class="glass pad" style="padding:20px 24px"><div class="col-h">Tom de voz</div>{li(["Técnico sem ser frio", "Consultivo, recomenda e não empurra", "Próximo, de quem já esteve na cabine", "Seguro, sem discurso de desconto"])}</div>
        <div class="glass pad" style="padding:20px 24px"><div class="col-h">Visualmente</div>{li(["Deise e Stefany na cabine e na sala de curso", "Protocolos aplicados", "Antes e depois e custo por sessão", "Bastidores da sede, das aulas e da entrega em Joinville"])}</div>
      </div>
    </div>
  </div>
  {fi(2)}
</section>''')

# BRANDING DIVISOR
S.append(f'''
<section class="slide dark" data-title="Branding &amp; Design" data-act="2" style="background:var(--em-navy);color:#fff">
  {{{{TOPO}}}}
  <img src="{{{{IMG:brand-emporio-symbol-white.png}}}}" alt="" style="position:absolute;right:-120px;top:120px;height:760px;opacity:.09">
  <div style="position:relative;margin-top:110px">
    <div style="margin-bottom:34px">{logo("emporio", 70, invert=True)}</div><span class="kicker" style="color:var(--em-gold)"><span class="dot"></span>Diagnóstico de marca</span>
    <h2 class="mt24" style="font-family:'Sora DS',sans-serif;font-weight:600;font-size:140px;line-height:.92;letter-spacing:-.02em">Branding<br><span style="color:var(--em-gold)">&amp; Design</span></h2>
    <p class="lede" style="max-width:820px;font-family:'Manrope DS',sans-serif;color:rgba(255,255,255,.82)">Como o Empório se apresenta hoje e a direção visual sugerida para a marca.</p>
  </div>
  {fw(2)}
</section>''')

def chk(q, a, cls):
    return f'<div class="chk"><span class="q">{q}</span><span class="a {cls}">{a}</span></div>'

# O QUE A MARCA É HOJE
S.append(f'''
<section class="slide paper" data-title="Branding · o que a marca é hoje" data-act="2">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Branding · o que a marca é hoje</span>
  <h2 class="h2">Um logo forte, <em>uma identidade ainda parcial.</em></h2>
  <div class="grid mt32" style="grid-template-columns:1.05fr 1fr;gap:36px;align-items:stretch">
    <div class="grid rv" style="grid-template-columns:1fr 210px;gap:18px">
      <div class="glass" style="background:#F7F7F5;display:flex;align-items:center;justify-content:center;padding:36px">{logo("emporio", 120)}</div>
      <div class="glass" style="background:#F7F7F5;display:flex;align-items:center;justify-content:center;padding:28px"><img src="{{{{IMG:brand-emporio-symbol.png}}}}" alt="Símbolo Empório" style="width:100%"></div>
    </div>
    <div class="rv">
      <div class="col-h">Checklist rápido</div>
      <div class="grid" style="gap:10px">{chk("Tem logo?","Sim","ok")}{chk("Tem manual de marca?","Não apresentado","no")}{chk("Tem identidade definida?","Parcialmente","mid")}</div>
    </div>
  </div>
  <div class="glass pad mt24 rv" style="background:var(--em-navy);color:#fff;display:grid;grid-template-columns:300px 1fr;gap:28px;align-items:center">
    <div class="h3" style="font-family:'Sora DS',sans-serif;font-weight:600;color:var(--em-sand)">Como ela se apresenta visualmente hoje?</div>
    <p style="font-size:19px;line-height:1.55;font-family:'Manrope DS',sans-serif">A marca possui um logotipo de fácil reconhecimento, com símbolo próprio e tipografia geométrica. Porém a identidade visual não é aplicada de forma consistente, limitando a construção de uma personalidade própria e a percepção de autoridade no segmento.</p>
  </div>
  {fi(2)}
</section>''')

# ANÁLISE VISUAL
bul = ["Falta consistência de cores e tipografia.",
       "Variação excessiva de estilos entre as peças gráficas.",
       "Aplicação inconsistente do logotipo.",
       "Identidade das marcas fornecedoras sobrepondo-se à identidade institucional.",
       "Falta de elementos gráficos proprietários, além do logotipo.",
       "Comunicação visual pouco alinhada ao posicionamento premium acessível."]
bl = "".join(f'<div style="display:flex;gap:14px;align-items:flex-start;padding:11px 0;border-bottom:1px solid rgba(23,20,17,.08)"><span style="flex:none;width:26px;height:26px;border-radius:50%;background:var(--red);color:#fff;font-family:var(--display);font-size:14px;display:flex;align-items:center;justify-content:center;margin-top:1px">{i+1}</span><span style="font-size:17px;line-height:1.4">{t}</span></div>' for i, t in enumerate(bul))
S.append(f'''
<section class="slide paper" data-title="Branding · análise visual" data-act="2">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Branding · análise visual da marca</span>
  <h2 class="h2">Cada peça fala <em>uma língua diferente.</em></h2>
  <div class="grid mt24" style="grid-template-columns:1fr 1.08fr;gap:34px;align-items:start">
    <div class="rv">
      <div class="grid" style="grid-template-columns:repeat(3,1fr);gap:10px">{chk("Consistente?","Não","no")}{chk("Profissional?","Parcial","mid")}{chk("Bem aplicada?","Não","no")}</div>
      <div class="col-h mt24">Como ela se apresenta visualmente hoje?</div>
      {bl}
    </div>
    <div class="rv" style="display:grid;grid-template-columns:1fr 1fr;gap:12px">
      <div class="shot" style="border-radius:14px;overflow:hidden"><img src="{{{{IMG:ig-post-summer.jpg}}}}" alt="Post Summer Shape" style="width:100%;height:300px;object-fit:cover;object-position:top;display:block"></div>
      <div class="shot" style="border-radius:14px;overflow:hidden"><img src="{{{{IMG:ig-post-natal.jpg}}}}" alt="Post Natal" style="width:100%;height:300px;object-fit:cover;object-position:top;display:block"></div>
      <div class="shot" style="grid-column:span 2;border-radius:14px;overflow:hidden;height:200px"><img src="{{{{IMG:ig-feed-grid.jpg}}}}" alt="Feed do Instagram" style="width:100%;height:100%;object-fit:cover;object-position:top;display:block"></div>
    </div>
  </div>
  {fi(2)}
</section>''')

# PRESENÇA DIGITAL
icons = "".join(f'<div style="width:70px;height:70px;border-radius:18px;background:{c};display:flex;align-items:center;justify-content:center"><img src="{{{{IMG:ic-{k}.png}}}}" alt="{k}" style="width:38px"></div>' for k, c in [("instagram", "#E1306C"), ("facebook", "#1877F2"), ("whatsapp", "#25D366"), ("youtube", "#FF0000"), ("tiktok", "#111"), ("linkedin", "#0A66C2")])
S.append(f'''
<section class="slide paper" data-title="Branding · presença digital" data-act="2">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Presença digital</span>
  <h2 class="h2">Presença estabelecida, <em>identidade pouco consolidada.</em></h2>
  <div class="row mt32 rv" style="gap:12px">{icons}</div>
  <div class="grid mt32" style="grid-template-columns:1fr 1fr;gap:28px;align-items:start">
    <div class="grid g2 rv" style="gap:10px">
      {chk("Existe?","Sim","ok")}
      {chk("Tem padrão?","Parcialmente","mid")}
      {chk("Qualidade visual?","Média","mid")}
      {chk("Existe padrão visual?","Não consolidado","no")}
      <div class="chk" style="grid-column:span 2"><span class="q">Parece marca ou improviso?</span><span class="a no">Identidade pouco consolidada</span></div>
    </div>
    <div class="glass pad rv" style="background:linear-gradient(170deg,#C9203A,#9C0E25);color:#fff"><div class="label" style="color:rgba(255,255,255,.75)">Leitura</div>
      <p class="mt8" style="font-size:18px;line-height:1.5">Apesar da presença digital estabelecida e da utilização de conteúdos humanizados, o Instagram funciona predominantemente como uma vitrine de produtos e serviços.</p>
      <p class="mt16" style="font-size:18px;line-height:1.5">A ausência de padronização nas capas de Reels, fotografias e peças gráficas reduz a percepção de unidade visual, dificultando o reconhecimento da marca independentemente dos produtos que comercializa.</p></div>
  </div>
  {fi(2)}
</section>''')

def sw(hexc, label, txt="#fff"):
    return f'<div style="background:{hexc};color:{txt};padding:20px;display:flex;flex-direction:column;justify-content:flex-end;border:1px solid rgba(0,0,0,.06)"><div style="font-family:var(--label);font-weight:700;font-size:12px;letter-spacing:.18em;opacity:.85">{label}</div><div style="font-family:ui-monospace,Menlo,monospace;font-size:16px;margin-top:4px">{hexc.upper()}</div></div>'

# COMO É ATUALMENTE
S.append(f'''
<section class="slide paper" data-title="Branding · como é atualmente" data-act="2">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Branding · cores e tipografia</span>
  <h2 class="h2">Como é <em>atualmente.</em></h2>
  <div class="grid mt32" style="grid-template-columns:1.5fr 1fr;gap:28px;align-items:stretch">
    <div class="glass rv" style="overflow:hidden;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:270px 270px">{sw("#190779","COR #1")}{sw("#171717","COR #3")}{sw("#0B2E4D","COR #2")}{sw("#ffffff","COR #4","#0F0D0B")}</div>
    <div class="grid rv" style="gap:18px;align-content:start">
      <div class="glass pad"><div class="label">Tipografia</div><p class="mt8" style="font-size:20px;line-height:1.45">Muitas fontes diferentes, usadas e aplicadas em contextos diferentes.</p>
        </div>
      <p class="p" style="font-size:15px">**Cores aproximadas retiradas de posts no Instagram e da logo enviada.</p>
    </div>
  </div>
  {fi(2)}
</section>''')

# NOSSA SUGESTÃO
S.append(f'''
<section class="slide paper" data-title="Branding · nossa sugestão" data-act="2">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Branding · cores e tipografia</span>
  <h2 class="h2">Nossa <em>sugestão.</em></h2>
  <div class="grid mt32" style="grid-template-columns:1.5fr 1fr;gap:28px;align-items:stretch">
    <div class="glass rv" style="overflow:hidden;display:grid;grid-template-columns:1.2fr 1fr;grid-template-rows:repeat(3,180px)">
      <div style="grid-row:span 2;display:grid">{sw("#190779","COR #1")}</div>{sw("#7773C7","COR #3")}{sw("#E6E5F3","COR #4","#190779")}
      {sw("#292B50","COR #2")}{sw("#F7F7F5","COR #5","#190779")}
    </div>
    <div class="glass rv" style="overflow:hidden;display:flex;flex-direction:column">
      <div style="background:var(--em-navy);color:#fff;padding:26px 28px;flex:1">
        <div class="label" style="color:var(--em-sand)">Fonte título</div>
        <div style="font-family:'Sora DS',sans-serif;font-weight:600;font-size:52px;line-height:1;margin-top:10px;letter-spacing:-.01em">Sora<br><span style="color:var(--em-gold)">Semibold</span></div>
      </div>
      <div style="padding:24px 28px;background:#F7F7F5">
        <div class="label">Fonte texto</div>
        <div style="font-family:'Manrope DS',sans-serif;font-weight:700;font-size:34px;color:var(--em-navy);margin-top:6px">Manrope</div>
        <div style="font-family:'Manrope DS',sans-serif;font-size:16px;color:var(--ink-soft);margin-top:6px">Aa Bb Cc Dd Ee 0123456789</div>
      </div>
    </div>
  </div>
  {fi(2)}
</section>''')

# PEMD divisor
S.append(f'''
<section class="slide" data-title="PEMD · tráfego pago" data-act="2" style="background:#151515;color:#fff">
  {{{{TOPO}}}}
  <div style="position:relative;margin-top:150px">
    <span class="kicker" style="color:var(--orange)"><span class="dot"></span>Tráfego pago</span>
    <h2 class="h-mega mt24" style="color:var(--orange);font-size:180px">PEMD</h2>
    <div class="grid g4 mt40" style="gap:16px;max-width:1300px">
      {"".join(f'<div class="glass pad" style="padding:20px"><div class="num or-t" style="font-size:44px">{l}</div><div class="h4 mt8" style="color:#fff">{n}</div></div>' for l, n in [("P","Problema"),("E","Estratégia"),("M","Metodologia"),("D","Direcionamento")])}
    </div>
  </div>
  {fw(2)}
</section>''')

# P cenário
S.append(f'''
<section class="slide paper" data-title="P · O cenário antes de investir" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd">P — PROBLEMA</span>
  <h2 class="h2">O cenário <em>antes de investir.</em></h2>
  <div class="grid g2 mt32" style="gap:24px">
    <div class="glass pad rv big" style="padding:24px 28px;border-top:6px solid var(--green)"><div class="col-h" style="color:var(--green);border-color:var(--green)">O que já sabemos</div>{li(["20 anos de mercado, sede e estoque em Joinville", "80% das vendas em Joinville, 10% na região", "Marcas fortes: Adcos, Extratos da Terra, Bel Col, Alur; Galderma em fevereiro", "Cursos mensais e consultoria da Deise como diferencial"], 19)}
      <div class="row mt16" style="gap:22px;flex-wrap:wrap;align-items:center">{logo("adcos",30)}{logo("extratos",30)}{logo("belcol",30)}{logo("alur",30)}{logo("galderma",30)}</div></div>
    <div class="glass pad rv big" style="padding:24px 28px;border-top:6px solid var(--red)"><div class="col-h">Lacunas críticas</div>{li(["Sem CRM: 3 WhatsApps comerciais, sem origem do cliente", "Loja virtual: 1 de 39 produtos com preço e estoque", "Anúncios anteriores sem resultado claro", "Dependência da Adcos", "Equipe pequena para atender volume novo"], 19)}</div>
  </div>
  {fi(2)}
</section>''')

# P em jogo
S.append(f'''
<section class="slide dark" data-title="P · O que está em jogo" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd" style="background:var(--orange);color:#2B231C">P — PROBLEMA</span>
  <h2 class="h2">O que está <em>em jogo.</em></h2>
  <div class="grid g3 mt48" style="gap:18px">
    <div class="glass pad rv" style="min-height:330px;background:linear-gradient(160deg,#C9203A,#9C0E25)"><div class="label" style="color:rgba(255,255,255,.75)">Leads qualificados/mês</div><div class="num" style="font-size:120px;color:#fff;margin-top:10px">50–80</div><p class="p mt16" style="color:rgba(255,255,255,.88)">meta do onboarding</p></div>
    <div class="glass pad rv" style="min-height:330px"><div class="label">Vendas de leads/mês</div><div class="num or-t" style="font-size:120px;margin-top:10px">8–12</div><p class="p mt16">10% a 15% de conversão</p></div>
    <div class="glass pad rv" style="min-height:330px"><div class="label">Verba de mídia</div><div class="num or-t" style="font-size:96px;margin-top:10px">R$ 2–5 mil</div><p class="p mt16">por mês, em 3 cenários</p></div>
  </div>
  {fw(2)}
</section>''')

# E onde concentrar
S.append(f'''
<section class="slide paper" data-title="E · Onde vamos concentrar" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd">E — ESTRATÉGIA</span>
  <h2 class="h2">Onde vamos <em>concentrar.</em></h2>
  <div class="grid g3 mt32" style="gap:20px">
    <div class="glass rv" style="overflow:hidden"><div style="background:var(--red);color:#fff;padding:20px 24px"><div class="label" style="color:rgba(255,255,255,.75)">Praça</div><div class="h3 mt8">Joinville e região primeiro</div></div><div class="pad big">{li(["Entrega no mesmo dia e retirada na sede como argumento que concorrente online não tem."], 19)}</div></div>
    <div class="glass rv" style="overflow:hidden"><div style="background:var(--ink-2);color:#fff;padding:20px 24px"><div class="label" style="color:rgba(255,255,255,.65)">Produto</div><div class="h3 mt8">Por mês de entrada</div></div><div class="pad">
      <div class="label">Janeiro · kits de protocolo</div><div class="row mt16" style="gap:20px;align-items:center;flex-wrap:wrap">{logo("belcol",40)}{logo("extratos",36)}</div>
      <div class="label mt24">Fevereiro · injetáveis</div><div class="row mt16" style="gap:20px;align-items:center">{logo("galderma",38)}</div>
      <div class="label mt24">O ano todo</div><p class="p mt8" style="font-size:17px">Cursos como captação de contas novas.</p></div></div>
    <div class="glass rv" style="overflow:hidden"><div style="background:var(--orange);color:#2B231C;padding:20px 24px"><div class="label" style="color:rgba(43,35,28,.7)">Público</div><div class="h3 mt8">Profissional já estabelecida</div></div><div class="pad big">{li(["Que compra todo mês.", "Evitar quem só compra por preço e faz leilão."], 19)}</div></div>
  </div>
  {fi(2)}
</section>''')

# E canais por cenário
def bar(parts, total):
    segs = "".join(f'<div title="{n}" style="width:{v/total*100:.2f}%;background:{c};display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:14px">{("R$ "+format(v,",").replace(",", ".")) if v>=400 else ""}</div>' for n, v, c in parts)
    return f'<div class="grow" style="display:flex;height:58px;border-radius:14px;overflow:hidden">{segs}</div>'
C1, C2, C3, C4 = "#C01831", "#E0413E", "#2B231C", "#190779"
S.append(f'''
<section class="slide paper" data-title="E · Canais por cenário de verba" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd">E — ESTRATÉGIA</span>
  <h2 class="h2">Canais para cada <em>cenário de verba.</em></h2>
  <div class="glass mt32 rv" style="padding:30px 34px">
    <div class="grid" style="gap:22px">
      <div><div class="row" style="justify-content:space-between"><b style="font-size:19px">R$ 2 mil/mês</b><span class="small">uma frente por vez · injetáveis dentro da verba WhatsApp</span></div><div class="mt8" style="width:40%">{bar([("Meta WhatsApp",1600,C1),("Meta cursos e RMK",400,C2)],2000)}</div></div>
      <div><div class="row" style="justify-content:space-between"><b style="font-size:19px">R$ 3 mil/mês <span class="pill" style="margin-left:8px">recomendado</span></b><span class="small">injetáveis dentro da verba WhatsApp</span></div><div class="mt8" style="width:60%">{bar([("Meta WhatsApp",1900,C1),("Meta cursos e RMK",600,C2),("Google local",500,C3)],3000)}</div></div>
      <div><div class="row" style="justify-content:space-between"><b style="font-size:19px">R$ 5 mil/mês</b><span class="small">R$ 500 dedicados a injetáveis/Galderma</span></div><div class="mt8" style="width:100%">{bar([("Meta WhatsApp",2500,C1),("Meta cursos e RMK",1000,C2),("Google local",1000,C3),("Injetáveis",500,C4)],5000)}</div></div>
    </div>
    <div class="row mt24" style="gap:22px;flex-wrap:wrap;font-size:15px">
      <span class="row" style="gap:8px;align-items:center"><i style="width:14px;height:14px;border-radius:4px;background:{C1};display:block"></i>Meta Ads · WhatsApp (kits e linhas foco)</span>
      <span class="row" style="gap:8px;align-items:center"><i style="width:14px;height:14px;border-radius:4px;background:{C2};display:block"></i>Meta Ads · cursos e remarketing</span>
      <span class="row" style="gap:8px;align-items:center"><i style="width:14px;height:14px;border-radius:4px;background:{C3};display:block"></i>Google Ads · pesquisa local</span>
      <span class="row" style="gap:8px;align-items:center"><i style="width:14px;height:14px;border-radius:4px;background:{C4};display:block"></i>Injetáveis/Galderma (a partir de fevereiro)</span>
    </div>
  </div>
  <div class="src">Divisão proposta pela agência, para validar. Com R$ 2 mil, uma frente por vez; R$ 3 mil é o cenário recomendado.</div>
  {fi(2)}
</section>''')

# E como subir
steps = [("Objetivo", "Conversa no WhatsApp único, com mensagem pronta por linha."),
         ("Anúncio", "Oferta e preço claros: kit por queixa (acne, melasma, flacidez), curso com data e vagas. Vídeos humanizados, depoimentos de clientes e criativos estáticos atrativos com oferta/protocolo."),
         ("Estrutura", "Uma campanha por frente, públicos separados. Google: buscas como “distribuidora de estética em Joinville”."),
         ("Injetáveis", "Comunicar distribuição autorizada e curso, nunca o medicamento.")]
sc = "".join(f'<div class="glass pad rv" style="min-height:400px{";background:#190779;color:#fff" if i==3 else ""}"><div class="num {"" if i==3 else "red-t"}" style="font-size:56px{";color:var(--em-gold)" if i==3 else ""}">{i+1:02d}</div><div class="h3 mt16">{t}</div><p class="{"" if i==3 else "p "}mt16" style="font-size:17px;line-height:1.5">{d}</p></div>' for i, (t, d) in enumerate(steps))
S.append(f'''
<section class="slide paper" data-title="E · Como subir as campanhas" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd">E — ESTRATÉGIA</span>
  <h2 class="h2">Como subir <em>as campanhas.</em></h2>
  <div class="grid g4 mt40" style="gap:16px">{sc}</div>
  {fi(2)}
</section>''')

# E públicos
S.append(f'''
<section class="slide paper" data-title="E · Públicos a trabalhar" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd">E — ESTRATÉGIA</span>
  <h2 class="h2">Públicos a trabalhar, <em>cada um com sua mensagem.</em></h2>
  <div class="grid g3 mt40" style="gap:20px">
    <div class="glass rv big" style="overflow:hidden;min-height:440px"><div style="background:var(--red);color:#fff;padding:22px 26px"><div class="h3">Profissional estabelecida</div></div><div class="pad">{li(["Dona de clínica ou espaço próprio em Joinville."], 19)}<div class="glass mt16" style="padding:16px 20px;background:var(--paper-2)"><div class="label">Mensagem</div><p class="p mt8">Protocolo, reposição rápida, consultoria de custo-benefício.</p></div></div></div>
    <div class="glass rv big" style="overflow:hidden;min-height:440px"><div style="background:var(--orange);color:#2B231C;padding:22px 26px"><div class="h3">Profissional em formação</div></div><div class="pad">{li(["Entra pelos cursos e workshops."], 19)}<div class="glass mt16" style="padding:16px 20px;background:var(--paper-2)"><div class="label">Mensagem</div><p class="p mt8">Aprender a usar e começar com a marca certa.</p></div></div></div>
    <div class="glass rv big" style="overflow:hidden;min-height:440px"><div style="background:var(--ink-2);color:#fff;padding:22px 26px"><div class="h3">Base atual</div></div><div class="pad">{li(["Clientes e contatos dos 3 WhatsApps."], 19)}<div class="glass mt16" style="padding:16px 20px;background:var(--paper-2)"><div class="label">Uso</div><p class="p mt8">Remarketing e listas para lançar Bel Col, Galderma e injetáveis.</p></div><div class="row mt16" style="gap:18px;align-items:center">{logo("belcol",28)}{logo("galderma",26)}</div></div></div>
  </div>
  {fi(2)}
</section>''')

# M do clique à venda
mm = [("Aquisição", "Anúncio leva ao WhatsApp único com origem marcada."), ("Pré-atendimento", "Resposta rápida, triagem por linha e qualificação."), ("Atendimento", "Consultoria, orçamento e follow-up registrados no CRM."), ("Feedback", "Venda ou perda com motivo; dados voltam para otimizar.")]
mc = "".join(f'<div style="text-align:center;padding:0 14px;position:relative"><div style="width:116px;height:116px;border-radius:50%;margin:0 auto;background:{"var(--red)" if i==3 else "#2a221b"};border:3px solid {"#fff" if i==3 else "var(--orange)"};display:flex;align-items:center;justify-content:center;font-family:var(--display);font-size:40px;color:{"#fff" if i==3 else "var(--orange)"}">{i+1:02d}</div><div class="h3 mt16" style="color:#fff">{t}</div><p class="p mt8" style="font-size:17px">{d}</p></div>' for i, (t, d) in enumerate(mm))
S.append(f'''
<section class="slide dark" data-title="M · Do clique à venda" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd" style="background:var(--orange);color:#2B231C">M — METODOLOGIA</span>
  <h2 class="h2">Do clique <em>à venda.</em></h2>
  <div class="mt48 rv" style="display:grid;grid-template-columns:repeat(4,1fr);position:relative"><div style="position:absolute;left:8%;right:8%;top:58px;height:4px" class="bar-accent grow"></div>{mc}</div>
  {fw(2)}
</section>''')

# M indicadores
rows = [("Leads qualificados/mês", "<b class='red-t'>50 a 80</b>", "CRM"), ("Conversão lead → venda", "10% a 15%", "CRM"), ("Vendas vindas de leads/mês", "8 a 12", "CRM"), ("Custo por conversa", "medir baseline", "Meta/Google"), ("Tempo de primeira resposta", "medir baseline", "CRM"), ("Ticket médio por linha", "medir baseline", "CRM/vendas")]
tr = "".join(f'<tr><td class="strong">{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
S.append(f'''
<section class="slide paper" data-title="M · Verba, metas e indicadores" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd">M — METODOLOGIA</span>
  <h2 class="h2">Verba, metas <em>e indicadores.</em></h2>
  <div class="glass mt32 rv" style="padding:10px 26px"><table class="t" style="font-size:19px"><tr><th style="width:45%">Indicador</th><th>Meta</th><th style="width:22%">Fonte</th></tr>{tr}</table></div>
  <div class="glass pad mt24 rv" style="display:flex;gap:18px;align-items:center;background:linear-gradient(160deg,#C9203A,#9C0E25);color:#fff"><span class="pill w">Regra</span><span style="font-size:18px">Meta de negócio (vendas) separada de KPI de anúncio (custo por conversa).</span></div>
  {fi(2)}
</section>''')

# D gestão
dd = [("Planejamento e execução", "Roteiros, criativos e campanhas aprovados antes de ir ao ar."), ("Otimização contínua", "Ajuste de público, criativo e verba toda semana."), ("Análise e relatórios", "Leitura de leads e vendas por origem, do anúncio ao CRM."), ("Visão estratégica", "Reunião mensal para decidir linha, verba e próximos passos.")]
dc = "".join(f'<div class="glass pad rv" style="min-height:340px"><div class="num red-t" style="font-size:48px">{i+1:02d}</div><div class="h4 mt16" style="font-size:22px">{t}</div><p class="p mt16" style="font-size:17px">{d}</p></div>' for i, (t, d) in enumerate(dd))
S.append(f'''
<section class="slide paper" data-title="D · Gestão transparente" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd">D — DIRECIONAMENTO</span>
  <h2 class="h2">Gestão transparente <em>das campanhas.</em></h2>
  <div class="grid g4 mt48" style="gap:16px">{dc}</div>
  {fi(2)}
</section>''')

# D critérios
S.append(f'''
<section class="slide paper" data-title="D · Decisões e critérios" data-act="2">
  {{{{TOPO}}}}
  <span class="pmd">D — DIRECIONAMENTO</span>
  <h2 class="h2">Decisões e critérios <em>para avançar.</em></h2>
  <div class="grid g3 mt40" style="gap:20px">
    <div class="glass rv big" style="overflow:hidden;min-height:360px"><div style="background:#1E7A3E;color:#fff;padding:18px 24px"><div class="h3">Para lançar</div></div><div class="pad">{li(["Acessos Meta liberados.", "WhatsApp único definido.", "CRM no ar e equipe treinada."], 20)}</div></div>
    <div class="glass rv big" style="overflow:hidden;min-height:360px"><div style="background:var(--orange);color:#2B231C;padding:18px 24px"><div class="h3">Para subir a verba</div></div><div class="pad">{li(["Custo por conversa estável.", "Equipe dando conta do volume.", "Vendas registradas por origem."], 20)}</div></div>
    <div class="glass rv" style="overflow:hidden;min-height:360px;background:linear-gradient(170deg,#C9203A,#9C0E25);color:#fff"><div style="padding:18px 24px;border-bottom:1px solid rgba(255,255,255,.25)"><div class="h3">Próximo passo</div></div><div class="pad"><p style="font-size:21px;line-height:1.45">Escolher o cenário de verba (R$ 2, 3 ou 5 mil) e validar os números desta apresentação.</p></div></div>
  </div>
  {fi(2)}
</section>''')

# DIVISOR 3
S.append(f'''
<section class="slide red" data-title="Ato 3 · Plano de 90 dias" data-act="3">
  {{{{TOPO}}}}
  <div style="position:absolute;right:88px;top:50%;transform:translateY(-50%);font-family:var(--display);font-size:520px;line-height:.8;color:rgba(255,255,255,.08);letter-spacing:-.06em">90</div>
  <div style="position:relative;margin-top:200px"><span class="kicker"><span class="dot"></span>Ato 3 · Planejamento tático</span><h2 class="h-mega mt24">Plano de ação<br><em>de 90 dias</em></h2></div>
  {fw(3)}
</section>''')

# VISÃO GERAL
ph = [("0", "Dias 1 a 9", "Acessos, WhatsApp único, roteiros e campanha Bel Col no ar.", "var(--ink-2)"), ("1", "Dias 10 a 30", "CRM implantado, treinamento ao vivo e cursos.", "var(--red)"), ("2", "Dias 31 a 60", "Galderma e injetáveis, Google Ads local.", "#E0413E"), ("3", "Dias 61 a 90", "Consolidação, leitura de dados e decisão de verba.", "var(--orange)")]
bars = "".join(f'<div class="grow" style="background:{c};color:{"#2B231C" if n=="3" else "#fff"};display:flex;align-items:center;padding:0 16px;font-weight:700">{d}</div>' for n, d, t, c in ph)
cols = "".join(f'<div><div class="num" style="font-size:110px;color:{c}">{n}</div><p class="p mt8" style="font-size:20px">{t}</p></div>' for n, d, t, c in ph)
S.append(f'''
<section class="slide paper" data-title="Visão geral das fases" data-act="3">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Plano de ação</span>
  <h2 class="h2">Visão geral <em>das fases.</em></h2>
  <div class="glass mt40 rv" style="padding:40px;min-height:480px"><div style="display:grid;grid-template-columns:repeat(4,1fr);height:72px;border-radius:14px;overflow:hidden">{bars}</div><div class="grid g4 mt24" style="gap:16px">{cols}</div></div>
  {fi(3)}
</section>''')

# FASES
phases = [
 ("0", "Fase 0 · Dias 1 a 9", "Diagnóstico e campanha no ar", ["Acessos Meta e Google liberados", "Definição do WhatsApp comercial único", "Roteiros e gravação com Deise e Stefany", "Preço e estoque das linhas foco"], "Meta Ads WhatsApp: kits Bel Col e Extratos da Terra", "Primeiras conversas com origem conhecida", "var(--ink-2)", ["belcol", "extratos"]),
 ("1", "Fase 1 · Dias 10 a 30", "CRM e estrutura de conversão", ["CRM com WhatsApp integrado", "Pipeline com etapas e motivos de perda", "Treinamento ao vivo + materiais gravados", "Dashboard de leads por origem"], "Campanha de cursos do mês · Remarketing da base atual", "Baseline de custo por conversa e tempo de resposta", "var(--red)", []),
 ("2", "Fase 2 · Dias 31 a 60", "Galderma e injetáveis", ["Criativos de distribuição autorizada e curso", "Página Galderma voltada a Joinville", "Depoimentos e collabs com esteticistas"], "Meta: injetáveis via curso e distribuição · Google Ads pesquisa local (cenários R$ 3 e 5 mil)", "Contas novas de injetáveis · Rumo a 50 leads qualificados/mês", "#E0413E", ["galderma"]),
 ("3", "Fase 3 · Dias 61 a 90", "Consolidação", ["Relatório do trimestre: leads, vendas e ticket por linha", "Revisão de públicos e criativos", "Plano do 2º trimestre"], "Verba nas frentes com melhor custo por venda", "8 a 12 vendas/mês vindas de leads · Decisão sobre aumento de verba", "var(--orange)", []),
]
for n, k, t, ents, camp, res, c, brands in phases:
    rows = "".join(f'<div class="ck"><div class="bx"></div><div class="tx">{e}</div></div>' for e in ents)
    bl = f'<div class="row mt16" style="gap:22px;align-items:center;flex-wrap:wrap">{"".join(logo(b,30) for b in brands)}</div>' if brands else ""
    S.append(f'''
<section class="slide paper" data-title="Fase {n} · {t}" data-act="3">
  {{{{TOPO}}}}
  <div class="phase-head"><div><span class="kicker"><span class="dot"></span>{k}</span><h2 class="h2">{t}</h2></div><div class="phase-n" style="color:{c}">{n}</div></div>
  <div class="grid mt24" style="grid-template-columns:1.25fr 1fr;gap:24px;align-items:start">
    <div class="glass rv" style="padding:6px 28px" data-ck="f{n}"><div class="col-h" style="margin-top:18px">Entregas</div>{rows}</div>
    <div class="grid rv" style="gap:16px">
      <div class="glass pad"><div class="col-h">Estrutura de campanhas</div><p class="p" style="font-size:19px">{camp}</p>{bl}</div>
      <div class="glass pad" style="background:linear-gradient(160deg,#C9203A,#9C0E25);color:#fff"><div class="col-h" style="color:#fff;border-color:rgba(255,255,255,.5)">Resultado esperado</div><p style="font-size:20px;line-height:1.45">{res}</p></div>
    </div>
  </div>
  {fi(3)}
</section>''')

# PRÓXIMOS PASSOS
emp = ["Escolher o cenário de verba", "Stefany e Marcos: acessos do Gerenciador Meta", "Enviar logo e materiais visuais", "Agenda para gravações e depoimentos", "Confirmar data de liberação dos injetáveis"]
uai = ["Enviar orientações de acesso pelo grupo", "Roteiros e primeiros criativos", "Configurar CRM e WhatsApp único", "Treinamento ao vivo em janeiro", "Subir campanhas da Fase 0"]
def ckl(items): return "".join(f'<div class="ck"><div class="bx"></div><div class="tx">{e}</div></div>' for e in items)
S.append(f'''
<section class="slide paper" data-title="Próximos passos" data-act="3">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Plano de ação</span>
  <h2 class="h2">Próximos <em>passos.</em></h2>
  <div class="grid g2 mt32" style="gap:24px">
    <div class="glass rv" style="padding:6px 28px" data-ck="np-emp"><div class="col-h" style="margin-top:18px;display:flex;justify-content:space-between;align-items:center"><span>Empório</span>{logo("emporio",26)}</div>{ckl(emp)}</div>
    <div class="glass rv" style="padding:6px 28px" data-ck="np-uai"><div class="col-h" style="margin-top:18px">Uai Sô!</div>{ckl(uai)}</div>
  </div>
  {fi(3)}
</section>''')

# ENCERRAMENTO
S.append(f'''
<section class="slide" data-title="Encerramento" data-act="3" style="background:#151515;color:#fff">
  <div style="position:absolute;right:0;top:0;bottom:0;width:700px;background:url({{{{IMG:mascote.jpg}}}}) right bottom/cover no-repeat;-webkit-mask-image:linear-gradient(90deg,transparent 0%,#000 35%);mask-image:linear-gradient(90deg,transparent 0%,#000 35%)"></div>
  <div style="position:relative;margin-top:220px"><img src="{{{{IMG:logo_white.png}}}}" alt="Uai Sô! Marketing com porquê" style="width:520px"></div>
  <div class="foot"><span></span><span>Empório da Estética · 2027</span></div>
</section>''')

(here / "deck.html").write_text(head + "".join(S) + tail, encoding="utf-8")
print("slides:", sum(x.count('class="slide') for x in S))
