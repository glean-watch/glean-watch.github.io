"""The guides in Portuguese: guides/en.py's, translated; the syntax is there.
Brazilian Portuguese, as the site's other Portuguese words are."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Como instalar um mostrador em um relógio Garmin · Glean",
        "h1": "Como instalar um mostrador em um relógio Garmin",
        "description": "Instale um mostrador Connect IQ pelo celular em um minuto, troque de mostrador no relógio, "
                       "mude as configurações e remova os que você não usa mais.",
        "text": """
Todo relógio Garmin com Connect IQ pode usar um mostrador feito por alguém que não é a Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ e outros. Você instala pelo celular, com o app Connect IQ Store da Garmin, e o relógio fica com ele dali em diante.

## Instalar um mostrador pelo celular

1. Instale o app Connect IQ Store pela App Store ou pelo Google Play e entre com sua conta Garmin: a mesma do Garmin Connect.
2. Confira se o seu relógio é o dispositivo selecionado no topo do app. Se você tem mais de um Garmin, a loja mostra só os mostradores que funcionam no selecionado.
3. Encontre o mostrador pelo nome na busca da loja, ou pela página dele aqui: a página de cada mostrador tem um botão que o abre na loja.
4. Escolha Instalar. Um mostrador pago pede o pagamento antes, uma única vez, pela Garmin.
5. Mantenha o relógio perto do celular enquanto ele sincroniza. O mostrador aparece no relógio quando o download termina.

## Trocar de mostrador no relógio

No mostrador, mantenha pressionado o botão Menu e escolha o menu do mostrador do relógio; em um Venu ou vívoactive com tela sensível ao toque, você também pode tocar e segurar o próprio mostrador. Percorra os mostradores instalados e selecione um para usar. Os mostradores da Garmin continuam na lista, então dá sempre para voltar.

## Mudar o que um mostrador exibe

As configurações de um mostrador são mudadas no celular, não no relógio. No app Connect IQ Store, abra os mostradores instalados do seu relógio, escolha o mostrador e depois Configurações. Salve, e o relógio aplica a mudança na próxima sincronização. [[customize-garmin-watch-face|Como mudar o que o seu mostrador exibe]] mostra o que você pode escolher.

## Remover um mostrador

Na mesma lista de mostradores instalados no app, escolha o mostrador e exclua. Um relógio tem espaço para um número limitado de mostradores e apps, então vale a pena tirar os que você não usa mais. Um mostrador comprado pode ser instalado de novo a qualquer momento, sem pagar duas vezes.

## Teste antes de pagar

[[siffra]], [[kol]], [[gitter]], [[flyg]] e [[glob]] têm cada um uma edição de teste gratuita na loja: instale como qualquer outro mostrador e o mostrador completo funciona por dois dias antes de você decidir. Para ficar com ele, compre o mostrador na loja ou um [[unlock|código de desbloqueio]] aqui.

[[cards:siffra,kol,glob]]

## Quando algo mostra --

Um mostrador mostra -- onde ainda não tem nada verdadeiro para exibir: o tempo, até o relógio receber uma previsão pelo Garmin Connect no celular; o nascer e o pôr do sol, até o relógio saber onde você está. A [[help|página de ajuda]] (em inglês) explica cada caso.

## Quando um mostrador não instala

Um mostrador que fica na fila, ou que nunca aparece na lista do relógio, ainda não chegou até ele: [[garmin-watch-face-not-showing|um mostrador que não instala ou não aparece]] mostra as soluções.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Como mudar o que o seu mostrador Garmin exibe · Glean",
        "h1": "Como mudar o que o seu mostrador Garmin exibe",
        "description": "Escolha os dados, as cores e o formato da hora de um mostrador Connect IQ: frequência cardíaca, "
                       "Body Battery, o tempo, o nascer do sol, 12 ou 24 horas e as configurações que vale a pena conhecer.",
        "text": """
A maioria dos mostradores Connect IQ deixa as escolhas com você: quais dados ficam onde, quais cores, se os segundos aparecem. A Garmin guarda essas escolhas no celular, para que o próprio mostrador continue simples.

## Onde ficam as configurações

1. Abra o app Connect IQ Store no celular, com o seu relógio selecionado no topo.
2. Abra os mostradores instalados do seu relógio e escolha o mostrador.
3. Escolha Configurações, mude o que quiser e salve.
4. Mantenha o relógio perto do celular: ele aplica a mudança na próxima sincronização.

## O que você pode escolher

Em um mostrador Glean, cada espaço que mostra um dado pode receber qualquer uma de até vinte fontes, ou ficar vazio:

- Frequência cardíaca, passos, calorias, distância, andares e minutos de intensidade
- Body Battery, estresse, respiração e Pulse Ox
- O tempo com a máxima e a mínima do dia, o nascer e o pôr do sol
- Pressão barométrica e altitude
- Tempo de recuperação e, nos relógios mais novos, VO2 máx. e pontuação do sono
- As notificações e a bateria do relógio

Indicadores, anéis e arcos recebem uma fonte com meta ou escala completa: passos, Body Battery, estresse, andares, minutos de intensidade ou bateria.

## Cores, o relógio e os segundos

A maioria dos mostradores tem temas ou combinações de cores para escolher. Os mostradores pagos que escrevem a hora em algarismos seguem a configuração de 12 ou 24 horas do relógio, ou a que você escolher; os mostradores pagos mostram a temperatura em °C ou °F conforme o relógio, ou conforme você escolher; e cada mostrador pago tem uma configuração Segundos, ligada por padrão.

## Toque e segure um dado para abri-lo

Em um relógio com tela sensível ao toque e firmware atualizado, toque e segure um dado em um mostrador Glean pago: o relógio abre o próprio resumo desse dado, o mesmo que você acharia rolando a tela, com todos os detalhes. Segure a data para abrir o calendário.

## Os mostradores com mais escolhas

[[datum]] tem seis dados e dois indicadores no aro; [[lage]] seis que dizem cada um se você está no ritmo, sobre um gráfico das últimas horas; [[knut]] seis com dois indicadores de meta; e [[ruta]] cinco, em blocos de cor vivos. Todos [[data|os nossos mostradores de dados]] funcionam do mesmo jeito.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Mostradores para Garmin Instinct 3, Instinct E e Instinct 2 · Glean",
        "h1": "Mostradores para o Garmin Instinct",
        "description": "Mostradores Connect IQ feitos para a tela preto e branco do Instinct e sua janela redonda: "
                       "quais funcionam no Instinct 3 Solar, Instinct E e Instinct 2, e como testar de graça.",
        "text": """
A tela do Instinct não se parece com a de nenhum outro Garmin: preto e branco, cortada em semioctógono, com uma pequena janela redonda no canto superior direito. Um mostrador feito para telas redondas coloridas não cabe nela, e é por isso que tão poucos mostradores Connect IQ funcionam em um Instinct. [[kol]], [[gitter]] e [[flyg]] foram desenhados para ele: cada um organiza o mostrador em volta da janela e a usa, e cada um tem versão clara sobre preto e escura sobre claro.

[[cards:kol,gitter,flyg]]

## Kol: uma hora grande e seus dados

[[kol]] é um mostrador tático: uma faixa de sarja de carbono, a hora tão grande quanto o painel permite com os segundos, uma barra de passos e três dados com legenda. A janela redonda traz sua frequência cardíaca em um anel, com a data e uma barra de Body Battery ao lado.

## Gitter: um grid suíço

[[gitter]] coloca as horas sobre os minutos em uma sem serifa muito pesada, os minutos vazados em um bloco preto e os segundos na janela redonda, com três dados nas células do grid.

## Flyg: o altímetro de um piloto

[[flyg]] coloca um altímetro de avião ao lado da janela, com ponteiros largos para as horas e os minutos, e faz da janela o seu tambor de altitude: a sua altitude, lida como um piloto lê.

## Quais Instinct

- Instinct 3 Solar de 45 mm e 50 mm, Instinct E de 40 mm e 45 mm: a loja da Garmin vende os três mostradores e suas edições de teste gratuitas.
- Instinct 2, Instinct 2S, Instinct 2X Solar e Descent G1: a Garmin não vende mostradores pagos para eles, então a edição de teste gratuita é o caminho. Instale pela loja e, quando os dois dias acabarem, um [[unlock|código de desbloqueio]] deste site mantém o mostrador no seu relógio para sempre.

O Instinct Crossover, com ponteiros de verdade que passam pela tela, e o Instinct 3 AMOLED colorido ainda não estão na lista.

## Também em relógios redondos

