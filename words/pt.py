"""As palavras próprias das páginas de lista, em português: build.py's
guide() puts each under its page's grid; the keys and the syntax are as in
en.py."""

PAGES = {
    "christmas": """
## Como colocar uma árvore de Natal no seu Garmin

Instale [[gran]] pelo app Connect IQ Store no celular e escolha-o no relógio: um pinheiro cujas 24 luzes você acende com os seus passos, com uma estrela na sua meta. [[garmin-christmas-tree-watch-face|Como colocar uma árvore de Natal no seu Garmin]] explica passo a passo, e depois do Natal [[garmin-new-year-countdown-watch-face|os mostradores com contagem para o Ano Novo]] assumem.

## A contagem regressiva para o Natal

A maioria destes mostradores conta os dias até o Natal. [[gran]] os mostra debaixo da árvore, ao lado dos presentes; [[tomte]], [[snemand]], [[julnatt]] e [[glob]] dão à contagem um dado próprio: um pacotinho e os dias que faltam. Gran, Tomte e Snemand também contam até a véspera de Natal ou a véspera de Ano-Novo, e em Tomte, Snemand, Julnatt e Glob outro dado pode ocupar o lugar da contagem depois das festas.

## Uma imagem, e uma hora que se lê

[[tomte]] é um Papai Noel rindo ao lado de uma hora grande e clara; [[snemand]], uma família de bonecos de neve com cachecóis vermelhos. [[julnatt]] põe números grandes sobre uma enorme árvore de Natal iluminada numa praça coberta de neve, e [[glob]] guarda numa bola de neve uma casinha nevada e o trenó do Papai Noel. Cada algarismo tem um contorno escuro, para a hora ficar nítida sobre as luzes e a neve.

## Mostradores que se enchem enquanto você se move

[[gran]] acende uma a uma as 24 lâmpadas da sua árvore à medida que os passos se somam, e a estrela quando você chega à meta. [[kofta]] veste o relógio com um suéter de Natal nórdico cuja faixa de renas se tricota sozinha, ponto a ponto, enquanto você caminha.

## Experimente primeiro

[[glob]] tem uma edição de teste gratuita: instale-a pela Connect IQ Store e o mostrador completo funciona por dois dias antes de você decidir. A [[help#install|página de ajuda]] (em inglês) mostra como instalar um mostrador.
""",

    "big-numbers": """
## Feitos para ler num relance

Estes mostradores põem a hora em primeiro lugar, em algarismos tão grandes quanto a tela redonda permite: correndo, sob sol forte, do outro lado da sala ou de manhã antes de pôr os óculos. Diferem no que mostram além da hora.

## Os maiores algarismos

[[siffra]], [[stor]] e [[klar]] empilham as horas sobre os minutos, para que cada algarismo possa ter o dobro da altura que uma só linha permite. [[gitter]] põe a mesma pilha numa grade suíça. [[rad]] e [[tavla]] mantêm a hora numa linha em algarismos grandes, com dados em letra grande por baixo.

## Números grandes e os seus dados

[[knut]], [[kol]] e [[datum]] juntam uma hora grande a muitos dados: frequência cardíaca, passos, Body Battery, o tempo e mais. [[ringar]] acrescenta três anéis de metas, tranquilos.

## Analógico e relógio do dia

[[visare]] é um mostrador analógico com doze números grandes e dois ponteiros impossíveis de confundir. [[dag]] escreve o dia da semana por extenso e diz se é manhã, tarde, noitinha ou noite.

## Em cada tela

Numa tela MIP (memory-in-pixel), que se lê melhor à luz do dia, um algarismo escuro sobre fundo claro costuma ser o mais nítido: é assim que [[klar]] o desenha ali, e [[stor]] tem um tema Paper. Em AMOLED os algarismos são brancos ou coloridos sobre preto.
""",

    "data": """
## Tudo o que você consulta, num só mostrador

Um mostrador de dados põe à volta da hora os números que você olha o dia todo: frequência cardíaca, passos, Body Battery, stress, o tempo com a máxima e a mínima do dia, nascer e pôr do sol, calorias, andares, altitude e, nos relógios mais novos, VO2 máx. e pontuação do sono. Na maioria destes mostradores, cada espaço é escolhido entre até vinte fontes, ou fica vazio.

## Quantos dados

[[datum]] mostra doze, [[lage]] catorze, e cada número do Lage Pro diz também se está bem: à frente do seu ritmo ou atrás dele. [[karta]] põe oito sobre um mapa topográfico escuro, [[logg]] sete linhas, cada uma com uma barra ou uma curva das últimas duas horas, e [[knut]] seis com dois indicadores de meta e o número da semana.

## Legíveis à distância do braço

[[ruta]] dá a cada dado um bloco de cor forte, com o número tão grande quanto o bloco permite, e [[tavla]] e [[rad]] escrevem os seus em letra grande. [[dygn]] desenha o seu dia como um anel de 24 horas aceso do nascer ao pôr do sol; [[prognos]] faz da temperatura das próximas doze horas a crista de uma colina.

## Toque num dado

Na maioria destes mostradores, num relógio com tela tátil, mantenha um dado pressionado para abri-lo por inteiro no relógio, ou a data para abrir o seu calendário.
""",

    "instinct": """
## Mostradores para o Instinct preto e branco

Os Garmin Instinct 3 Solar e Instinct E têm uma tela própria: preto e branco, com uma pequena janela redonda no canto superior direito. Poucos mostradores são desenhados para ela. Estes são, e cada um também funciona nos relógios redondos coloridos.

## O que cada um faz

[[kol]] é um painel de dados tático sobre carbono trançado: uma hora muito grande, dois indicadores em arco, cinco dados e uma barra de meta. [[gitter]] põe horas pesadas sobre os minutos numa grade suíça de seis colunas, com três dados nas suas células. [[flyg]] é um altímetro de avião com ponteiros largos, com a altitude e a pressão nas suas janelas.

## A janela redonda

Nenhum é um mostrador colorido encolhido à força: cada um é redesenhado para a tela preto e branco, e cada um dá uma função à janela redonda. Kol mostra nela a frequência cardíaca num anel, Gitter os segundos, e em Flyg ela vira o tambor de altitude do altímetro. Escolha escuro sobre claro ou claro sobre preto.

## Experimente primeiro

Cada um tem uma edição de teste gratuita na Connect IQ Store: o mostrador completo por dois dias, no seu próprio relógio, antes de comprar.

## Como baixar um mostrador num Instinct 3

Abra o app Connect IQ Store no celular com o seu Instinct selecionado no topo, procure Kol, Gitter ou Flyg e escolha Instalar: cada um tem uma edição de teste gratuita ao lado da paga. No relógio, mantenha pressionado o botão Menu, escolha Mostrador e selecione-o. [[garmin-instinct-watch-faces|Mostradores para o Garmin Instinct]] diz em quais Instinct cada um funciona.
""",

    "halloween": """
## Abóboras, um cemitério e a lua

[[lykt]] transforma o mostrador inteiro numa abóbora esculpida: a hora é o seu sorriso, cada olho leva um dado e o nariz se enche com a sua Body Battery. [[pumpa]] é um campo de abóboras ao entardecer cujas sete lanternas se acendem uma a uma à medida que os passos se somam. [[dimma]] é um cemitério ao luar onde a névoa se levanta à medida que a sua Body Battery se enche.

## Escolha a noite

Lykt vem em cinco abóboras: laranja clássica, uma abóbora-fantasma branca com um brilho azul e frio, vermelho brasa, verde veneno e uma abóbora preta da meia-noite. O campo de Pumpa pode ficar ao entardecer ou passar a geada, ouro da colheita, noite ou lua de sangue, ou deixar o céu seguir o sol. A noite de Dimma pode ser limpa, de lua de sangue, a hora das bruxas, névoa ou a hora azul.

## Todos gratuitos

Os três são gratuitos na Connect IQ Store. A lua de Pumpa e de Dimma mostra a sua fase real, por isso continuam a fazer sentido muito depois de outubro.
""",

    "digital": """
## A hora em algarismos, e o seu dia à volta

Os mostradores digitais escrevem a hora em algarismos e constroem o resto com os seus dados. Uns buscam a leitura num relance; outros, ver tudo de uma vez.

## Grandes e claros

[[rad]] e [[tavla]] põem a hora numa linha em algarismos grandes, com dados em letra grande por baixo. [[kol]] é um painel tático com uma hora muito grande, e também funciona no Instinct preto e branco.

## Muitos dados

[[datum]] mostra doze dados, [[lage]] catorze dizendo se cada um está bem, [[karta]] oito sobre um mapa topográfico e [[knut]] seis com indicadores de meta. [[ruta]] dá a cada um um bloco de cor forte, [[blackline]] acrescenta uma fita de rumo de bússola, e [[kurva]] traça as últimas horas de frequência cardíaca, Body Battery, stress e pressão.

## O dia e o tempo

[[dygn]] desenha o dia como um anel de 24 horas aceso do nascer ao pôr do sol, e [[prognos]] transforma a previsão das próximas doze horas numa paisagem.

## Corridas

[[varv]] é uma tela de cronometragem de corrida cujos setores ficam roxos quando as metas são cumpridas, e [[ratt]] o centro de um volante de corrida com quinze luzes de troca de marcha que acendem com os seus passos.
""",

    "fun": """
## Mostradores que fazem algo quando você se move

Os mostradores divertidos transformam o seu dia numa imagem que muda. Caminhe e algo acontece: [[raket]] leva um foguete da Terra à Lua e o pousa na sua meta de passos, e em [[bana]] um carro dá a volta ao circuito uma vez por hora. Em [[klotter]], uma página de caderno rabiscada vai sendo colorida à medida que as suas metas se enchem.

## Natal

Aqui vive a maioria dos mostradores de Natal: o Papai Noel em [[tomte]], uma família de bonecos de neve em [[snemand]], uma bola de neve em [[glob]], uma árvore iluminada sobre uma praça em [[julnatt]], uma árvore cujas luzes se enchem com os seus passos em [[gran]] e um suéter de Natal tricotado em [[kofta]]. Veja todos na [[christmas|página de Natal]].

## Halloween

[[lykt]] é uma abóbora esculpida em que cada buraco tem uma função, e [[pumpa]] um campo de abóboras que se ilumina enquanto você caminha. Os dois são gratuitos.
""",

    "nature": """
## Uma paisagem que segue o seu dia

Nos mostradores de natureza a imagem são os seus dados, e você a lê como lê a paisagem real. Em [[fjell]] os picos são rocha nua ao café da manhã, e a linha de neve desce a montanha à medida que a sua meta de passos se enche. Em [[blom]] dezoito flores de cerejeira se fecham a partir das pontas à medida que o dia gasta a sua Body Battery, e cada uma deixa cair uma pétala na grama. [[eng]] é um campo de lavanda e [[lov]] um ramo de bordo no outono, ambos seguem a sua Body Battery, e [[krans]] é uma grinalda de doze flores que se abrem uma a uma enquanto você caminha.

## Um céu que segue o sol

Fjell, Blom, Eng e Löv pintam o céu da cor da hora: a aurora depois do nascer do sol, azul durante o dia, o crepúsculo antes do pôr do sol e uma noite estrelada depois. Ou mantenha um só céu o dia todo.

## Luz

[[gren]], [[ormbunke]] e [[dyning]] são fractais de luz: uma árvore de brasas, uma samambaia verde e uma onda turquesa, cada um ao lado de uma coluna limpa com a hora, a data e quatro dados à sua escolha. [[norrsken]] põe números grandes e fáceis de ler sobre a aurora boreal acima de montanhas nevadas, com um contorno escuro para continuarem nítidos sobre a cortina de luz mais intensa.
""",

    "analog": """
## Os ponteiros, e o que há entre eles

Os mostradores analógicos mantêm os ponteiros e acrescentam o que um smartwatch sabe. [[atelier]] é um relógio clássico de gala com mostrador guilhochê raiado, três contadores e uma janela de dia e data, e [[matare]] um painel de instrumentos com três indicadores com escalas e agulhas, quatro dados nos cantos e ponteiros contornados que se leem por cima de tudo.

## Fácil de ler

[[visare]] é feito para ler sem óculos: doze números grandes no estilo das placas de trânsito e dois ponteiros que você nunca vai confundir, o das horas curto, largo e branco, o dos minutos longo e colorido.

## Cada um com a sua história

[[parla]] é madrepérola e ouro rosa, com pedras lapidadas nas horas e uma pérola que avança até a sua meta de passos. [[natt]] é gótico, com ponteiros de osso, letra gótica e a lua na sua fase real numa janela às seis. [[frost]] tem um mostrador de gelo com geada na borda e um floco de neve que cresce com os seus passos. [[dack]] é desenhado como uma roda de corrida cuja faixa do pneu se enche com os seus passos, e [[flyg]] é um altímetro de avião, com a altitude e a pressão nas suas janelas, que também funciona no Instinct preto e branco.
""",

    "simple": """
## A hora, e pouco mais

Os mostradores simples mostram a hora em grande e tiram todo o resto do caminho. [[klar]] empilha horas pesadas sobre os minutos, para que os algarismos possam ter o dobro da altura que uma só linha permite, com um dado de cada lado e nada mais. Nas telas MIP é preto sobre branco, o que melhor se lê à luz do dia; uma configuração inverte isso.

[[stor]] faz cada algarismo com quase um terço da altura da tela, branco sobre preto ou escuro no tema branco Paper, para lê-lo do outro lado da sala antes de pôr os óculos. Uma barra fina entre as linhas se enche com os seus passos, de modo que o progresso se vê sem ler nada.

## Detalhes tranquilos

[[ringar]] rodeia uma hora grande e calma com três anéis de metas, cada um identificado na sua própria cor, para se saber qual é qual. [[gitter]] põe horas pesadas sobre os minutos numa grade suíça de seis colunas, com três dados nas células, e também funciona no Instinct preto e branco.
""",

    "geek": """
## Para quem lê código

[[kod]] mostra a hora como um diff: o minuto que acabou de passar removido numa linha vermelha, o atual adicionado numa verde, e os seus dados como linhas de lista que ficam verdes quando a meta é cumprida. [[tanke]] é um terminal que está sempre pensando: ao lado de um spinner aparece um verbo novo a cada minuto, e as suas metas pendem dele como uma lista de tarefas que se marca sozinha.

## Dados à moda do terminal

[[logg]] escreve sob a hora sete linhas de dados numa fonte monoespaçada, cada uma com uma barra de dez células rumo à meta ou as últimas duas horas como curva, sobre um prompt com um cursor parado. O cursor não pisca, tal como o de Tanke: piscar acordaria o relógio a cada segundo.

## O HUD de um jogo

[[stad]] é o HUD de um jogo de mundo aberto sobre o mapa de uma cidade inventada: cinco estrelas para o seu stress, os seus passos como dinheiro, barras de saúde e armadura para Body Battery e bateria, e uma seta de jogador que aponta para o minuto.
""",

    "stylish": """
## Mostradores para usar

Nos mostradores elegantes, o visual conta tanto quanto o que mostram. [[glimt]] cumprimenta você, de bom dia a boa noite conforme a hora, num degradê do azul ao rosa passando pelo violeta, com os seus passos enchendo um arco das mesmas cores na borda e quatro dados em etiquetas arredondadas.

[[horisont]] faz nascer um planeta escuro sobre o mostrador. O seu horizonte é uma fina linha de luz que se acende a partir da esquerda à medida que os passos se somam, com um clarão na ponta como um nascer do sol visto da órbita, sob a hora numa letra larga e pesada.

[[stjarna]] desenha a sua constelação do zodíaco com as estrelas reais, cada uma no seu lugar e com o seu brilho verdadeiros. As estrelas são a sua Body Battery e se apagam uma a uma à medida que o dia a gasta, e ao lado da data a lua mostra a sua fase real.

## Grátis

[[vila]] é a tela que um leitor de livros digitais mostra em repouso: uma hora grande em letra serifada sobre uma ampulheta gravada cuja areia corre enquanto você caminha. É gratuito na Connect IQ Store.
""",

    "fantasy": """
## Histórias no pulso

Os mostradores de fantasia contam uma pequena história ao longo do seu dia. Em [[vik]], uma baía do norte ao entardecer sob os ramos da árvore do mundo, um barco viking de vela listrada parte de manhã da margem oeste e atravessa a água a remo à medida que os seus passos chegam, até aportar na sua meta.

[[skold]] é um escudo viking redondo de tábuas de carvalho com aro de ferro. As 24 runas do futhark antigo estão gravadas na sua borda e brilham uma a uma como brasas à medida que os passos enchem a meta, até a borda inteira arder. Escolha carvalho nu ou uma pintura sangue, corvo, geada ou musgo.

[[dimma]] é um cemitério numa colina à noite, onde um banco de névoa cobre cada lápide quando você está esgotado e se levanta à medida que a sua Body Battery recupera. A sua lua mostra a fase real. Dimma é gratuito.
""",

    "retro": """
## Tecnologia antiga, relógio novo

[[artefact]] é um instrumento antigo numa caixa torneada: quatro tubos Nixie com os cátodos apagados visíveis atrás de cada algarismo, dois-pontos de néon que pulsam a cada segundo, um VU meter cuja agulha segue a sua meta de passos e lâmpadas de néon para o telefone, as mensagens, o alarme e o modo Não incomodar. Cinco cores de tubo e três acabamentos de caixa.

[[kust]] escreve a hora em tubos de néon brilhantes sobre uma costa ao pôr do sol, com palmeiras dos dois lados, e o seu sol afunda no mar à medida que os passos enchem a meta.

[[hoppa]] é um nível de um jogo em pixel art: um gato ruivo de cachecol vermelho corre até a bandeira enquanto você caminha, pegando moedas, e cinco corações acima dele são a sua Body Battery. Cumpra a meta e a bandeira sobe. Os algarismos são construídos bloco a bloco para cada tela, por isso ficam perfeitamente nítidos.
""",

    "utility": """
## Mostradores que fazem bem uma só coisa

[[siffra]] mostra a hora tão grande quanto cabe na tela redonda, as horas sobre os minutos, com um indicador de cada lado e dois dados, e depois do pôr do sol passa a vermelhos noturnos que poupam os olhos no escuro. Tem uma edição de teste gratuita.

[[dag]] é um relógio do dia. Escreve o dia da semana por extenso e em letras grandes, e por baixo se é manhã, tarde, noitinha ou noite, com a hora e a data com o ano. É para quem perde a conta dos dias, e escreve as partes do dia em dez idiomas.

[[vecka]] mostra a sua semana como sete barras, uma por dia, a partir do primeiro dia da semana definido no relógio. Os dias que cumpriram a meta ficam acesos, e os que ainda faltam mostram em contorno os da semana passada, para haver sempre algo a superar. Por baixo, o total da semana, a média diária e quantos dias cumpriram a meta.
""",

    "paid": """
## Comprado uma vez

Um mostrador pago da Glean é uma compra única na Connect IQ Store, pela Garmin: sem assinatura, e cada atualização posterior do mostrador está incluída. A loja mostra o preço antes da compra, e o mostrador se instala como qualquer outro, pelo app Connect IQ no telefone ou pela loja no relógio.

## O que um mostrador pago traz

A maioria dos mostradores pagos deixa escolher cada dado entre até vinte fontes, da frequência cardíaca e da Body Battery ao tempo, ao VO2 máx. e à pontuação do sono. Oferecem vários temas, seguem o relógio de 12 ou 24 horas do seu relógio ou deixam você defini-lo, e escrevem a data no idioma do relógio. Num relógio com tela tátil, mantenha um dado pressionado para abri-lo por inteiro.

## Experimente antes de comprar

Alguns mostradores pagos também têm uma edição de teste gratuita: o mostrador completo por dois dias, no seu próprio relógio. Veja todos na [[trial|página Teste grátis]].
""",

    "trial": """
## Como funciona o teste gratuito

Cada um destes mostradores tem uma segunda página na Connect IQ Store, a sua edição de teste gratuita. Instale-a e o mostrador completo funciona por dois dias no seu próprio relógio, com todas as configurações, para ver como se lê na sua tela e na sua luz antes de pagar.

## Depois do teste

Passados os dois dias, o mostrador exibe uma tela bloqueada sem a hora, só com um código QR da página de desbloqueio e o seu Watch ID. Para ficar com ele, compre o mostrador na Connect IQ Store, ou compre um [[unlock|código de desbloqueio]] neste site e digite-o nas configurações da edição de teste no app Garmin Connect: a partir daí funciona para sempre, sem reinstalar nada.

## Se a loja não aceitar o seu pagamento

A Garmin não vende apps pagos em todos os países. O código de desbloqueio é pago neste site, de modo que a edição de teste vira o mostrador completo onde quer que você esteja. Cada código é para um relógio e é gerado a partir do Watch ID que o mostrador exibe.
""",
}
