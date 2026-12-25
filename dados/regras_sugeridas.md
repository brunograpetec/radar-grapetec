# Regras sugeridas (aprendidas das consultorias)

Observações tiradas das consultorias que contradizem ou não estão em regras_bruno.md. São sugestões: o Bruno decide se viram regra. O código do site NÃO foi alterado.

## 16/11/2026 (lote das consultorias 208 a 247)

### Processador e plataforma
- Perfil FPS/competitivo com orçamento alto (R$ 9,5 a 13 mil) muitas vezes vai de Ryzen 7 7700 sem X3D, e o dinheiro vai pra RX 9070 / 9070 XT. O algoritmo manda X3D pra FPS. (238, 240, 243, 216)
- Competitivo com ~R$ 8 mil: AM5 com 6 núcleos (7500F) e a economia vai pra placa de vídeo. (218)
- AM4 aparece em faixas mais altas que o esperado quando é pra encaixar uma placa forte ou 32GB: 5700X + RTX 5070 em ~R$ 6,7 a 8,4 mil; AM4 + GPU de 16GB + 32GB em ~R$ 7,5 a 9 mil; AM4 com ~R$ 7 mil quando o cliente não quer upgrade tão cedo. (213, 222, 228, 231, 227)
- Entre AM4 (~R$ 7,4 mil) e AM5 (~R$ 9,4 mil) com a mesma placa de vídeo, prefere AM5 se o orçamento comportar, pela longevidade. (217)
- Orçamento curto (~R$ 5,5 mil) com outros gastos: APU AM4 (5600GT) + B550 Wi-Fi em vez de AM5 série G. (225)
- Ryzen 9 de 16 núcleos só entra como opção pra produtividade, nunca por FPS. (228)

### Refrigeração
- Water cooler 360mm aparece com processadores que não estão na lista dos "que esquentam": 5700X, 7700, 9700X e até 7500F, por oferta barata, estética ou preferência do cliente. (247, 243, 228, 224, 219, 218, 217, 214, 213, 212, 209)

### Memória
- Com DDR5 cara, mantém 16GB (2x8GB) mesmo em PCs AM5 de R$ 9 a 11 mil (com RX 9070 / RTX 5070) e deixa 32GB pra depois. A regra atual põe 32GB a partir de ~R$ 7,5 mil. (217, 224, 226)
- Mas acima de ~R$ 10 mil ele também indica 32GB DDR5 6000 como opção principal: a faixa varia conforme o preço da DDR5. (212)
- Placa de vídeo mais forte vem antes de 32GB; 32GB só se o orçamento máximo permitir. (240)
- Uso com máquinas virtuais ou trabalho/multitarefa pesado: 32GB (2x16GB) é prioridade, mesmo em orçamento curto. (235, 237)
- Uma montagem AM5 de ~R$ 9 mil saiu com um único pente de 8GB DDR5, o que contradiz a regra de dual channel. Vale conferir se foi intencional. (236)

### Fonte, SSD e gabinete
- Fonte 850W Gold "pra upgrade" já em PCs AM4 de ~R$ 6 mil; 650W Gold num AM4 de ~R$ 7 mil; 750W Gold com RX 9070 / 9070 XT. (247, 241, 238, 209, 222)
- Fonte Bronze (650 a 750W) aceita em orçamento apertado, até com RTX 5070. (225)
- SSD de 500GB num PC de ~R$ 8 mil quando a DDR5 aperta, ou quando o orçamento inclui monitor e periféricos. A regra atual pede 1TB a partir de ~R$ 5,5 mil. (218, 208)
- Gabinete aquário baratinho (~R$ 280) em PCs acima de R$ 7 mil, o que contradiz a regra de gabinete decente acima de R$ 7 mil. (230, 231)
- Build com vídeo integrado pensando em placa futura usou gabinete barato, não mid tower caprichado. (223)

### Placa de vídeo e uso
- Pra IA, LLM local, Blender e edição: prioriza NVIDIA (CUDA), mesmo com AMD mais barata. Já pra software de trabalho comum (CAD, IDE, fatiador 3D) não exige NVIDIA. (213, 214, 211, 233)
- RTX 5060 (x8) em B550 (PCIe 4.0) com 5700X: sem problema, a penalidade x8 só vale pra PCIe 3.0. (241)
- Cliente com monitor 4K e orçamento curto (~R$ 6 mil): monta pra Full HD com placa de 8GB e explica, em vez de forçar 4K. (247, 242)
- Placa de vídeo com preço subindo semana a semana é a primeira peça a comprar. (224)

### Orçamento
- Orçamento no cartão: fecha o total de referência ~10% abaixo do teto pra absorver o parcelamento. (241)
- Não precisa gastar o orçamento inteiro se o PC já atende; não inclui monitor novo se o atual já serve. (237, 235)
- Quando o PC ideal passa muito do orçamento: mostra assim mesmo e oferece uma alternativa (ex.: AM4 com a mesma placa forte) que respeita o teto. (243, 226)