Os três mostradores também funcionam em relógios Garmin redondos coloridos, do fēnix e do Forerunner ao Venu, então o mostrador pode ir com você para o próximo relógio. A [[instinct|página Instinct]] mostra os três juntos, e [[install-garmin-watch-face|como instalar um mostrador]] explica os passos.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Mostradores para Garmin fēnix 8: AMOLED, Solar e Pro · Glean",
        "h1": "Mostradores para o Garmin fēnix 8",
        "description": "Mostradores Connect IQ para cada fēnix 8: o que combina com o AMOLED, com a tela memory-in-pixel "
                       "do Solar e com o Pro, e o que um mostrador faz nele que relógios mais antigos não fazem.",
        "text": """
Todo mostrador Glean funciona em todo fēnix 8: o AMOLED de 43, 47 e 51 mm, o Solar de 47 e 51 mm e o fēnix 8 Pro, MicroLED incluído, com os tactix 8 e quatix 8 que usam as mesmas telas. O mostrador certo para o seu depende antes de tudo da tela.

## No AMOLED

O AMOLED mostra pretos profundos e toda a gama de cores, então os mostradores feitos sobre uma imagem ficam no seu melhor nele: a aurora de [[norrsken]], a árvore fractal incandescente de [[gren]], a árvore de Natal de [[julnatt]] em uma praça com neve. Quando o relógio descansa, o modo sempre ativo deixa a imagem de fora e mantém uma versão enxuta e esmaecida do mostrador, para a tela gastar pouco.

[[cards:norrsken,gren,julnatt]]

## No Solar

A tela memory-in-pixel do Solar fica sempre ligada, é mais legível sob sol forte e tem 64 cores. Combinam com ela mostradores de algarismos grandes e contraste nítido: [[klar]] desenha ali uma hora escura sobre fundo claro, [[stor]] tem um tema Paper e [[siffra]] empilha as horas sobre os minutos tão grandes quanto a tela permite. Nesta tela os segundos continuam correndo enquanto o relógio descansa.

[[cards:klar,stor,siffra]]

## O que o fēnix 8 acrescenta

- Toque: segure um dado em um mostrador Glean pago e o relógio abre o próprio resumo dele; segure a data para o calendário.
- VO2 máx. e pontuação do sono, dados que relógios mais antigos não conseguem dar a um mostrador.
- A memória para levar uma imagem gerada atrás do mostrador, e é por isso que nossos mostradores com imagem só funcionam em relógios mais novos.

## Dados para a trilha

O fēnix é um relógio para dias longos ao ar livre, e um mostrador de dados coloca tudo o que você confere em uma só tela: [[karta]] põe sete dados sobre um mapa topográfico escuro, [[knut]] seis com dois indicadores de meta e [[lage]] seis que dizem cada um se você está adiantado ou atrasado, com um gráfico das últimas horas. [[flyg]] lê sua altitude como o altímetro de um piloto.

[[cards:karta,knut,lage]]

A página de cada mostrador lista os relógios em que ele funciona, e [[install-garmin-watch-face|como instalar um mostrador]] explica os passos.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Mostradores Garmin que mostram a Body Battery · Glean",
        "h1": "Mostradores Garmin que mostram a Body Battery",
        "description": "Mostradores que mostram sua Body Battery: como número, indicador, gráfico das últimas horas ou "
                       "uma imagem que muda com ela, das folhas que caem à maré que baixa.",
        "text": """
A Body Battery é a estimativa da Garmin da energia que você tem de reserva, de 0 a 100: ela carrega enquanto você dorme e descansa, e se esgota com a atividade e o estresse. Os mostradores da Garmin a escondem em um espaço pequeno, quando mostram. Estes mostradores a colocam onde você a vê num relance.

## Uma imagem que é a sua Body Battery

Nestes mostradores, é a própria imagem que diz quanto ainda resta:

- [[lov]]: descansado, você tem as dezoito folhas no galho, em vermelho, laranja e dourado; conforme o dia gasta sua energia, elas caem e descem até a colina lá embaixo.
- [[blom]]: depois de uma boa noite, cada flor de cerejeira está aberta, e elas se fecham uma a uma.
- [[eng]]: um campo de lavanda florido até o horizonte, que volta a ser botão.
- [[hav]]: de manhã a maré chega ao pé da duna e recua ao longo do dia.
- [[fjaril]]: uma borboleta de vitral cujos vidros escurecem a partir das pontas das asas. Ela é gratuita.

[[cards:lov,hav,fjaril]]

## Um gráfico das últimas horas

[[kurva]] traça a Body Battery ao lado da frequência cardíaca, do estresse, da pressão ou da altitude, até doze horas para trás, com a máxima e a mínima do período. [[lage]] desenha embaixo da hora um gráfico das últimas 4, 12 ou 24 horas, e [[logg]] dá a ela uma linha própria com uma barra de dez células.

## Um indicador ou um anel

[[kol]] começa com a Body Battery em um dos seus dois arcos na borda, [[datum]] pode colocá-la em um indicador do aro e [[ringar]] em um dos seus três anéis de meta.

[[cards:kurva,kol,ringar]]

## Qualquer espaço, em qualquer mostrador

Em todo mostrador Glean com dados, qualquer espaço pode mostrar a Body Battery: escolha nas configurações do mostrador, no app Connect IQ Store. [[customize-garmin-watch-face|Como mudar o que o seu mostrador exibe]] explica como. Um mostrador a exibe em qualquer relógio que meça a Body Battery.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "updated": "2026-12-11",
        "title": "Mostradores para Garmin Forerunner 255, 265, 955 e todos os modelos · Glean",
        "h1": "Mostradores para o Garmin Forerunner",
        "description": "Mostradores Connect IQ para cada Forerunner: o que combina com o AMOLED dos 165, 265, 570, 965 e "
                       "970, com os 255 e 955 sob sol forte, e quais funcionam nos antigos 245 e 945.",
        "text": """
Um Forerunner é um relógio para treinar, e o mostrador é o que você olha entre uma corrida e outra: a hora, a sua recuperação, quanta energia ainda resta no dia. Todo mostrador Glean funciona nos Forerunner 70, 165, 170, 255, 265, 570, 955, 965 e 970, em todos os tamanhos e edições Music. Qual combina com o seu depende antes de tudo da tela.

## Nos Forerunner com AMOLED

Os Forerunner 70, 165, 170, 265, 570, 965 e 970 têm tela AMOLED: pretos profundos e toda a gama de cores, então os mostradores feitos sobre uma imagem ficam no seu melhor neles. [[norrsken]] põe a hora sobre a aurora boreal, [[gren]] ao lado de uma árvore fractal de luz de brasa, [[dyning]] ao lado de uma onda quebrando. Quando o relógio descansa, a tela sempre ligada deixa a imagem de fora e mantém uma versão econômica e esmaecida do mostrador.

[[cards:norrsken,gren,dyning]]

## Nos 255 e 955

Os Forerunner 255 e 955 têm tela memory-in-pixel: sempre ligada, mais legível sob sol forte, com 64 cores. Combinam com ela mostradores de algarismos grandes e contraste nítido: [[klar]] desenha ali uma hora escura sobre fundo claro, [[stor]] tem um tema Papel e [[tavla]] coloca quatro dados em letra grande sob a hora. Nessa tela os segundos continuam correndo enquanto o relógio descansa.

[[cards:klar,stor,tavla]]

## Dados para os dias de treino

Um mostrador de dados reúne numa tela o que um corredor confere. [[lage]] traz catorze dados em volta de uma hora grande, e cada um diz se você está à frente ou atrás do seu ritmo. [[kurva]] traça as últimas horas da sua frequência cardíaca, Body Battery e estresse. [[ruta]] põe cada dado num ladrilho de cor forte, legível com o braço esticado. Em qualquer um deles, um espaço pode mostrar o seu tempo de recuperação, e nos Forerunner mais novos o seu VO2 máx. e a pontuação do sono.

[[cards:lage,kurva,ruta]]

## O que os Forerunner mais novos acrescentam

- Toque: num Forerunner com tela sensível ao toque, toque e segure um dado num mostrador Glean pago e o relógio abre o próprio resumo dele; segure a data para abrir o calendário.
- VO2 máx. e pontuação do sono, dados que relógios mais antigos não conseguem passar a um mostrador.
- A memória para levar uma imagem gerada atrás do mostrador, e é por isso que os nossos mostradores com imagem pedem um relógio mais novo.

## Os Forerunner 245, 645, 745 e 945

A Garmin não vende mostradores pagos para esses relógios, então os nossos mostradores pagos não estão na loja para eles. Os gratuitos estão: [[vila]], [[fjaril]] e [[lykt]]. E também as edições de teste gratuitas de [[siffra]], [[kol]], [[gitter]] e [[flyg]]: instale uma pela loja e, quando os dois dias dela acabarem, um [[unlock|código de desbloqueio]] deste site a mantém no seu relógio para sempre.

[[cards:siffra,kol,vila]]

A página de cada mostrador lista os relógios em que ele funciona, e [[install-garmin-watch-face|como instalar um mostrador]] mostra o passo a passo.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Mostradores Garmin com o tempo e a previsão · Glean",
        "h1": "Mostradores Garmin com o tempo",
        "description": "Mostradores que exibem o tempo: a temperatura, a máxima e a mínima do dia, uma previsão desenhada "
                       "como paisagem, nascer e pôr do sol, e por que um mostrador às vezes exibe --.",
        "text": """
Um relógio Garmin recebe o tempo do seu celular: o Garmin Connect busca a previsão para onde você está e a passa ao relógio quando os dois sincronizam. Um mostrador pode exibir tudo isso, da temperatura de agora às próximas doze horas.

## A previsão como imagem

Em [[prognos]] a paisagem é a previsão: uma colina cuja crista é a temperatura das próximas doze horas, a hora mais quente no alto, com riscos de chuva sobre as horas que devem ser molhadas e, embaixo, a temperatura daqui a três, seis e nove horas. [[dygn]] desenha o seu dia como um anel de 24 horas iluminado do nascer ao pôr do sol, sob um céu da cor da hora, com o tempo e a máxima e a mínima do dia. [[karta]] traz oito dados sobre um mapa topográfico escuro, o tempo entre eles.

[[cards:prognos,dygn,karta]]

## O tempo no seu lugar

Alguns mostradores guardam um lugar para o tempo ao lado da hora. [[klar]] o exibe no pé da sua enorme hora empilhada, ao lado da data; [[tavla]] começa com ele num dos seus quatro ladrilhos grandes; [[dag]] o exibe sob o dia da semana.

[[cards:klar,tavla,dag]]

## Em qualquer espaço

Em todo mostrador Glean com dados, um espaço pode mostrar:

- O tempo: a temperatura de agora, com um ícone do céu
- A máxima e a mínima previstas do dia, como 19°/9°
- O próximo nascer ou pôr do sol

Escolha nas configurações do mostrador; [[customize-garmin-watch-face|Como mudar o que o seu mostrador exibe]] explica como. As temperaturas seguem a unidade do seu relógio, e os mostradores pagos deixam você escolher °C ou °F só para o mostrador.

## Um céu que segue o sol

Em [[fjell]], [[hav]], [[eng]], [[blom]] e [[lov]] o próprio céu diz a hora do dia: passa da aurora ao dia, ao entardecer e à noite conforme a posição real do sol, calculada a partir da sua localização.

