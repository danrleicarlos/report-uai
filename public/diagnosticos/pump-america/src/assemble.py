import sys,html
d=sys.argv[1]
body=open(d+'/_body.html',encoding='utf-8').read()
foot='<div class="foot"><img src="{{IMG:logo_ink.png}}" alt=""><div class="act"><span class="cur">Diagnóstico</span><span>Estratégia</span><span>Plano</span></div></div>'
comps=[
 ('lion','Lion Packing','lionpacking.com.br','A presença digital mais fraca do grupo.',[('Authority Score','8'),('Tráfego orgânico','244'),('Tráfego pago','33'),('Visibilidade IA','14')],
  'A Lion tem a presença digital mais fraca do grupo: 244 visitas orgânicas por mês e tráfego em queda desde outubro. Quase tudo vem da busca pela marca ("lion pack" responde por 85% das visitas). Em termos de produto, ela aparece mal: "válvulas spray" está na posição 27 e "válvula espumadora" fica entre a 17 e a 48.',
  'A busca por produto está aberta, e a Pump América pode ocupar "válvula spray", "espumadora" e "gatilho" com anúncios e páginas em português.'),
 ('master','Master Pumps','masterpumps.com.br','A referência digital do segmento.',[('Authority Score','11'),('Tráfego orgânico','1,5 mil'),('Tráfego pago','0'),('Visibilidade IA','28')],
  'É a referência digital do segmento e segue crescendo: 1,5 mil visitas orgânicas (+3%), 163 palavras-chave (+16%) e a maior visibilidade em buscas com IA entre os nacionais. Ranqueia bem em termos de produto escritos como o comprador pesquisa, como "espumadoras", "válvula espumadora", "pumps", "válvula dosadora" e "válvula pump".',
  'Repetir o modelo dela, com páginas de categoria em português, e disputar os termos em que ela não está no topo. O argumento de personalização, que a Master não usa, é o diferencial.'),
 ('silgan','Silgan','silgandispensing.com','Autoridade de multinacional, pouca busca por produto.',[('Authority Score','34'),('Tráfego orgânico','1,2 mil'),('Tráfego pago','0'),('Visibilidade IA','33')],
  'Tem autoridade de multinacional (Authority Score 34 e 93,9 mil backlinks), mas só 1,2 mil visitas orgânicas no Brasil, e esse número está caindo. As buscas que trazem visitas são institucionais ou de localização, como "silgan jundiaí" e "indústria em mogi das cruzes". Ninguém chega até ela pesquisando válvula, e ela não investe em mídia paga.',
  'A Silgan não captura quem procura produto em português, e esse espaço pode ser da Pump América.'),
 ('aptar','Aptar','aptar.com','A maior autoridade do grupo, quase só marca e endereço.',[('Authority Score','37'),('Tráfego orgânico','882'),('Tráfego pago','0'),('Visibilidade IA','18')],
  'Tem a maior autoridade do grupo (Authority Score 37 e 142 mil backlinks), mas só 882 visitas orgânicas no Brasil, quase todas de marca e de endereço ("aptar brasil", "aptar cajamar"). Também não faz mídia paga. Nas buscas com IA, é citada por fontes como o LinkedIn e a ABRE.',
  'Disputar a busca por produto que a Aptar ignora e reforçar a presença da Pump America no LinkedIn e na ABRE para ganhar autoridade e aparecer nas respostas de IA.'),
]
out=''
for k,name,dom,head,stats,txt,opp in comps:
  st=''.join(f'<div class="glass" style="padding:14px 16px"><div class="label">{a}</div><div class="num mt8" style="font-size:34px">{b}</div></div>' for a,b in stats)
  out+=f'''
<section class="slide paper" data-title="Concorrente · {name}" data-act="1">
  {{{{TOPO}}}}
  <span class="kicker"><span class="dot"></span>Concorrentes · {name} · {dom}</span>
  <h2 class="h2">{name}: <em>{head}</em></h2>
  <div class="grid mt24" style="grid-template-columns:1fr 520px;gap:32px;align-items:start">
    <div class="rv" style="position:relative;height:560px">
      <div class="shot" style="position:absolute;left:0;top:0;width:760px"><img src="{{{{IMG:{k}-overview.jpg}}}}" alt="Semrush: visão geral de {dom}" style="height:300px;object-fit:cover;object-position:top"><div class="cap">Print Semrush · visão geral do domínio</div></div>
      <div class="shot" style="position:absolute;right:0;bottom:0;width:620px"><img src="{{{{IMG:{k}-keywords-top.jpg}}}}" alt="Semrush: palavras-chave de {dom}" style="width:100%;height:auto"><div class="cap">Print Semrush · principais palavras-chave orgânicas (recorte)</div></div>
    </div>
    <div class="rv">
      <div class="grid g2" style="gap:10px">{st}</div>
      <p class="p mt24" style="font-size:16px">{html.escape(txt,quote=False)}</p>
      <div class="glass pad mt24" style="padding:18px 22px;background:linear-gradient(160deg,#C9203A,#9C0E25);color:#fff"><div class="label" style="color:rgba(255,255,255,.75)">Oportunidade</div><p class="mt8" style="font-size:17px;line-height:1.45">{html.escape(opp,quote=False)}</p></div>
    </div>
  </div>
  <div class="src">Números do painel: prints do Semrush (Brasil, 13/12/2026).</div>
  {foot}
</section>
'''
body=body.replace('{{COMPETITORS}}',out)
phases=[
 ('0','Fase 0 · Dias 1 a 9','Diagnóstico e direcionamento',['Acessos: Google Ads, GA4, Tag Manager, site e Meta','Auditoria de tracking','Palavras-chave por família, partindo do levantamento já feito pela Pump','Estrutura básica do CRM criado','Regra de consulta de capacidade com a produção'],'Nenhuma no ar. Só o desenho das campanhas.','Verba aprovada, definição de lead qualificado aprovada e critérios para ir ao ar acordados.','var(--ink-2)'),
 ('1','Fase 1 · Dias 10 a 30','Conversão, CRM e preparação de mídia',['Funil no CRM: entrada, qualificação, validação técnica e fabril, proposta, negociação, ganho/perda','Importação da base de clientes do sistema atual e criação dos públicos da base','Distribuição de leads e alerta de oportunidade parada','Conversões configuradas e roteiros enviados com 2 semanas de antecedência'],'Marca e pesquisa por família criadas. Entram no ar no fim da fase, se os critérios forem cumpridos.','100% dos leads no CRM com origem. Linha de base de site e alcance medida.','var(--red)'),
 ('2','Fase 2 · Dias 31 a 60','Validação da demanda',['Pesquisa no ar em SP, RS e RJ e remarketing no Meta','Revisão semanal de termos e de leads descartados','Respostas padrão para lote mínimo, personalização e prazo','Renovação de criativos conforme desempenho','Agenda e check-in de visita para vendedores externos'],'Pesquisa por família de produto, marca e remarketing.','Primeiros leads qualificados, taxa de qualificação medida e metas de cosméticos e CPL revistas com dados reais.','#E0413E'),
 ('3','Fase 3 · Dias 61 a 90','Consolidação',['Verba nas famílias e termos que mais convertem','Teste em cosméticos com criativos Fora da Lei e Criador','Painel mídia + CRM','Rotina pós-entrega para recompra e indicação','Plano do próximo ciclo: SC e PR, feiras, LinkedIn e ABRE'],'Pesquisa otimizada. A verba só sobe com aprovação da produção.','30 leads qualificados acumulados, 1 em 3 de cosméticos e nenhum atraso em pedido vindo da mídia.','var(--orange)'),
]
pf='<div class="foot"><img src="{{IMG:logo_ink.png}}" alt=""><div class="act"><span>Diagnóstico</span><span>Estratégia</span><span class="cur">Plano</span></div></div>'
pout=''
for n,k,t,ents,camp,res,c in phases:
  rows=''.join(f'<div class="ck" style="grid-template-columns:34px 1fr"><div class="bx"></div><div class="tx">{e}</div></div>' for e in ents)
  pout+=f'''
<section class="slide paper" data-title="Fase {n} · {t}" data-act="3">
  {{{{TOPO}}}}
  <div class="phase-head">
    <div><span class="kicker"><span class="dot"></span>{k}</span><h2 class="h2">{t}</h2></div>
    <div class="phase-n" style="color:{c}">{n}</div>
  </div>
  <div class="grid mt24" style="grid-template-columns:1.25fr 1fr;gap:24px;align-items:start">
    <div class="glass rv" style="padding:6px 28px" data-ck="f{n}"><div class="col-h" style="margin-top:18px">Entregas</div>{rows}</div>
    <div class="grid rv" style="gap:16px">
      <div class="glass pad"><div class="col-h">Estrutura de campanhas</div><p class="p" style="font-size:18px">{camp}</p></div>
      <div class="glass pad" style="background:linear-gradient(160deg,#C9203A,#9C0E25);color:#fff"><div class="col-h" style="color:#fff;border-color:rgba(255,255,255,.5)">Resultado esperado</div><p style="font-size:19px;line-height:1.45">{res}</p></div>
    </div>
  </div>
  {pf}
</section>
'''
body=body.replace('{{PHASES}}',pout)
deck=open(d+'/_head.html',encoding='utf-8').read()+body+open(d+'/_tail.html',encoding='utf-8').read()
deck=deck.replace('[data-ck] .ck','[data-ck] .ck')
open(d+'/deck.html','w',encoding='utf-8').write(deck)