### Observação sobre os dados
- O doc "234 - João Pedro Aguiar Dantas Oliveira" tem o texto da consultoria 233 (outro cliente). Foi marcado como lido, mas não entrou na contagem pra não contar duas vezes.

## 18/11/2026 (consultorias 168 a 207, 248 e 249)

### Plataforma AM4 x AM5
- AM4 com placa forte (RX 9070 / 9070 XT) mesmo em ~8 a 10 mil, principalmente com monitor Full HD, sem plano de upgrade ou foco em jogo de história. A diferença vai pra GPU ou fica pra um monitor QHD depois. (186, 190, 192, 195, 198)
- Cliente que já tem 32GB DDR4: fica no AM4 (5800X3D + B550) pra não reduzir a placa de vídeo pagando placa-mãe AM5 + DDR5. Em ~9 mil, mostra AM4 e AM5 lado a lado e o cliente escolhe. Nunca reduz a GPU pra caber AM5. (248, 249)
- AM5 aparece com mais firmeza a partir de ~11-12 mil, já com chipset B850 e 32GB DDR5 6000. Disse que 750-850W Gold já bastam ali, mesmo usando uma 1000W. (184, 188, 204, 206)
- AAA em QHD no AM5: prefere Ryzen 7 7700 ao 9700X e ao 7800X3D. X3D só quando há competitivo junto (9800X3D em ~12-13 mil). (184, 188, 193)
- Produtividade pesada (Docker, edição): Ryzen 9 5900XT no AM4, com B550 de VRM mais robusto e WC 360, em vez de migrar pra AM5. (177, 182)
- Compra em etapas: base AM5 (CPU + placa-mãe + 32GB) primeiro, depois GPU + fonte, SSD por último. (203)
- Estação de trabalho sem jogo (~7,5 mil): Ryzen 7 7700 com vídeo integrado, sem placa de vídeo, 32GB DDR5. (200)

### Upgrades
- Base AM4 boa (5600/5600X/5700X + B450/B550): mantém CPU e placa-mãe e troca só GPU (+ fonte, às vezes monitor). B450M com RX 9060 XT não tem perda perceptível. Sugere 5700X3D como próximo passo. (180, 185, 189, 205)
- Upgrade de trabalho com GPU boa já instalada: não mexe na placa de vídeo e põe tudo em plataforma, RAM e cooler. (178)

### Fonte
- Fonte de linha boa que o cliente já tem (600-650W) é reaproveitada mesmo com RTX 5070 ou RX 9060 XT. A Gold nova fica opcional e o SSD 1TB vem antes dela. Isso contradiz a regra de 850W pra upgrade. (185, 201, 202)
- AM4 de ~6-6,5 mil com 5060 / 9060 XT / 7600: 650W Gold ou 750W Bronze, não 850W. (169, 191, 194)
- RX 9070 XT com 750W Gold, inclusive em build de ~10 mil. (179)

### Memória, SSD e cooler
- Mais casos de 16GB DDR5 (2x8) em AM5 de ~11-12,4 mil, inclusive com 9800X3D + RX 9070 XT, por causa do preço da DDR5. 32GB DDR5 6400 entrou só acima de ~15 mil (4K). (172, 176, 168)
- SSD de 500-512GB em PCs de ~6-6,5 mil, principalmente quando o orçamento inclui periféricos ou é pra live. (169, 170, 187, 196)
- Quando o SSD 1TB nacional está caro, manda acompanhar promoção de SSD PCIe 4.0 importado. (205, 207)
- Air cooler topo em vez de water cooler em AM5 de ~10 mil, quando o cliente quer PC silencioso e sem RGB. Usa WC 240 pelo baixo ruído. (194, 199)

### Placa de vídeo e uso
- NVIDIA também pra live, gravação e edição leve (encoder NVENC), não só pra IA e Blender: RTX 5060 em ~6-6,5 mil. Também quando o cliente prefere NVIDIA. (170, 191, 196)
- AAA em AM4 de ~6,5 mil: RX 9060 XT 16GB pela VRAM. (171)

### Orçamento e compra
- Com teto de ~14 mil no cartão, montou ~10,3 mil à vista (margem de ~25%, bem acima dos ~10% de costume). (199)
- Cliente que quer receber montado e testado: indicou a configuração pelo montador de uma loja grande em vez de peças avulsas. (187)
- Placa-mãe sem Wi-Fi + adaptador USB depois, pra caber no orçamento. (170)
- Periféricos no orçamento: se precisar cortar, corta primeiro headset/teclado, nunca o PC. (196)