[[cards:fjell,hav,eng]]

## Quando o tempo exibe --

Um mostrador exibe -- onde não tem nada de verdadeiro para mostrar, nunca um palpite. O tempo aparece assim que o relógio recebe uma previsão: mantenha o celular conectado e o Garmin Connect aberto, e confira se o resumo do tempo do próprio relógio o mostra. Nascer e pôr do sol precisam saber onde você está, pela localização do tempo ou pela sua última atividade com GPS. A [[help|página de ajuda]] explica cada caso.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Mostradores Garmin com a fase da lua · Glean",
        "h1": "Mostradores Garmin com a fase da lua",
        "description": "Mostradores que exibem a lua na sua fase real desta noite, calculada no relógio: numa janela às "
                       "seis, ao lado da data, sobre um cemitério, uma plantação de abóboras ou o mar.",
        "text": """
Poucos mostradores exibem a lua como ela realmente está esta noite. Estes exibem: cada um calcula a fase no próprio relógio, só a partir da data, e desenha a lua de um fino crescente até a cheia e de volta. Não precisa de celular nem de conexão, então está certa na trilha e no mar.

## Numa janela

[[natt]] é um mostrador analógico gótico: ponteiros cor de osso sobre uma placa escura e, às seis, uma janela em meia-lua para o céu noturno, com a lua na sua fase real. [[stjarna]] acende a sua constelação do zodíaco em estrelas reais com a sua Body Battery e põe a lua ao lado da data; a tela sempre ligada mantém a borda iluminada dela.

[[cards:natt,stjarna,raket]]

[[raket]] faz um foguete voar em volta do mostrador da Terra até a Lua enquanto você caminha, e o pousa ao lado da lua, na fase desta noite, quando a sua meta de passos é atingida.

## Numa paisagem

- [[hav]]: depois que escurece, o céu vira Måne, a lua sobre a água na sua fase real, com o caminho de luz dela no mar.
- [[dimma]]: um cemitério numa colina sob a lua, cuja névoa se levanta conforme a sua Body Battery enche. É gratuito.
- [[pumpa]]: uma plantação de abóboras sob uma lua da colheita, cujas lanternas acendem enquanto você caminha. Também é gratuito.

[[cards:hav,dimma,pumpa]]

## Por que a lua

A lua cheia ilumina uma corrida noturna ou uma volta tarde para casa; a lua nova dá o céu mais escuro para as estrelas. Pescadores, fotógrafos e jardineiros se organizam por ela, e algumas pessoas simplesmente gostam de saber. A página de cada mostrador lista os relógios em que ele funciona, e [[install-garmin-watch-face|como instalar um mostrador]] mostra o passo a passo.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Mostradores Garmin fáceis de ler: números grandes, sem óculos · Glean",
        "h1": "Mostradores Garmin fáceis de ler",
        "description": "Mostradores que você lê sem óculos, sob sol forte ou meio dormindo: algarismos grandes, alto "
                       "contraste, temas claros e um relógio do dia que diz que dia é.",
        "text": """
A tela de um relógio é pequena, e muitos mostradores a enchem de letra miúda. Estes são feitos para ser lidos com o braço esticado, de relance, sem óculos: algarismos grandes, formas simples e contraste forte, e nada no mostrador de que você não precise.

## Os maiores algarismos

[[stor]] põe as horas sobre os minutos, cada linha com quase um terço da altura da tela: dá para ler do outro lado da sala. [[klar]] também os empilha, com o dobro da altura que uma linha permitiria, e um dado de cada lado. [[siffra]] faz os algarismos tão grandes quanto a tela redonda comporta, com um indicador de cada lado, e tem uma edição de teste gratuita.

[[cards:stor,klar,siffra]]

## Algarismos grandes e os seus dados

[[tavla]] põe a hora numa linha com algarismos de placa de trânsito e, embaixo, quatro dados em letra grande sobre ladrilhos, com a sua meta do dia na borda. [[rad]] mantém os mesmos algarismos com dois dados em cápsulas arredondadas. [[ruta]] dá a cada dado um ladrilho de cor forte, cada número tão grande quanto o ladrilho permite.

[[cards:tavla,rad,ruta]]

## Analógico, sem óculos

[[visare]] tem doze números grandes em volta do mostrador e dois ponteiros que você não confunde: o das horas curto, largo e branco, e o dos minutos longo e colorido. Onde um ponteiro cruza um dado, ele se abre em contorno, para que nada fique escondido.

## Um relógio do dia

[[dag]] diz que dia é: QUARTA-FEIRA por extenso de lado a lado da tela e, embaixo, MANHÃ, TARDE, NOITE ou MADRUGADA, com a hora e a data. É feito para quem gosta de saber o dia num relance, e para quem configura um relógio para o pai, a mãe ou os avós.

[[cards:visare,dag]]

## Claro ou escuro

Tavla, Rad, Stor, Visare e Dag têm cada um um tema Papel: algarismos escuros sobre fundo claro, para quem lê melhor assim. Numa tela memory-in-pixel, como a de um fēnix Solar, de um Forerunner 255 ou de um Instinct, um fundo claro se lê melhor sob sol forte. Numa tela AMOLED, algarismos claros sobre preto se leem melhor à noite.

## Deixe qualquer mostrador mais simples

Menos se lê mais rápido. Nas configurações de qualquer mostrador, desligue os dados de que não precisa, esconda os segundos e escolha 12 ou 24 horas; [[customize-garmin-watch-face|Como mudar o que o seu mostrador exibe]] explica como. A [[big-numbers|página de números grandes]] mostra todos os mostradores com algarismos grandes.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Mostradores gastam a bateria do Garmin? Tela sempre ligada e autonomia · Glean",
        "h1": "Os mostradores e a bateria do seu Garmin",
        "description": "Quanto um mostrador Connect IQ custa de bateria, quanto custa a tela sempre ligada num Garmin "
                       "AMOLED, e as configurações que fazem o seu relógio durar mais.",
        "text": """
Um mostrador da Connect IQ Store funciona no seu relógio como os da Garmin: é desenhado uma vez por minuto e dorme no intervalo. O que decide a bateria é principalmente a tela e os sensores, não o mostrador. Mas num relógio AMOLED uma configuração pesa mais que todas as outras, e um mostrador pode deixá-la mais barata.

## Num relógio AMOLED, o que mais pesa é a tela sempre ligada

Um Venu, um vívoactive 5 ou 6, um Forerunner 165, 265, 570, 965 ou 970, um fēnix 8 AMOLED ou um epix acende sozinho cada pixel da tela. Com a tela sempre ligada, mantém parte deles acesos o dia todo e a noite toda, e os próprios números de bateria da Garmin para esses relógios caem bastante com ela ativada. Você a muda nas configurações de tela do relógio. Desligada, a tela acende quando você levanta o pulso e apaga quando o abaixa.

## O que um mostrador desenha enquanto o relógio descansa

Se você mantém a tela sempre ligada, é o mostrador que decide quanto da tela fica aceso. Todo mostrador Glean desenha para isso um mostrador à parte, projetado e não só esmaecido: sem a imagem, a hora num traço fino, algumas marcas. Cada um acende menos de um décimo dos pixels da tela, e muitos bem menos: [[atelier]] mantém os ponteiros e quatro índices em contorno a 1%, [[artefact]] os algarismos como arame fino a 1%, [[fjell]] a silhueta das montanhas e a hora a 3%, [[klar]] a hora empilhada a 4%.

[[cards:atelier,artefact,klar]]

## Mostradores escuros no AMOLED

Numa tela AMOLED um pixel preto fica apagado, então um mostrador escuro gasta menos que um claro mesmo com a tela acesa. Deixe os temas claros, como os nossos temas Papel, para telas memory-in-pixel e sol forte, e escolha um tema escuro num relógio AMOLED.

## Num relógio memory-in-pixel

Um fēnix Solar, um Forerunner 255 ou 955, um Instinct ou um Enduro tem uma tela sempre ligada que quase não custa nada para exibir, então ali a questão da tela sempre ligada não existe. Um mostrador com segundos acorda a cada segundo para redesenhar uma área pequena: a Garmin dá a ele um orçamento de energia rígido para isso e para os segundos se um mostrador o ultrapassar. Desligue os segundos nas configurações do mostrador para economizar até isso.

## O que mais um mostrador lê

Os mostradores Glean leem o que o relógio já tem: o tempo no máximo uma vez por minuto, os gráficos do próprio histórico do relógio aos poucos. Nenhum pede a sua localização, então nenhum liga o GPS.

## As configurações que mais economizam

- No AMOLED: a tela sempre ligada desativada, ou ativada com um mostrador cuja versão em repouso seja econômica.
- No AMOLED: um tema escuro.
- Segundos desligados, em qualquer tela.
- Um brilho de tela mais baixo, nas configurações do relógio.
- Pulse Ox o dia todo, nas configurações de saúde do relógio, gasta mais que qualquer mostrador: mude para durante o sono, ou desligue.

[[customize-garmin-watch-face|Como mudar o que o seu mostrador exibe]] explica as configurações de um mostrador.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Ícones e símbolos do mostrador Garmin: o que significam · Glean",
        "h1": "Ícones e símbolos do mostrador Garmin explicados",
        "description": "O que significam os pequenos desenhos de um mostrador Garmin: coração, pegadas, chama, raio, "
                       "escada, celular, sino e lua, e por que um dado mostra --.",
        "text": """
Um mostrador tem espaço para um número, não para a palavra que diz o que ele é. Por isso os mostradores identificam cada dado com um pequeno desenho: um coração para a frequência cardíaca, pegadas para os passos. A maioria dos mostradores, os da Garmin entre eles, usa desenhos do mesmo tipo para as mesmas coisas, embora cada um os desenhe do seu jeito. Veja o que eles significam, do jeito que os nossos mostradores os desenham.

## Os dados

