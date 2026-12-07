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
]