### Observação sobre os dados
- O doc "197" tem o mesmo texto da consultoria 198 (outro cliente no título). Foi marcado como lido, mas não entrou na contagem.
- Na 190, a placa-mãe da lista (ASUS TUF B550M-Plus) não bate com a da tabela financeira (MSI B550M PRO-VDH WiFi).

## 20/11/2026 (consultorias 128 a 167)

### Plataforma AM4 x AM5 x Intel
- Ryzen 7 5700X + B550 é a base padrão entre ~6,2 e 8,9 mil (7 de 10 docs entre 158 e 167), com RX 9060 XT 16GB, RTX 5060 ou até RX 9070 XT. (158, 161-164, 166)
- Mostrou AM4 (5700X) x AM5 (9800X3D) com a mesma RX 9060 XT e recomendou o AM4: com a mesma GPU, o FPS não acompanha os ~3,5 mil a mais. (166)
- 5700X + RX 9070 XT + 16GB DDR4 em ~8,9 mil pra competitivo acima de 200 FPS, sem X3D e sem AM5. (158)
- Pra AAA, preferiu 5700X ao 7600X e RX 9060 XT 16GB à RTX 5060 8GB, pela VRAM. (161)
- Competitivo em AM5 de ~7-8,6 mil: Ryzen 5 7600 sem X3D + RX 9060 XT 16GB, com a economia indo pra GPU e RAM. (133, 134)
- Cliente com 32GB DDR4 e 12 mil foi pro AM5 mesmo assim (7800X3D + RX 9070 XT + 32GB DDR5) por ser competitivo em QHD 360Hz, vendendo a DDR4. Contraponto à regra de ficar no AM4 quando já tem 32GB DDR4. (154)
- Intel aparece como opção: i5-14600KF + B760 DDR4 com RX 9070 XT em ~10,6 mil; i7-14700KF + B760M DDR4 quando o cliente pede Intel + NVIDIA e já tem DDR4; em upgrade, rota Intel D4 lado a lado com AM5. O algoritmo não considera Intel. (141, 144, 150)
- Ryzen 7 7700X aparece como CPU principal em AM5 de 10 a 14 mil, sempre com WC 360, mas não existe em pcideal_data.json. (128, 131, 135, 140)
- PC sem placa de vídeo com orçamento curto (~3-3,8 mil): APU Ryzen 7 5700G + B550 + 2x8GB e fonte já pensando na GPU futura; se comprar a GPU agora, troca pro 5700X. Complementa a regra da 200. (139, 149)

### Upgrades
- APU AM4 (5600G) com GPU antiga boa: prefere vender a GPU e pegar uma de nova geração (RTX 5070) mantendo a APU por enquanto, aceitando gargalo no single player. (136)
- Quem já tem X3D AM4 + 32GB DDR4: fica no AM4 com B550 nova + RX 9070 XT + fonte 850W Gold. (160)
- Quem já tem plataforma topo (9800X3D + B850 + 32GB DDR5): troca só GPU, fonte, SSD, gabinete e WC. Quem tem GPU topo (RTX 4090): troca só a plataforma. (142, 143)

### Fonte
- Reaproveita fonte boa de 650W com RTX 5070 e até fonte de 500W com 5700X + RTX 5060. (136, 137, 151)
- Fonte Bronze de entrada (650-750W) em AM4 de ~6,5-8 mil com RTX 5060 e RX 9060 XT. (146, 156, 163, 164)
- 850W Gold com RX 9070 XT + 9800X3D (inclusive em upgrade só de GPU); 700W Gold com RX 9060 XT em AM5. (133, 143, 144, 145)

### Memória e SSD
- 16GB DDR5 (2x8) com 9800X3D (~8,3 mil), com Ryzen 7 7700 + RTX 5070 (~9 mil) e até em dev pesado com Docker/VMs e teto de 15 mil (saiu ~9 mil). Contradiz 32GB como prioridade pra VMs. (129, 137, 155)
- 32GB DDR5 6000-6400 em AM5 de ~12-14,7 mil com edição/trabalho ou longevidade, mesmo com DDR5 cara; também 32GB DDR5 em AM5 de ~8,6 mil competitivo. (130, 133, 140, 145, 165)
- 16GB DDR4 mesmo num PC Intel de ~10,6 mil com RX 9070 XT. (144)
- SSD 500GB como único SSD novo num PC de ~10,4 mil com RTX 5070 Ti; mantém SSD de 240GB do cliente só pro Windows. (135, 137)