- Um coração: a sua frequência cardíaca agora, em batimentos por minuto.
- Pegadas: os passos de hoje.
- Uma chama: as calorias queimadas hoje.
- Um caminho sinuoso: a distância de hoje, em quilômetros ou milhas, conforme o seu relógio está configurado.
- Uma escada: os andares subidos hoje.
- Um cronômetro: os minutos de intensidade da semana, os minutos de atividade moderada ou vigorosa que a Garmin conta para uma meta semanal.
- Um raio: a Body Battery, a estimativa da Garmin da energia que você tem de reserva, de 0 a 100.
- Uma cabeça com uma engrenagem: o estresse, de 0 a 100; abaixo de 25 é descanso.
- Montanhas: a altitude, em metros ou pés.
- Um mostrador de ponteiro: a pressão barométrica.
- Pulmões: a respiração, as suas respirações por minuto.
- Uma gota marcada O2: Pulse Ox, o oxigênio no seu sangue.
- Uma ampulheta: o tempo de recuperação, as horas até você estar pronto para treinar pesado de novo.
- Um coração com faixas: VO2 máx., a medida da Garmin do seu condicionamento.
- Uma lua crescente: a pontuação do sono da noite passada, de 0 a 100.

## O tempo e o sol

- Um sol, nuvens, chuva, neve, tempestade ou neblina: o tempo agora, com a temperatura ao lado.
- Um termômetro: a máxima e a mínima previstas do dia, escritas como 19°/9°.
- Um sol no horizonte: o próximo nascer do sol, com os seus raios, ou o próximo pôr do sol, um meio sol descendo abaixo da linha.

## Os símbolos no topo

Alguns símbolos não são dados, mas o estado do relógio, e um mostrador bem feito só os exibe quando têm algo a dizer:

- Uma bateria: a carga do relógio, o nível e muitas vezes uma porcentagem.
- Um símbolo de Bluetooth riscado, ou um celular: o seu celular não está conectado, então não chegam notificações nem o tempo.
- Um sino, muitas vezes com um número: notificações esperando.
- Um círculo com uma barra ou, em muitos mostradores, uma lua crescente: o não perturbe está ativado.
- Um despertador: há um alarme configurado.

Nos nossos mostradores a lua sempre significa pontuação do sono, e o não perturbe é sempre o círculo com uma barra, então os dois nunca se confundem.

## Palavras curtas no lugar de desenhos

Alguns mostradores identificam os dados com palavras curtas, como faria um terminal ou um instrumento: HR para a frequência cardíaca, STP os passos, CAL as calorias, FLR os andares, BOD a Body Battery, STR o estresse, ELV a altitude, PRS a pressão, TMP a temperatura, SUN o nascer ou o pôr do sol, REC a recuperação, SLP a pontuação do sono. [[logg]] se lê como um terminal; [[blackline]] marca cada um dos seus seis campos com o ícone sobre uma leitura em letra de estêncil.

[[cards:datum,blackline,matare]]

## Quando um dado mostra --

Dois tracinhos significam que o mostrador ainda não tem nada verdadeiro para exibir, e não vai chutar: o tempo, até o relógio receber uma previsão do celular; o nascer e o pôr do sol, até ele saber onde você está; o VO2 máx., até você correr ou caminhar ao ar livre o suficiente para a Garmin calculá-lo. A [[help|página de ajuda]] explica cada caso.

## Escolha o que cada lugar mostra

Em todo mostrador Glean com dados, cada lugar pode mostrar qualquer um de até vinte dados, ou ficar vazio, e o desenho acompanha o que você escolher: [[customize-garmin-watch-face|como mudar o que o seu mostrador exibe]] explica como. O manual do seu relógio lista os ícones de estado dos mostradores da Garmin.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Mostradores para Garmin fēnix 9, fēnix 9 Pro e Pro Solar · Glean",
        "h1": "Mostradores para o Garmin fēnix 9",
        "description": "Mostradores Connect IQ para cada fēnix 9: o AMOLED de 43, 47 e 51 mm, o Pro e sua tela de "
                       "51 mm, a tela memory-in-pixel do Pro Solar e como trocar o mostrador.",
        "text": """
Todo mostrador Glean funciona em todo fēnix 9: o fēnix 9 de 43, 47 e 51 mm, o fēnix 9 Pro de 43, 47 e 51 mm e o fēnix 9 Pro Solar de 47 e 51 mm. São quatro telas entre eles, e cada mostrador é desenhado para cada uma, com a tipografia e os algarismos feitos para aquele tamanho em vez de esticados de outro.

## Qual tela o seu fēnix 9 tem

- fēnix 9 e fēnix 9 Pro, 43 mm: AMOLED, 416 por 416 pixels.
- fēnix 9 de 47 e 51 mm, e fēnix 9 Pro de 47 mm: AMOLED, 454 por 454.
- fēnix 9 Pro de 51 mm: AMOLED, 466 por 466, a maior tela de todos os relógios em que os nossos mostradores funcionam.
- fēnix 9 Pro Solar de 47 e 51 mm: memory-in-pixel, 260 e 280 pixels, sempre ligada e mais legível sob sol forte.

## Trocar o mostrador num fēnix 9

1. Instale o mostrador pelo app Connect IQ Store no celular, com o seu fēnix 9 selecionado no topo: [[install-garmin-watch-face|como instalar um mostrador]] explica como.
2. No relógio, a partir do mostrador, mantenha pressionado o botão MENU (o do meio, à esquerda) e escolha o menu do mostrador do relógio.
3. Role até o mostrador e selecione. As configurações dele ficam no celular, no app Connect IQ Store.

## No AMOLED

Os mostradores feitos sobre uma imagem ficam no seu melhor nos pretos profundos do AMOLED: a aurora de [[norrsken]] sobre montanhas nevadas, a árvore fractal de luz de brasa de [[gren]], a onda quebrando de [[dyning]]. Quando o relógio descansa, a tela sempre ligada deixa a imagem de fora e mantém aceso um mostrador econômico, o que faz diferença num relógio que você usa por dias na montanha: [[garmin-watch-face-battery-life|quanto um mostrador custa de bateria]] explica.

[[cards:norrsken,gren,dyning]]

## No Pro Solar

A tela memory-in-pixel do Pro Solar mostra 64 cores e precisa de luz em vez de gastá-la. Nela se leem melhor mostradores de algarismos grandes e contraste forte: [[klar]], [[stor]] com o tema Papel e [[kol]], um painel tático sobre carbono trançado. Aqui os segundos continuam correndo com o pulso abaixado.

[[cards:klar,stor,kol]]

## Dados para dias longos ao ar livre

Um fēnix é para dias na montanha, e um mostrador de dados reúne numa tela o que você confere. [[karta]] põe os seus dados e um indicador na borda sobre um mapa topográfico escuro; [[lage]] dá a cada dado um veredito, à frente ou atrás; [[blackline]] tem uma fita de rumo ao vivo no topo, uma bússola no próprio mostrador; e [[flyg]] lê a sua altitude como o altímetro de um piloto.

[[cards:karta,lage,blackline]]

## O que o fēnix 9 acrescenta

- Toque: segure um dado num mostrador Glean pago e o relógio abre o próprio resumo dele; segure a data para o calendário.
- VO2 máx. e pontuação do sono como dados, ao lado da frequência cardíaca, Body Battery, estresse e o resto: [[garmin-watch-face-icons-explained|o que cada ícone significa]].
- A memória para levar uma imagem gerada atrás do mostrador.

Vindo de um fēnix 8? [[garmin-fenix-8-watch-faces|Mostradores para o fēnix 8]] mostra o que combina com ele; um mostrador que você comprou funciona também no relógio novo, sem pagar duas vezes.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Mostradores para Garmin Venu 4, Venu 3 e Venu 2 · Glean",
        "h1": "Mostradores para o Garmin Venu",
        "description": "Mostradores Connect IQ para Venu 4, Venu 3, 3S, Venu 2, 2S e 2 Plus: como trocar o mostrador, "
                       "quais combinam com a tela AMOLED e quanto custa a tela sempre ligada.",
        "text": """
O Venu é o smartwatch do dia a dia da Garmin, com uma tela AMOLED brilhante que mostra um mostrador no seu melhor. Todo mostrador Glean funciona no Venu 4 de 41 e 45 mm, no Venu 3 e 3S, e no Venu 2, 2S e 2 Plus, cada um desenhado para o tamanho da sua tela.

## Trocar o mostrador num Venu

1. Instale o mostrador pelo app Connect IQ Store no celular, com o seu Venu selecionado no topo: [[install-garmin-watch-face|como instalar um mostrador]] explica como.
2. No relógio, toque e segure o mostrador, ou abra as configurações do relógio e escolha o menu do mostrador do relógio.
3. Deslize até o mostrador e selecione. As configurações dele ficam no celular, no app Connect IQ Store.

## Mostradores feitos para o AMOLED

A tela de um Venu mostra pretos profundos e toda a gama de cores. [[norrsken]] põe algarismos grandes sobre a aurora boreal; [[blom]], um galho de cerejeira cujas flores são a sua Body Battery, sob um céu que segue o sol; [[glimt]], uma saudação suave num degradê azul, violeta e rosa.

[[cards:norrsken,blom,glimt]]

## Mostradores elegantes para o Venu menor

No Venu 4 de 41 mm, no Venu 3S e no Venu 2S, um mostrador de detalhes finos se lê como uma joia. [[parla]] tem um mostrador de madrepérola com ponteiros de ouro rosé e pedras lapidadas nas horas; [[krans]], uma guirlanda de rosas que abre uma flor a cada doze avos da sua meta de passos; [[stjarna]], a sua constelação do zodíaco em estrelas reais, com a lua na sua fase real.

[[cards:parla,krans,stjarna]]

## A tela sempre ligada num Venu

