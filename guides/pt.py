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
        "title": "Mostradores para Garmin Forerunner 265, 965, 570 e 970 · Glean",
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
]