### Refrigeração e estética
- Silêncio + uso de 10-12h/dia em AM5 de ~14,5 mil: WC 360 + fans extras, dizendo que é mais silencioso que air cooler topo. Contradiz 194/199. (165)
- WC 360 barato com 5700X e 5800X3D por custo-benefício e estética. (160, 161)
- i5-14600KF tratado como processador quente: WC 240mm+ (360 na 144). (141, 144)
- Evita GPU na vertical com riser (instabilidade) e tela secundária interna; prefere WC com tela LCD e fans reversas. (132)
- Redragon Wideload Pro é o gabinete padrão (6 de 10 docs entre 148 e 157, de ~6 a ~13 mil); quando vem sem fans, adiciona 6. (148-157)

### Placa de vídeo e uso
- Live não exige NVIDIA: com ~7 mil indicou RX 9060 XT 16GB usando o encoder da AMD. Relativiza a regra de NVENC pra live. (162, 166)
- IA local: VRAM máxima (RTX 5060 Ti 16GB) e 64GB de RAM; placa-mãe premium é dinheiro mal gasto. IA/edição como uso futuro puxa pra NVIDIA (RTX 5070). (128, 153)
- Com RX 9060 XT 16GB, recomenda monitor QHD 165-180Hz até pra competitivo; Full HD desperdiça a placa. (161, 167)
- Quando o cliente pede uma GPU cara específica (RTX 5070 Ti), mostra a RX 9070 XT ao lado como opção ~1,8 mil mais barata. (131)

### Orçamento e periféricos
- Passou ~10% do teto: mostra a recomendada como opção 1 e uma versão ajustada ao teto como opção 2, sugerindo vender peças antigas. (154)
- Monitor tratado à parte do orçamento da torre em alguns casos; com periféricos no orçamento, teclado baratinho e trocar monitor 27" por 24" antes de mexer no PC. (140, 163)
- Com previsão de alta de GPU, usa a sobra pra antecipar a compra da placa. (139)

### Observação sobre os dados
- 138 é um doc vazio; 153 é análise de PC já comprado (só a troca sugerida entrou); 148 e 132 só tinham complementos sobre base que o cliente já tinha.
- Na 133 o nome do cliente no corpo é diferente do título (possível doc trocado); foi contada normalmente.
- Muitas peças indicadas não têm modelo no site (Kalkan 650/750W, CM MWE Gold 850 V3, TUF B850M-Plus, B850 Eagle, Thermaltake LA360, Dahua C910, Kootion X16 Plus, Mancer CV500L) e ficaram fora da contagem.

## 23/11/2026 (consultorias 90 a 127 + doc sem número "Fabio Sobrinho de Freitas")

### Processador e plataforma
- AM5 domina já a partir de ~R$ 4-6 mil: Ryzen 5 7600 + B650 aparece em ~R$ 5-7 mil (95, 97, 106, 109, 116), e até em ~R$ 4-5 mil sem placa de vídeo dedicada, com Ryzen 5 8600G pra uso leve (94). AM4 (5700X + B550) ficou restrito a ~R$ 4-5,7 mil ou quando reaproveita DDR4 do cliente (96, 105, 110, 114, 115).
- Foco FPS com R$ 8-10 mil muitas vezes vai de Ryzen 5 7600/7600X (sem X3D) e põe o dinheiro na RTX 5070 (117, 119, 125, 126); mostra o 7600X como "opção 2" mais barata do 7800X3D com o resto igual (121). Contradiz X3D pra FPS.
- ~R$ 14 mil pra QHD/4K: Ryzen 7 7700 (sem X3D) + RTX 5070 Ti (doc sem número).
- Quando o cliente já tem GPU forte (RX 7900 XT, RX 9060 XT), monta só a base AM5 e não gasta o orçamento todo (102, 111).
- Com sobra de orçamento sem GPU, prioriza 7800X3D + WC 360 e deixa a placa de vídeo pra depois (122) ou bota GPU de entrada (RTX 5060) com o X3D (123).
- PC de escritório/PDV (~R$ 2 mil): APU AM4 5600GT + A520, 16GB num pente só, fonte 400W. (113)

### Memória
- 32GB DDR5 6000 virou padrão a partir de ~R$ 6-7 mil (97, 98, 106, 109, 120, 125, 126), inclusive em ~R$ 4-5 mil sem GPU (94) e em upgrade de ~R$ 3,2 mil (91). Ainda há 16GB DDR5 (2x8) em ~R$ 7 mil (112, 116).

### Fonte e refrigeração
- Fonte 750W Gold (ATX 3.1) quase sempre, mesmo com GPU de consumo baixo e orçamento de ~R$ 4 mil (110, 114, 116); 850W Gold com RTX 5060 (112) e RTX 5070 (125, 126). Exceções: 500W Bronze com 7600 + RTX 5060 (97), 600W White com 5700X + RTX 5060 (96).
- 9800X3D com air cooler de 120mm (AK400) em ~R$ 10 mil (103), mas WC 360 com o 7800X3D/9800X3D em outros (100, 107, 108, 121, 122, 123).