Com a tela sempre ligada, um Venu mantém parte da tela acesa enquanto você não está olhando, e a bateria acaba bem mais rápido. Todo mostrador Glean desenha a sua própria versão econômica para esse modo, que acende menos de um décimo dos pixels da tela, e deixa a imagem de fora. Desligue a tela sempre ligada e o mostrador acende quando você levanta o pulso. [[garmin-watch-face-battery-life|Os mostradores e a bateria do seu Garmin]] explica.

## Toque e segure

Num Venu 3 ou 4, toque e segure um dado num mostrador Glean pago e o relógio abre o próprio resumo dele, com todos os detalhes; segure a data para abrir o calendário. O Venu 3 e o 4 também passam a um mostrador a sua pontuação do sono e o seu VO2 máx.

## Quais Venu

O Venu original roda só os mostradores gratuitos e as edições de teste gratuitas, porque a Garmin não vende mostradores pagos para ele. O Venu Sq e o Venu X1 têm telas retangulares, e os nossos mostradores são desenhados para telas redondas.

Quando algo não aparece como deveria, [[garmin-watch-face-not-showing|um mostrador que não instala ou não aparece]] traz as soluções.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Mostradores para Garmin vívoactive 6 e vívoactive 5 · Glean",
        "h1": "Mostradores para o Garmin vívoactive",
        "description": "Mostradores Connect IQ para vívoactive 6 e vívoactive 5: como trocar o mostrador, mostradores "
                       "que combinam com a tela AMOLED brilhante e quais funcionam no vívoactive 4.",
        "text": """
O vívoactive 5 e o 6 têm a mesma tela: um AMOLED redondo e brilhante de 390 por 390 pixels, sensível ao toque e com dois botões. Todo mostrador Glean funciona nos dois, desenhado para essa tela.

## Trocar o mostrador num vívoactive 5 ou 6

1. Instale o mostrador pelo app Connect IQ Store no celular, com o seu vívoactive selecionado no topo: [[install-garmin-watch-face|como instalar um mostrador]] explica como.
2. No relógio, toque e segure o mostrador, ou abra as configurações do relógio e escolha o menu do mostrador do relógio.
3. Deslize até o mostrador e selecione. As configurações dele ficam no celular, no app Connect IQ Store.

Se o mostrador não muda, ou o novo não está na lista, normalmente a instalação ainda não chegou ao relógio: [[garmin-watch-face-not-showing|um mostrador que não instala ou não aparece]] traz as soluções.

## Mostradores para a tela brilhante

O AMOLED do vívoactive faz as cores brilharem. [[lov]] é um galho de bordo cujas folhas de outono são a sua Body Battery, caindo conforme o dia gasta a sua energia; [[raket]] faz um foguete voar em volta do mostrador até a lua enquanto você caminha; [[kompis]] cuida de um bichinho cujo humor acompanha a sua Body Battery.

[[cards:lov,raket,kompis]]

## Para todo dia e todo treino

O vívoactive é usado para tudo, e estes mostradores dão o seu dia num relance: [[ringar]] põe três anéis de meta em volta de uma hora grande e tranquila; [[ruta]] coloca os seus dados em ladrilhos de cor forte, legíveis com o braço esticado; [[vecka]] desenha a sua semana como sete barras em relação à sua meta.

[[cards:ringar,ruta,vecka]]

## Toque e segure

Toque e segure um dado num mostrador Glean pago e o relógio abre o próprio resumo dele, com todos os detalhes; segure a data para o calendário.

## Bateria

Num vívoactive AMOLED, o que decide a bateria é a tela sempre ligada, mais do que qualquer mostrador. Todo mostrador Glean desenha a sua própria versão econômica para esse modo; com ele desligado, o mostrador acende quando você levanta o pulso. [[garmin-watch-face-battery-life|Os mostradores e a bateria do seu Garmin]] explica.

## O vívoactive 4, 4S e 3 Music

A Garmin não vende mostradores pagos para esses relógios, então os nossos mostradores pagos não estão na loja para eles. Os gratuitos estão, [[vila]], [[fjaril]] e [[lykt]], e também as edições de teste gratuitas de [[siffra]], [[kol]], [[gitter]] e [[flyg]]: quando os dois dias de um teste acabam, um [[unlock|código de desbloqueio]] deste site mantém o mostrador.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Mostradores para Garmin Forerunner 165, 170 e 70 · Glean",
        "h1": "Mostradores para o Garmin Forerunner 165",
        "description": "Mostradores Connect IQ para o Forerunner 165 e 165 Music, e o 170 e o 70, que têm a mesma "
                       "tela: como trocar o mostrador e quais combinam com um relógio de corrida AMOLED.",
        "text": """
O Forerunner 165 levou uma tela AMOLED ao relógio de corrida mais acessível da Garmin: 390 por 390 pixels, brilhante e nítida. O Forerunner 170 e o 70 têm a mesma tela, e todo mostrador Glean funciona nos três, edições Music incluídas, desenhado para esse tamanho.

## Trocar o mostrador num Forerunner 165

1. Instale o mostrador pelo app Connect IQ Store no celular, com o seu Forerunner selecionado no topo: [[install-garmin-watch-face|como instalar um mostrador]] explica como.
2. No relógio, a partir do mostrador, mantenha pressionado o botão UP (ele também diz MENU) e escolha o menu do mostrador do relógio.
3. Role até o mostrador e selecione. As configurações dele ficam no celular, no app Connect IQ Store.

## Grande e claro entre uma corrida e outra

Num relógio desse tamanho, um mostrador que se lê num relance no meio da passada vale muito. [[tavla]] põe a hora em algarismos de placa de trânsito com quatro dados em letra grande embaixo; [[siffra]] faz os algarismos tão grandes quanto a tela redonda comporta, e tem uma edição de teste gratuita; [[klar]] empilha as horas sobre os minutos.

[[cards:tavla,siffra,klar]]

## Dados de treino no mostrador

Ponha um espaço no tempo de recuperação e você vê quando está pronto para treinar pesado de novo; a frequência cardíaca, a Body Battery e o estresse mostram como vai o dia. [[lage]] dá a cada dado um veredito, à frente ou atrás; [[kurva]] traça as últimas horas de frequência cardíaca, Body Battery e estresse; [[vecka]] desenha a sua semana como sete barras em relação à sua meta. [[garmin-running-watch-face|Mostradores para corredores]] traz mais.

[[cards:lage,kurva,vecka]]

## Uma imagem no AMOLED

A tela do 165 também faz jus às cores: a aurora boreal de [[norrsken]], a árvore fractal de luz de brasa de [[gren]], o pôr do sol neon sobre o mar de [[kust]].

[[cards:norrsken,gren,kust]]

## Toque e bateria

O Forerunner 165 tem tela sensível ao toque: segure um dado num mostrador Glean pago e o relógio abre o próprio resumo dele, e segure a data para o calendário. Com a tela sempre ligada a bateria acaba mais rápido; todo mostrador Glean desenha a sua própria versão econômica para esse modo, e [[garmin-watch-face-battery-life|os mostradores e a bateria do seu Garmin]] explica a escolha.

O [[garmin-forerunner-watch-faces|guia do Forerunner]] cobre todos os outros Forerunner, e o [[garmin-forerunner-970-watch-faces|guia do Forerunner 970]], o topo de linha.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Mostradores para Garmin Forerunner 970, 965 e 570 · Glean",
        "h1": "Mostradores para o Garmin Forerunner 970",
        "description": "Mostradores Connect IQ para o Forerunner 970 e os 965 e 570 de 47 mm, que têm a mesma tela: "
                       "como trocar o mostrador, mostradores de dados para treinar e imagens para o AMOLED.",
        "text": """
O Forerunner 970 é o relógio de corrida topo de linha da Garmin, com uma tela AMOLED de 454 por 454 pixels; o Forerunner 965 e o 570 de 47 mm têm a mesma, e o 570 de 42 mm tem uma de 390 pixels. Todo mostrador Glean funciona em todos eles, desenhado para cada tamanho.

## Trocar o mostrador num Forerunner 970

1. Instale o mostrador pelo app Connect IQ Store no celular, com o seu Forerunner selecionado no topo: [[install-garmin-watch-face|como instalar um mostrador]] explica como.
2. No relógio, a partir do mostrador, mantenha pressionado o botão UP (ele também diz MENU) e escolha o menu do mostrador do relógio; ou toque e segure o próprio mostrador.
3. Role até o mostrador e selecione. As configurações dele ficam no celular, no app Connect IQ Store.

## Dados para um bloco de treino

Um relógio para treino sério merece um mostrador que mostre onde você está. [[lage]] dá um veredito a cada dado em volta da sua hora grande: à frente ou atrás do seu ritmo, subindo ou descendo. [[knut]] tem seis dados, dois indicadores de meta e ontem, hoje e amanhã dentro de um cordão trançado. [[logg]] mostra sete linhas de dados, cada uma com uma barra rumo à meta ou um minigráfico de duas horas.

[[cards:lage,knut,logg]]

Qualquer espaço pode mostrar o tempo de recuperação, o VO2 máx. ou a pontuação do sono, os dados que o 970 passa a um mostrador e que relógios mais antigos não conseguem: [[garmin-watch-face-icons-explained|o que cada ícone significa]]. [[garmin-running-watch-face|Mostradores para corredores]] traz mais.

## Uma imagem no AMOLED grande

A tela do 970 é grande e nítida o bastante para um mostrador feito sobre uma imagem: a aurora de [[norrsken]], a onda de luz azul-petróleo de [[dyning]], a samambaia fractal de [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Toque e bateria

Segure um dado num mostrador Glean pago e o relógio abre o próprio resumo dele; segure a data para o calendário. Com a tela sempre ligada a bateria acaba mais rápido, por isso todo mostrador Glean desenha a sua própria versão econômica para esse modo: [[garmin-watch-face-battery-life|os mostradores e a bateria do seu Garmin]] explica.

O [[garmin-forerunner-watch-faces|guia do Forerunner]] cobre todos os outros Forerunner, e o [[garmin-forerunner-165-watch-faces|guia do Forerunner 165]], o AMOLED menor.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Mostradores para Garmin fēnix 7 e epix (Gen 2, Pro) · Glean",
        "h1": "Mostradores para o Garmin fēnix 7 e o epix",
        "description": "Mostradores Connect IQ para fēnix 7, 7S, 7X e Pro, e epix Gen 2 e epix Pro: como trocar o "
                       "mostrador, o que combina com memory-in-pixel e AMOLED, e os dados que ele exibe.",
        "text": """
