# Quiz de Pré-consultoria · Preenchimento/Alongamento (Renata Pacheco Beauty House)

Arquivo único: `index.html` (HTML + CSS + JS, logo e fotos embutidas, fonte Jost via Google Fonts).

## Etapas (ajustes da reunião de 10/11)
1. Curvatura: "Qual é a curvatura do seu cabelo?" (liso, ondulado, cacheado, crespo, com foto) + alergia/sensibilidade
2. Comprimento desejado, sem centímetros: curto, na altura dos ombros, abaixo dos ombros, longo
3. Volumetria ideal: sutil, equilibrada, máximo
4. Experiência: recepção preferida e música
5. Você: como gostaria de ser chamada, WhatsApp, e-mail, como nos conheceu (+ quem indicou) e consentimento LGPD

A curvatura escolhida na etapa 1 define as fotos das etapas 2 e 3 (chave `opção-curvatura`,
ex.: `longo-cacheado`). As etapas com imagens exibem o aviso de que as imagens são ilustrativas
e podem ser geradas por IA.

Tela final: perfil da cliente e pedido das 3 fotos (cabelo atual, cabelo dos sonhos,
foto favorita) com botão para enviá-las pelo WhatsApp da Renata.

## Fotos
Origem: pasta do Drive com as imagens dos avatares (uma foto por pasta, recortada em 3:4, 480×640).
Observações:
- As pastas Curto/Liso e Curto/Ondulado estão com as fotos trocadas no Drive; no quiz cada
  foto foi usada na curvatura correta.
- Sem foto no Drive (aparece uma ilustração neutra no lugar): curto-cacheado, curto-crespo,
  longo-crespo, sutil-crespo, equilibrada-crespo.

Para trocar ou completar, edite `IMAGES` no topo do `<script>` (aceita URL ou data URI).

## Compatibilidade com rastreamento de formulário externo
- Um único `<form>` nativo no DOM; todos os campos com `name`, nenhum `disabled`.
- Contato: `name`, `email` (`type="email"`) e `phone` (`type="tel"`).
- Envio pelo evento `submit` nativo (`<button type="submit">`), disparado uma única vez, já validado.
- Campos: `curvatura_cabelo`, `sensibilidade`, `comprimento_desejado`, `volume_desejado`,
  `recepcao_preferida`, `musica_preferida`, `name`, `phone`, `email`, `como_conheceu`,
  `indicado_por`, `consentimento_lgpd`.
- Campos ocultos: `perfil_alongamento`, `resumo_consultoria` (briefing completo) e `utm_*`.

## Configuração (topo do `<script>`)
- `CONFIG.whatsapp`: número da Renata (atual: 553192698265).
- `CONFIG.webhookUrl` (opcional): cópia das respostas em JSON.

## Pré-preenchimento por URL
`?nome=...&email=...&telefone=...&utm_source=whatsapp`