### Placa de vídeo e uso
- Edição de vídeo com orçamento curto: prefere NVIDIA (RTX 5060) por CUDA (96); produção musical sem GPU dedicada usa 8600G (94).
- Entre GPU melhor e periféricos/mesa/cadeira, recomenda cortar os acessórios e subir pra RTX 5070 (119).
- Build Intel (i5-14600K + B760 + RX 9070 XT) só a pedido do cliente ou quando ele já tem o processador (99, 124).

### Observação sobre os dados
- 92 e o rascunho "108 (INCOMPLETO)" estão vazios; contados como lidos, sem peças. O doc sem número "Fabio Sobrinho de Freitas" (~R$ 14 mil) é diferente da 115 (mesmo nome, ~R$ 4 mil) e foi contado à parte.
- O conector do Drive devolveu o texto truncado no fim de vários docs; peças e frases vieram das partes lidas.
- Muitas peças sem modelo no site: Kalkan Delta 360, Gamemax GX-750, XPG Lancer DDR5 2x16GB CL30, Corsair RM750x Shift, CM MWE Gold 850 V3, TUF B850M-Plus, B650M Aorus Elite, Adata Legend 710, Patriot P300, Husky DDR5, Mancer CV500L.


## 27/11/2026 (consultorias 250 a 252, 53 a 89 e 34-2)

### Processador e plataforma
- AM5 domina a partir de ~R$ 4,5 mil, inclusive quando a GPU fica pra depois: monta com processador com vídeo integrado (8600G, 8700G, 7600X) e explica que AM4 com 5700X não liga sem placa de vídeo (62, 80, 85, 252). Com foco em trabalho/IA (~R$ 6,5 mil), prefere 8700G + 32GB a uma GPU de entrada (252).
- AM4 (5700X + B550) só quando reaproveita DDR4/fonte do cliente ou quando a GPU nova não caberia no AM5: ~R$ 4 mil com RX 7600 (68-Lucas), ~R$ 5,2-5,7 mil (79), GPU forte já comprada (64, 65). Cliente com 5800X3D no AM4 não migra (251).
- Passa um pouco do orçamento pra entrar no AM5 em vez de AM4 com ~R$ 6,5 mil (72).
- X3D: entre 7800X3D e 9800X3D pega o que estiver mais barato (57, 58, 70); em 4K/60 não usa X3D e põe tudo na GPU (87). FPS competitivo com ~R$ 8 mil vai de 7600X + RTX 5060 Ti 16GB (56) — de novo sem X3D.
- Ryzen 7 7700/7700X (sem X3D) aparece bastante em ~R$ 6-12 mil (59, 60, 63, 69, 71, 78, 83, 84, 87). Em CPU de 8 núcleos sem cooler, evita o box e põe WC 360 barato (69).
- Uso profissional pesado (3D/Houdini, processamento): Ryzen 9 7950X, até 64GB de RAM, com GPU modesta ou sem GPU (86, 88). Sobe pra Ryzen 9/X670E só quando a diferença de preço é pequena (61).

### Memória
- 32GB DDR5 é padrão em praticamente tudo, inclusive ~R$ 4-5 mil sem GPU (80, 85). DDR5 6400 aparece muito, às vezes mais barata que 6000 (53, 56-60). 16GB só em AM4 com DDR4 (64, 68-Lucas, 79) e um AM5 apertado (62).

### Fonte e refrigeração
- Fonte 700W Gold mesmo com RTX 5070 / 5070 Ti (68-Dennis, 77); 800-850W Gold (PCIe 5.0/ATX 3.0) a partir de ~R$ 8 mil ou com GPU forte (58, 61, 63, 83, 87). 500W White só em PC sem GPU (80).
- Water cooler 360mm vira padrão a partir de ~R$ 4,6 mil, mesmo com Ryzen 5 7600X (56, 62); 240mm só em gabinete Mini ITX (63); 420mm em Ryzen 9 profissional (88).

### Placa de vídeo e uso
- Com sobra de orçamento, sobe primeiro a GPU (5060 Ti → 5070, 5070 Ti → 5080) e depois o SSD (56, 58). RTX 5090 considerada exagero pra jogos (58).
- Pra Full HD competitivo, prefere RX 9060 XT 16GB + monitor 240Hz em vez de RTX 5070 sem monitor (57).
- Render 3D (V-Ray/CUDA) → NVIDIA (89). Monitor: sugere Quad HD em vez de 4K pela longevidade (251, 65).

### Observação sobre os dados
- 55 veio vazio do Drive (contado como lido, sem peças). 76 é orçamento em euros só com lista de peças. 71 não tem preços. Vários docs vieram truncados no fim pelo conector.
- Peças frequentes sem modelo no site: Kalkan Asgard (gabinete), Ryzen 7 8700G, Ryzen 9 7950X/7900, B850M, X670E, B650I ITX, DDR5 6400 2x16, WC 420mm e 240mm, RX 7800 XT, RTX 5080.