O fēnix 7 e o epix (Gen 2) são o mesmo relógio com dois tipos de tela: o fēnix 7 uma memory-in-pixel, sempre ligada e mais legível sob o sol, o epix uma AMOLED. Todo mostrador Glean funciona em todos eles, do fēnix 7S ao epix Pro de 51 mm, desenhado para cada tela.

## Qual tela o seu tem

- fēnix 7S e 7S Pro: memory-in-pixel, 240 pixels.
- fēnix 7 e 7 Pro: memory-in-pixel, 260 pixels.
- fēnix 7X e 7X Pro, com o Enduro 2 e o tactix 7: memory-in-pixel, 280 pixels.
- epix Pro de 42 mm: AMOLED, 390 pixels. epix (Gen 2) e epix Pro de 47 mm: 416. epix Pro de 51 mm: 454.

## Trocar o mostrador

1. Instale o mostrador pelo app Connect IQ Store no celular, com o seu relógio selecionado no topo: [[install-garmin-watch-face|como instalar um mostrador]] explica como.
2. No relógio, a partir do mostrador, mantenha pressionado o botão MENU (o do meio, à esquerda) e escolha o menu do mostrador do relógio.
3. Role até o mostrador e selecione. As configurações dele ficam no celular, no app Connect IQ Store.

## Num fēnix 7

A memory-in-pixel mostra 64 cores e se lê melhor com muita luz, então combinam com ela mostradores de algarismos grandes e contraste forte, e os segundos continuam correndo com o pulso abaixado. [[klar]] desenha uma hora escura sobre fundo claro; [[blackline]] é um instrumento tático com uma fita de rumo ao vivo, uma bússola no topo do mostrador; [[fjell]] é uma montanha que se enche de neve conforme você se move, sob um céu que segue o sol.

[[cards:klar,blackline,fjell]]

## Num epix

O AMOLED do epix faz uma imagem brilhar: a aurora boreal de [[norrsken]], o mostrador gótico de [[natt]] com a lua na sua fase real, a árvore fractal de luz de brasa de [[gren]]. Em repouso, a tela sempre ligada mantém aceso um mostrador econômico e deixa a imagem de fora: [[garmin-watch-face-battery-life|quanto um mostrador custa de bateria]] explica.

[[cards:norrsken,natt,gren]]

## Os campos de dados

Um fēnix mostra muita coisa, e um mostrador de dados organiza tudo para você conseguir ler: [[datum]] põe os seus dados em volta de uma hora grande e clara; [[karta]] coloca os seus dados e um indicador na borda sobre um mapa topográfico escuro; [[kol]] traz uma hora enorme, dois indicadores em arco e cinco dados sobre carbono trançado. Cada dado é marcado pelo seu ícone: [[garmin-watch-face-icons-explained|o que cada ícone significa]].

[[cards:datum,karta,kol]]

## Toque no fēnix 7 e no epix