## 30/11/2026 (consultorias 15 a 52, menos 34-2 e 53+; inclui "Lucas" e "Ronne" sem número — docs de mai-ago/2025)

### Processador e plataforma
- Mesmo nessas consultorias mais antigas, AM5 já aparece a partir de ~R$ 5 mil: Ryzen 5 7600 + RX 7600/RTX 5060 com ~R$ 5-5,7 mil (17, 21, 42, 43). Com ~R$ 7 mil pra edição, diz que AM4 "não vale mais a pena" e vai de 7700 + RX 7600 (40); com ~R$ 8 mil, AM5 direto (27).
- AM4 nessa época: 5700X + RX 7600 em PC completo com monitor a ~R$ 5,7-6,2 mil (34, 50) e upgrades de quem já tem AM4 (52). Na consultoria "Lucas" (~R$ 8 mil, 32GB pra programação) escolheu AM4 por causa do preço da DDR5 — regra que as consultorias mais novas (27/11) já não seguem.
- Entrada pura: Ryzen 5 5500 + A520 + RX 7600 + monitor 144Hz por ~R$ 4,6 mil no cartão (15).
- Ryzen 7 7700 é o padrão de R$ 7 a 15 mil (37-40, 46, 48, 51...). Prefere o 7700 ao X3D quando o foco é qualidade gráfica/Quad HD ou o orçamento aperta (32, 39, 46, 47, 22). X3D só quando o cliente já quer e o orçamento sobra (19, 25, 30).
- Ryzen 9 7900 (12 núcleos) quando o preço fica a ~R$ 300-400 do 7700 e o uso tem produtividade (41, 44, 45, 49). Pra uso só de trabalho multitarefa, Ryzen 9 sem X3D (35).
- Evita Intel em todas (51: "esquece Intel").
- B850 no lugar da B650 numa montagem de ~R$ 12 mil porque "a B650 foi descontinuada" (51).

### Memória
- 32GB DDR5 é padrão; 16GB DDR5 só em AM5 apertado (17, 26). 64GB pra produtividade pesada/VMs (18, 16, 35, 41). Orienta vender módulo único e comprar kit fechado 2x em vez de completar (43).

### Fonte, refrigeração e gabinete
- Fonte 700W Gold (Gamemax GX700) é o padrão até RTX 5070 Ti (30, 39); 850W Gold PCIe 5.0 com RTX 5070/5080 em orçamentos maiores (19, 44, 45, 51). 600W White/Bronze só no AM4/AM5 de entrada (34, 42).
- Water cooler 360mm de entrada (DeepCool LE360, Kalkan Delta 360, Gamdias GL360) quase sempre a partir de ~R$ 6 mil; com orçamento apertado, deixa o cooler box e sugere o WC depois (26, 36, 43).
- Gabinete Redragon Wideload Pro é o mais indicado; Mancer CV100 nas montagens mais baratas.

### Placa de vídeo
- Pede no mínimo 10-12GB de VRAM pra quem pensa em Quad HD (38, 43, 48); upgrade de GPU só se ganhar 40%+ (31). Pra trabalho com vários monitores, conta as saídas de vídeo (35, 37, 41).

### Observação sobre os dados
- Peças frequentes sem modelo no site: Gamemax GX750/GX850 Pro, Mancer CV500L, TeamGroup T-Force Delta DDR5 2x16 6000, Kingston NV2 1TB, ASUS TUF B650M-Plus, Corsair RM850e, RX 7700 XT, RX 7800 XT, Ryzen 9 9950, Kalkan Iota 360, Juhor DDR5.
- Várias consultorias deram duas opções de GPU/CPU; contei só a recomendada (ou as duas quando ele não indicou preferência, como na 33). Vários docs vieram truncados no fim pelo conector.


## 02/12/2026 (consultoria 253 + as últimas sem número/antigas: 13, 14, Alan, Renan, Matheus Batista, Matheus Pedroso, Ivson, Matheus Dal Pra, Vinicius, Eduardo Sousa, Eduardo Cortes, Edison — mai-jun/2025)

### Processador e plataforma
- 253 (nov/2026, R$ 10 mil com monitor QHD, foco competitivo + campanha + live): voltou pro AM4 com **Ryzen 7 5800X3D + RX 9060 XT 16GB + 16GB DDR4**, por causa do preço da DDR5, e deixou ~R$ 1 mil de margem pra oscilação de preço. Contradiz as consultorias de 27/11, que já iam de AM5 nessa faixa. Vale conferir se o site, com DDR5 cara, deveria preferir AM4 X3D até ~R$ 8 mil só de PC.
- Nas antigas (mai-jun/2025) o Ryzen 5 7600 era o "xodó do AM5" a partir de ~R$ 5,7 mil (13, Matheus Batista) e chegou a ser sugerido no lugar do 5700X "por FPS" (Edison). Com orçamento ≥ R$ 11 mil, sobe do 7600 pro 7700 pela longevidade (14).
- Prefere 7700 + RTX 5070 a 7800X3D + RTX 5060 no mesmo dinheiro (Renan) — confirma a regra "GPU antes de X3D".
- Ryzen 5 5500 + A520 só em entrada/upgrade barato (Alan, Vinicius); diz que B550 não compensa com o 5500 (fica em PCIe 3.0 de qualquer jeito).
- Recusa kit Xeon e processador com iGPU (8600G) quando vai ter placa dedicada (Vinicius, Matheus Batista).

### Placa de vídeo, memória e refrigeração
- Mínimo de 16GB de VRAM pra QHD dentro de R$ 10 mil (253). Em upgrade só de GPU com ~R$ 3 mil, foi de RX 7700 XT (Eduardo Sousa) — peça que o site não tem.
- 16GB DDR4 no AM4 de R$ 10 mil, com recomendação de subir pra 32GB se for fazer live (253).
- Ryzen 7 7700 com cooler box no começo e air cooler (AK400) depois, em vez de water cooler, quando o orçamento aperta (Eduardo Cortes, Renan).
- Water cooler: pede marca reconhecida (Cooler Master, Corsair, DeepCool, Lian Li, NZXT, MSI, ASUS), nada de marca barata (Matheus Pedroso).

### Periféricos
- Ordem de prioridade: monitor > mouse > headset > teclado; teclado mecânico com fio (sem fio não compensa); orçamento de ~R$ 600-650 pros três (253). No primeiro PC, chegou a priorizar periféricos sem fio em vez de subir a GPU (13).

### Observação sobre os dados
- Com esta execução, todas as consultorias da pasta foram lidas (253 de 253).
- Peças sem modelo no site: Ryzen 5 5600 (sem X), ASUS Prime A520M-K, ASUS TUF B650M-Plus/B650M-E sem WiFi, MSI MAG A850GL, Corsair RM750e, Gabinete Redragon Wideload Lite, Montech X3, RX 7700 XT, RX 6700 XT, Kingston NV2, Kingston Fury Beast DDR5 2x16 5600, XPG Lancer DDR5 2x16.
- Contei as duas opções quando ele deu as duas com preço e sem preferência clara (14: 7600 e 7700; Renan: 7800X3D+5060 e 7700+5070). Ivson e Eduardo Sousa (só GPU fora do catálogo) não somaram peças.


## 04/12/2026 (consultoria 254)

### Processador e plataforma
- 254 (R$ 6.000-6.600 no PIX, AAA + competitivo + programação, Full HD): montou AM4 e AM5 lado a lado e recomendou o **AM4 (Ryzen 7 5700X + RTX 5060 + 16GB DDR4)** em vez do AM5 (Ryzen 5 7500F + RX 7600 + 16GB DDR5). Motivo: a DDR5 custava quase 3x a DDR4 pelos mesmos 16GB e tirava dinheiro da placa de vídeo. Confirma a regra da 253: com DDR5 cara, AM4 até ~R$ 6,5 mil (e talvez mais) dá mais FPS. Vale o site comparar o custo total da plataforma antes de escolher AM5 nessa faixa.
- Evita o **Ryzen 5 8400F**: menos cache L3 e menos linhas PCIe pra placa de vídeo que o 7500F. Se o site tiver o 8400F, preferir o 7500F no AM5 de entrada.
- Evita PC pronto com **um único pente de memória**; sempre dual channel.

### Upgrade e orçamento
- Quando o cliente já tem SSD, pode deixar o NVMe de 1TB pra depois e usar o que já tem pra caber no orçamento.
- Ordem de upgrade sugerida no AM4: SSD → 32GB de RAM → placa de vídeo (só quando precisar e tiver promoção).
- Não conta com upgrade futuro de GPU pra corrigir placa fraca agora (rejeitou a opção AM5 com RX 7600 por isso).

### Observação sobre os dados
- Contei só a opção recomendada (AM4). Todas as peças dela têm modelo no site.


## 09/12/2026 (consultoria 255)