Os dois têm tela sensível ao toque: segure um dado num mostrador Glean pago e o relógio abre o próprio resumo dele; segure a data para o calendário. Vai passar para um fēnix 8 ou 9 mais tarde? Um mostrador que você comprou vai junto: veja [[garmin-fenix-8-watch-faces|o fēnix 8]] e [[garmin-fenix-9-watch-faces|o fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Mostrador Garmin não aparece, não instala ou fica na fila · Glean",
        "h1": "Quando um mostrador Garmin não instala, não aparece ou não muda",
        "description": "O que fazer quando um mostrador Connect IQ fica na fila, não instala, não está na lista do "
                       "relógio, não muda, mostra -- ou mostra um símbolo IQ.",
        "text": """
A instalação de um mostrador vai do app Connect IQ Store, pelo Garmin Connect e pelo Bluetooth, até o relógio. Quando um mostrador não aparece, uma dessas etapas ainda não aconteceu. Estas são as causas mais comuns, na ordem em que vale a pena conferir.

## Fica na fila, ou não instala

Um mostrador que diz estar na fila está esperando o relógio sincronizar. Ele passa para o relógio na próxima vez que o relógio sincroniza com o Garmin Connect no seu celular.

1. Mantenha o relógio perto do celular, com o Bluetooth ligado.
2. Abra o Garmin Connect no celular e sincronize o relógio manualmente: puxe a tela principal para baixo, ou use o botão de sincronizar na página do seu dispositivo.
3. Deixe o Garmin Connect aberto até a sincronização terminar; um mostrador leva um ou dois minutos.
4. Continua na fila? Reinicie o relógio e o celular, e sincronize de novo.

Os dois apps devem estar atualizados, e o firmware do relógio também: um app Connect IQ Store ou um firmware antigo é uma causa comum.

## O mostrador não está na lista do relógio

A partir do mostrador, abra a lista de mostradores (mantenha pressionado MENU ou UP e escolha o menu do mostrador do relógio, ou toque e segure o mostrador num relógio com tela sensível ao toque). Se o novo mostrador não estiver lá, a instalação não chegou ao relógio: sincronize como acima. Confira também se o dispositivo escolhido no topo do app Connect IQ Store é o relógio que você está usando: com mais de um Garmin, um mostrador pode ir para o outro.

## O relógio está cheio

Um relógio comporta um número limitado de mostradores, apps e widgets. Quando está cheio, um novo não consegue entrar. No app Connect IQ Store, abra os mostradores instalados do seu relógio e exclua os que você não usa mais, depois sincronize. Um mostrador comprado pode ser instalado de novo a qualquer momento, sem pagar duas vezes.

## O mostrador não muda

O mostrador que você seleciona no relógio é o que ele usa. Se ele volta ao anterior, ou a lista não se mexe, reinicie o relógio. Num relógio com tela sensível ao toque, confira se a tela não está bloqueada.

## Configurações que não pegam

As configurações de um mostrador são salvas no celular e vão para o relógio na próxima sincronização. Salve no app Connect IQ Store, mantenha o relógio perto e sincronize. Se ainda não aparecerem, troque para outro mostrador e volte, o que faz o mostrador ler as configurações de novo.

## O mostrador travou, ou mostra um símbolo IQ

Um mostrador que parou, ou as letras IQ com um ponto de exclamação onde o mostrador deveria estar, significa que o mostrador encontrou um erro. Reinicie o relógio primeiro. Se acontecer de novo, procure na loja uma atualização do mostrador e, se não houver, escreva ao desenvolvedor pelo contato da página dele na loja, como explica a [[help#contact|página de ajuda]]: nós corrigimos o que nos é relatado.

## Um dado mostra --

É o mostrador sendo honesto, não quebrado: ele ainda não tem nada verdadeiro para exibir. O tempo aparece assim que o relógio recebe uma previsão do celular; o nascer e o pôr do sol, assim que ele sabe onde você está. A [[help|página de ajuda]] explica cada caso, e [[garmin-watch-face-icons-explained|o que cada ícone significa]], o resto do mostrador.

## Um teste diz "Teste terminado"

Uma edição de teste gratuita roda o mostrador completo por dois dias, depois bloqueia e mostra um código QR. Para ficar com o mostrador, compre na loja ou pegue aqui um [[unlock|código de desbloqueio]].
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Mostradores Garmin com horário do nascer e pôr do sol · Glean",
        "h1": "Mostradores Garmin com nascer e pôr do sol",
        "description": "Mostradores que exibem o nascer e o pôr do sol: como horário em qualquer espaço, um anel de luz "
                       "de 24 horas, um arco de luz, um céu que segue o sol e a hora dourada.",
        "text": """
O seu Garmin sabe quando o sol nasce e se põe onde você está, e um mostrador pode exibir isso: como o horário do próximo nascer ou pôr do sol, como toda a luz do dia desenhada em volta do mostrador, ou como um céu da cor da hora. Não precisa de GPS: o mostrador usa o local do tempo do seu relógio, ou o da sua última atividade.

## Toda a luz do dia

[[dygn]] desenha o seu dia como um anel de 24 horas com o meio-dia no topo, a luz de hoje acesa em tons quentes do nascer ao pôr do sol e o sol parado na hora de agora, com o nascer e o pôr do sol de hoje embaixo, ou a luz que ainda resta. [[blackline]] tem um arco de luz na parte de baixo da borda que se enche do nascer ao pôr do sol, sob uma fita de rumo ao vivo.

[[cards:dygn,blackline]]

## Um céu que segue o sol

Nestas paisagens o próprio céu diz onde o sol está: aurora, dia, entardecer e noite, calculados a partir da sua localização, nunca só pelo relógio.

- [[fjell]]: uma montanha que se enche de neve conforme você se move.
- [[hav]]: uma enseada cuja maré é a sua Body Battery, com a lua sobre a água depois que escurece.
- [[eng]], [[blom]] e [[lov]]: um campo de lavanda, um galho de cerejeira e um galho de bordo.

[[cards:fjell,hav,eng]]

## O próximo nascer ou pôr do sol em qualquer espaço

Em todo mostrador Glean com dados, qualquer espaço pode mostrar o próximo nascer ou pôr do sol: de manhã, o pôr do sol que vem; depois que escurece, o próximo nascer, marcados por um sol no horizonte. Escolha nas configurações do mostrador: [[customize-garmin-watch-face|como mudar o que o seu mostrador exibe]] explica como. [[siffra]] também passa os algarismos para vermelhos noturnos depois do pôr do sol, para poupar os seus olhos no escuro.

## Hora dourada e hora azul

Para fotógrafos, [[ljus]] é um widget para a própria luz: uma contagem regressiva até a hora dourada e a hora azul no resumo, a luz de hoje em volta do mostrador e uma bússola apontando para o pôr do sol.

[[cards:ljus,siffra]]

## Quando o nascer do sol mostra --

Um mostrador exibe -- até saber onde você está, em vez de chutar. Deixe o relógio receber o tempo pelo Garmin Connect no celular, ou grave uma atividade ao ar livre com GPS, e os horários aparecem. A [[help|página de ajuda]] explica.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Mostradores Garmin com segundos e ponteiro de segundos · Glean",
        "h1": "Mostradores Garmin com segundos",
        "description": "Mostradores com os segundos em algarismos ou um ponteiro de segundos contínuo: por que em algumas "
                       "telas os segundos param ao abaixar o pulso, e quanto custam de bateria.",
        "text": """
Muitos mostradores Connect IQ exibem só horas e minutos. Todo mostrador Glean pago pode exibir os segundos, e tem uma configuração para desligá-los. Se eles continuam correndo com o pulso abaixado depende da tela do seu relógio.

## Um ponteiro de segundos

Nestes mostradores analógicos os segundos têm ponteiro próprio:

- [[visare]]: um ponteiro de segundos fino com um contrapeso redondo que salta ou desliza, sobre um mostrador de doze números grandes.
- [[frost]]: um ponteiro de segundos com um floco de neve como contrapeso, saltando ou deslizando, sobre um mostrador de gelo.
- [[matare]]: um ponteiro de segundos que salta ou desliza em volta de uma minuteria, sobre três indicadores de instrumento.
- [[atelier]]: pequenos segundos deslizando às seis, num contador próprio, como num relógio social.
- [[flyg]]: uma marca laranja que percorre a borda com os segundos, sobre o altímetro de um piloto.

[[cards:visare,frost,matare]]

## Segundos em algarismos

Os mostradores digitais põem os segundos ao lado ou embaixo da hora: [[kol]], ao lado de uma enorme hora branca sobre carbono trançado; [[knut]], ao lado da hora com o número da semana; e [[datum]], com segundos ao vivo junto à data. [[artefact]] faz os dois-pontos de neon entre os tubos nixie pulsarem a cada segundo.

[[cards:kol,knut,artefact]]

## Por que os segundos param com o pulso abaixado

- Numa tela memory-in-pixel, como a de um fēnix 7, um fēnix Solar, um Forerunner 255 ou um Instinct, os segundos correm o tempo todo: a Garmin deixa um mostrador redesenhar uma pequena parte da tela a cada segundo, dentro de um orçamento de energia rígido.
- Numa tela AMOLED, como a de um Venu, um vívoactive 5, um Forerunner 165 ou 970, um fēnix 8 ou um epix, os segundos aparecem enquanto a tela está acesa. A tela sempre ligada os deixa de fora, para poupar a tela e a bateria.

## Quanto custam os segundos

Muito pouco numa tela memory-in-pixel, já que o mostrador redesenha só a pequena área dos segundos. Se você quer cada última hora de bateria, desligue-os nas configurações do mostrador: [[garmin-watch-face-battery-life|os mostradores e a bateria do seu Garmin]] traz as outras configurações, que pesam mais.

[[customize-garmin-watch-face|Como mudar o que o seu mostrador exibe]] explica as configurações de um mostrador, e a página de [[analog|mostradores analógicos]] mostra todos os mostradores com ponteiros.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "Os melhores mostradores Garmin para corredores · Glean",
        "h1": "Mostradores Garmin para corredores",
        "description": "Mostradores para corrida: tempo de recuperação, VO2 máx., frequência cardíaca, Body Battery e a "
                       "atividade da sua semana numa tela, e algarismos grandes para ler em movimento.",
        "text": """
Durante uma corrida o seu relógio mostra as telas de atividade, não o mostrador. O mostrador é o que você olha o resto do dia: se você se recuperou, como vai a sua semana, quanta energia resta para o treino da noite. Estes mostradores reúnem isso numa tela.

## Os dados que importam para um corredor

Em todo mostrador Glean com dados, cada espaço pode mostrar qualquer um de até vinte dados. Para um corredor, os úteis são:

- Tempo de recuperação: as horas até você estar pronto para treinar pesado de novo.
- VO2 máx.: a medida da Garmin do seu condicionamento, nos relógios que o informam.
- A frequência cardíaca agora, e a Body Battery e o estresse, para saber como você está hoje.
- Pontuação do sono, para saber como foi a noite passada.
- Minutos de intensidade da semana, distância e passos de hoje.

Nos relógios atuais, um espaço de Distância também pode mostrar a distância corrida nesta semana, contada a partir do primeiro dia da semana do seu relógio. [[customize-garmin-watch-face|Como mudar o que o seu mostrador exibe]] explica como, e [[garmin-watch-face-icons-explained|o que cada ícone significa]], os desenhos ao lado deles.

## Mostradores feitos sobre os seus dados

[[lage]] dá um veredito a cada dado em volta da sua hora grande, à frente ou atrás do seu ritmo, sobre um gráfico das últimas horas. [[kurva]] traça a frequência cardíaca, a Body Battery, o estresse e a pressão das últimas horas, cada um com a sua máxima e a sua mínima. [[vecka]] desenha a sua semana como sete barras, cada dia em relação à sua meta, com os dias da semana passada ainda por vir em contorno, para que sempre haja algo a superar.

[[cards:lage,kurva,vecka]]

## Legíveis em movimento

Num trote de aquecimento ou na volta para casa, um mostrador que se lê num relance vale mais que um carregado. [[tavla]] põe a hora em algarismos de placa de trânsito com quatro dados em letra grande; [[ruta]] coloca cada dado num ladrilho de cor forte; [[ringar]] põe três anéis de meta em volta de uma hora grande e tranquila.

[[cards:tavla,ruta,ringar]]

## Cada passo conta para algo

[[one-more-step]] soma a distância que o seu relógio mede todo dia numa viagem em volta do equador, 40.075 km, com distâncias famosas para ultrapassar no caminho: todas as suas corridas e caminhadas contam.

Os guias do [[garmin-forerunner-watch-faces|Forerunner]], do [[garmin-forerunner-165-watch-faces|Forerunner 165]] e do [[garmin-forerunner-970-watch-faces|Forerunner 970]] mostram o que combina com cada tela.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Os melhores mostradores analógicos para Garmin: ponteiros e dados · Glean",
        "h1": "Mostradores analógicos para Garmin",
        "description": "Mostradores analógicos Connect IQ com ponteiros de verdade: um relógio social, um mostrador fácil "
                       "de ler, um painel de instrumentos, o altímetro de um piloto e mais, com os seus dados em volta.",
        "text": """
Um mostrador analógico se lê num relance, pelo ângulo dos ponteiros, antes de você ler um único algarismo. Estes mostradores são desenhados como mostradores de relógio de verdade, cada um com a sua personalidade, e mantêm os seus dados à mão em volta deles.

## Clássicos e elegantes

[[atelier]] é um relógio social para um smartwatch: um mostrador guilhochê raiado, ponteiros dauphine polidos, uma janela de dia e data e três contadores, com o seu nome ou as suas iniciais abaixo do doze. [[parla]] é uma joia: um mostrador de madrepérola, ponteiros de ouro rosé e uma pedra lapidada em cada hora. [[frost]] é um mostrador de inverno feito de gelo, com índices de cristal e um floco de neve no centro que cresce com os seus passos.

[[cards:atelier,parla,frost]]

## Fáceis de ler

[[visare]] tem doze números grandes e dois ponteiros que você não confunde: o das horas curto, largo e branco, e o dos minutos longo e colorido. É feito para ser lido sem óculos.

## Instrumentos

[[matare]] é um painel de instrumentos: três indicadores com escalas e agulhas, quatro dados nos cantos e ponteiros contornados para serem lidos por cima de tudo. [[flyg]] é o altímetro de um piloto, com largos ponteiros brancos e a sua altitude nas janelas; tem uma edição de teste gratuita. [[dack]] é uma roda de corrida vista de lado, com o pneu se enchendo com os seus passos.

[[cards:matare,flyg,dack]]

## Com uma história

[[natt]] é um mostrador gótico com a lua na sua fase real numa janela às seis. [[skold]] é um escudo viking redondo cujas 24 runas brilham uma a uma conforme os seus passos enchem a meta.

[[cards:natt,skold,visare]]

## Os segundos e o mostrador em repouso

A maioria destes mostradores tem ponteiro de segundos, saltando ou deslizando, ou desligado: [[garmin-watch-face-with-seconds|mostradores com segundos]] explica quando ele corre. Num relógio AMOLED em repouso, cada um mantém um mostrador econômico, com os ponteiros em contorno; [[atelier]] acende só 1% da tela.

A página de [[analog|mostradores analógicos]] mostra todos juntos.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Mostradores simples e minimalistas para Garmin · Glean",
        "h1": "Mostradores simples e minimalistas para Garmin",
        "description": "Mostradores Connect IQ limpos, sem nada de que você não precise: um grid suíço, algarismos "
                       "grandes, o horizonte de um planeta, três anéis tranquilos e como simplificar qualquer mostrador.",
        "text": """
Um mostrador minimalista mostra primeiro a hora e mantém todo o resto em silêncio. Estes são desenhados assim: uma ideia forte cada um, muito preto e dados só onde você pedir.

## A hora, e pouco mais

[[stor]] põe as horas sobre os minutos em algarismos tão altos quanto o seu relógio permite. [[klar]] também empilha a hora, tão grande quanto a tela permite, com um dado de cada lado. [[siffra]] faz os algarismos tão grandes quanto a tela redonda comporta, com um indicador de cada lado; tem uma edição de teste gratuita.

[[cards:stor,klar,siffra]]

## Design que chama a atenção

[[gitter]] é o Estilo Tipográfico Internacional no seu pulso: um grid de seis colunas, horas pesadas sobre os minutos na sua cor de destaque, três dados nas células do grid. [[horisont]] tem um planeta escuro surgindo no mostrador, o horizonte uma linha fina de luz que cresce com os seus passos, em preto e branco ou num de quatro tons. [[ringar]] põe três anéis de meta tranquilos em volta de uma hora grande.

[[cards:gitter,horisont,ringar]]

## Calmo como papel

Um mostrador gratuito se lê como um leitor de e-books: [[vila]] põe uma hora grande com serifa sobre uma ampulheta gravada cuja areia escorre enquanto você caminha.

[[cards:vila]]

## Deixe qualquer mostrador mais simples

Todo mostrador Glean deixa você desligar os dados, um a um, nas configurações, e esconder os segundos. Menos se lê mais rápido e gasta um pouco menos de bateria: [[customize-garmin-watch-face|como mudar o que o seu mostrador exibe]] explica como. A página de [[simple|mostradores simples]] mostra todos juntos, e [[easy-to-read-garmin-watch-face|mostradores fáceis de ler]], os feitos para ler sem óculos.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Árvore de Natal no Garmin: como colocar uma árvore de Natal no seu relógio · Glean",
        "h1": "Como colocar uma árvore de Natal no seu relógio Garmin",
        "description": "Uma árvore de Natal no seu Garmin em dois minutos: um mostrador cuja árvore você enfeita enquanto "
                       "caminha, luz por luz, com uma estrela na sua meta e a contagem regressiva para o Natal.",
        "text": """
Uma árvore de Natal no seu Garmin é um mostrador: você o instala pelo celular, e o relógio o usa até você escolher outro. Este faz mais do que ficar parado: é você quem enfeita a árvore, a cada passo.

## Passo a passo

1. No celular, abra o app Connect IQ Store e confira se o seu relógio está selecionado no topo.
2. Procure Gran, ou abra [[gran]] aqui e escolha o botão da loja.
3. Escolha Instalar. Gran é pago uma vez, pela Garmin; mantenha o relógio perto do celular enquanto ele sincroniza.
4. No relógio, mantenha pressionado o botão Menu, escolha Mostrador e selecione Gran. Num Venu ou vívoactive com tela sensível ao toque, mantenha o dedo sobre o próprio mostrador.

[[cards:gran]]

## Enfeite a árvore enquanto se move

[[gran]] é um pinheiro numa noite de neve com 24 luzes nos galhos. De manhã elas estão apagadas e acendem uma a uma conforme os seus passos se somam; a estrela no topo acende quando você atinge a meta do dia. Caminhe mais e a árvore fica toda enfeitada; descanse e ela espera por você. Nas configurações, as luzes podem seguir o seu Body Battery, os minutos de intensidade ou os andares em vez dos passos.

## Os dias até o Natal embaixo da árvore

Gran conta os dias até o dia de Natal embaixo da árvore, ao lado dos presentes. Ele também pode contar até a véspera de Natal ou o Réveillon, ou deixar a contagem desligada, e os seus quatro dados mostram frequência cardíaca, o tempo, Body Battery e mais.

## Do seu jeito

- Cinco temas: Midnight, Snowfall, Nordic, Gold e Candy
- Luzes coloridas, branco quente, dourado ou azul
- Neve caindo leve, forte ou nenhuma, e neve nos galhos ou não
- 12 ou 24 horas, segundos e data ligados ou desligados

## Uma árvore gigante, ou uma árvore num globo de neve

[[julnatt]] coloca números grandes e fáceis de ler sobre uma árvore gigante iluminada numa praça coberta de neve. [[glob]] guarda uma casinha, a sua árvore de Natal e o trenó do Papai Noel num globo de neve, e tem uma edição de teste gratuita: instale e o mostrador inteiro funciona por dois dias antes de você decidir. Para ficar com ele, compre-o na loja ou pegue aqui um [[unlock|código de desbloqueio]].

[[cards:julnatt,glob]]

## Quando a árvore não aparece

Um mostrador que fica na fila, ou nunca aparece no relógio, ainda não chegou até ele: [[garmin-watch-face-not-showing|um mostrador que não instala ou não aparece]] mostra as soluções, e [[install-garmin-watch-face|como instalar um mostrador]] cada passo.

## Mais para a temporada

O trenó do Papai Noel cruzando a lua, o próprio Papai Noel, uma família de bonecos de neve e um suéter de Natal que se tricota enquanto você caminha: a página de [[christmas|mostradores de Natal]] mostra todos.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Mostradores Garmin com contagem regressiva para o Ano Novo: fogos, champanhe, meia-noite · Glean",
        "h1": "Mostradores Garmin com contagem regressiva para o Ano Novo",
        "description": "Conte até o Ano Novo no seu Garmin: fogos que acendem com os seus passos, uma torre de champanhe, "
                       "um relógio com algarismos romanos para a meia-noite e um mostrador para a sua resolução.",
        "text": """
No Réveillon o seu relógio faz a contagem: os dias até o Ano Novo durante todo o mês de dezembro e, na maioria destes mostradores, as horas e os minutos no último dia e os segundos finais até a meia-noite. Eles funcionam nos relógios Garmin redondos, do fēnix e do Forerunner ao Venu e ao vívoactive.

## Fogos que são os seus dados

[[salva]] solta três fogos sobre uma cidade à noite, e cada um é um medidor: os seus raios acendem um a um conforme os seus passos, o Body Battery ou a frequência cardíaca sobem, e na meta ele se abre com um segundo anel de faíscas. A contagem fica nos telhados, sob uma hora grande e forte.

[[nyar]] coloca números grandes e fáceis de ler sob os fogos do Réveillon sobre uma cidade antiga com neve, com os dias até o Ano Novo, um dado à sua escolha e uma barra de meta.

[[cards:salva,nyar]]

## Champanhe à meia-noite

[[bubbel]] é art déco em dourado sobre preto: uma torre de taças de champanhe que se enche taça por taça com os seus passos, quatro dados, uma hora elegante e a contagem para o Ano Novo ao lado de uma garrafa de espumante.

## Uma torre de relógio às doze

[[tolv]] é um mostrador analógico clássico para a meia-noite: algarismos romanos com o XII em dourado, ponteiros dourados, um submostrador com a contagem para o Ano Novo e confete caindo sobre o mostrador das dez para a meia-noite até a uma da manhã.

[[cards:bubbel,tolv]]

## Uma estrelinha que queima com o seu dia

[[bloss]] curva uma estrelinha pela borda, que vai queimando conforme o dia passa, sob uma hora em neon brilhante, com três etiquetas para a contagem, a sua frequência cardíaca e os seus passos.

## Cumpra a sua resolução

[[lofte]] mostra o ano inteiro como um relógio: doze calendários mensais em que cada dia em que você atinge a meta acende, com a sua sequência e os dias cumpridos no centro. Escolha passos, andares ou minutos de intensidade como resolução. Até a meia-noite ele conta até o Ano Novo; em 1º de janeiro começa um ano novo.

[[cards:bloss,lofte]]

## Depois da meia-noite

No dia de Ano Novo, Salva, Bubbel, Tolv e Bloss mostram os algarismos do novo ano. Se preferir ver outra coisa, o lugar da contagem aceita qualquer outro dado deles o ano todo. Dos [[christmas|mostradores de Natal]], [[gran]], [[tomte]] e [[snemand]] também podem contar até o Réveillon.

## Como instalar um

Abra o app Connect IQ Store no celular com o seu relógio selecionado, procure o mostrador pelo nome ou abra-o pela página dele aqui, e escolha Instalar. [[install-garmin-watch-face|Como instalar um mostrador]] explica cada passo.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Mostrador de Ano Novo Chinês para Garmin: contagem para o Ano Novo Lunar 2027 · Glean",
        "h1": "Um mostrador de Ano Novo Chinês para Garmin",
        "description": "Conte no seu Garmin até o Ano Novo Lunar em 6 de fevereiro de 2027, o Ano da Cabra, sob lanternas "
                       "vermelhas, com números grandes, os seus dados e uma barra de meta.",
        "text": """
O Ano Novo Lunar de 2027 cai no sábado, 6 de fevereiro, o primeiro dia do Ano da Cabra. [[varfest]] faz a contagem no seu Garmin, sob lanternas vermelhas penduradas sobre uma rua antiga à noite.

[[cards:varfest]]

## A contagem

Uma pequena lanterna e os dias que faltam ficam ao lado da hora. Durante a festa, do dia de Ano Novo até o Festival das Lanternas, no décimo quinto dia, a lanterna aparece sozinha; depois o mostrador conta até o do ano seguinte, com as datas até 2038 já incluídas, pronto para cada Festival da Primavera que vier.

## Uma hora fácil de ler

A hora ocupa uma linha, tão larga quanto a tela redonda permite: as horas em branco, os minutos na cor do seu tema, cada algarismo contornado para ficar nítido sobre as lanternas. A data aparece no idioma do seu relógio, com os segundos ao lado da hora e a bateria no topo.

## Os seus dados

- Dois dados: a contagem, frequência cardíaca, o tempo, passos, Body Battery, pontuação do sono e mais, entre vinte fontes
- Uma barra de meta para passos, andares, minutos de intensidade, Body Battery, bateria ou estresse
- Quatro temas, Gold, Red, Jade e Blossom, ou a imagem desligada para um mostrador preto e simples
- 12 ou 24 horas, °C ou °F

## Como instalar

Abra o app Connect IQ Store no celular com o seu relógio selecionado, procure Varfest ou abra-o pela página dele aqui, e escolha Instalar. [[install-garmin-watch-face|Como instalar um mostrador]] explica cada passo.

## Mais mostradores de festa

Os [[christmas|mostradores de Natal]] contam até o Natal, e [[garmin-new-year-countdown-watch-face|os mostradores com contagem para o Ano Novo]] até a meia-noite de 31 de dezembro.
""",
    },
]