### Processador e plataforma
- 255 (upgrade de ~R$ 8.000, AAA em QHD futuro + lives, cliente já tem fonte 850W, SSD 1TB e 32GB DDR4): montou AM4 (**Ryzen 7 5800X3D** + B550M Aorus Elite + RTX 5060 Ti 16GB, reaproveitando os 32GB DDR4) e AM5 (Ryzen 7 9700X + B650M + 16GB DDR5 + mesma GPU) e recomendou o **AM4**. O AM5 saía quase R$ 1.000 mais caro, estourava o orçamento e ficava com metade da RAM. Terceira consultoria seguida confirmando: com DDR5 cara, AM4 ganha até uns R$ 8 mil, ainda mais quando o cliente já tem DDR4. Vale o site considerar o AM4 com X3D nessa faixa quando o usuário informa que já tem memória DDR4.
- Preferiu trocar a placa de vídeo (RX 7600 8GB → RTX 5060 Ti 16GB) em vez de montar um AM5 mais forte (até com 9800X3D) mantendo a GPU antiga: pra AAA em QHD, GPU primeiro.
- No AM5 com Ryzen 7 9700X, usou water cooler 360mm mais barato (eficiência do processador); no 5800X3D, um 360mm um pouco melhor.

### Placa de vídeo
- Pra live, preferiu NVIDIA (NVENC) à RX 9060 XT 16GB, a não ser que a AMD esteja bem mais barata.
- Sugere vender a placa antiga depois do upgrade e usar o dinheiro num monitor QHD 27" (citou Samsung Odyssey G5 e AOC Q27G4F).

### Observação sobre os dados
- Contei só a opção recomendada (AM4): 5800X3D, Gigabyte Aorus Elite B550M, RTX 5060 Ti 16GB, Thermalright TR-CMV-360-WH-ARGB e Kalkan Asgard. Monitores citados só como "pra acompanhar" não foram contados.


## 25/12/2026 (consultorias 256 e 257)

### Processador e plataforma
- 257 (R$ 9.000 no cartão só o PC, programação + jogos, quer durar ~10 anos, sem DDR4 em casa): foi de **AM5** com Ryzen 5 7600X + B650M com Wi-Fi + 16GB DDR5 (2x8) + RX 9060 XT 16GB. Sem memória DDR4 pra reaproveitar e com foco em longevidade, AM5 ganha nessa faixa, mesmo com DDR5 cara. Reforça a regra das consultorias anteriores: AM4 só leva vantagem até ~R$ 8 mil quando o cliente já tem DDR4.
- 257: compra em **duas etapas** quando o limite do cartão é menor que o orçamento: base primeiro (processador com vídeo integrado, placa-mãe, memória, fonte, cooler, gabinete) e a placa de vídeo depois, no preço normal do mês. O site pode oferecer esse modo "comprar em etapas" quando o usuário informa limite menor que o orçamento.
- 257: comparou com Intel Core Ultra 5 250K Plus e descartou pelo soquete LGA1851 sem futuro, mesmo com mais núcleos.
- 256 (R$ 10.000 no cartão, upgrade de Ryzen 9 5900X + X570 + 16GB DDR4 3600 + water 360, só jogo competitivo em Full HD): manteve **AM4** e trocou o 5900X por **Ryzen 7 5800X3D**, mais RX 9070 e fonte 850W. O AM5 (7800X3D + B650M + DDR5) só cabia rebaixando a GPU pra RX 9060 XT. Mesmo com R$ 10 mil, quando a base AM4 é boa e o cliente não pretende fazer upgrade, ele fica no AM4.
- 256: com prioridade em FPS em Full HD, preferiu trocar processador (5900X → 5800X3D) + RX 9070 a manter o 5900X e pôr tudo numa RX 9070 XT.

### Placa de vídeo
- Evita placa de 8GB ("já sofre em jogo novo"); RX 9060 XT 16GB é o piso pra quem quer durar.
- Pra ultrawide 34" (3440x1440), recomenda subir pra RX 9070 se a parcela couber.
- Regra de prioridade: "se apertar no caminho, o que espera é o processador, nunca a placa de vídeo".

### Fonte
- Usou 850W Gold (XPG Core Reactor II VE) tanto com RX 9060 XT quanto com RX 9070, pensando em upgrade de GPU. Trocou uma 650W considerada "no limite" pra RX 9070.

### Monitor
- Monitor fora do orçamento do PC quando o cliente marca só o PC; entra por último, depois da placa de vídeo. Pergunta os Hz do monitor antes de investir pesado em FPS (60/75 Hz não aproveita).

### Observação sobre os dados
- 256 e 257 estão em PDF na pasta (não Google Docs); foram lidos e processados normalmente.
- 257: contei a Opção 1 (RX 9060 XT 16GB) e a base. Memória DDR5 sem marca definida e monitor de referência não foram contados. A placa-mãe é a variante WiFi da ASUS B650M-AYW; contei em "Placa-mãe ASUS AYW B650M", que é o nome no pcideal_data.json (a contagem já tinha uma entrada "Placa-mãe ASUS AYW B650M WiFi" de execuções anteriores, que não existe no site hoje).
- 256: contei 5800X3D, RX 9070 e fonte XPG 850W (Opção 1). Peças reaproveitadas não contam.
