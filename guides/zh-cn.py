"""The guides in Simplified Chinese: guides/en.py's, translated; the syntax
is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "如何在 Garmin 手表上安装表盘 · Glean",
        "h1": "如何在 Garmin 手表上安装表盘",
        "description": "一分钟内从手机安装 Connect IQ 表盘，在手表上切换表盘，修改表盘设置，并删除不再使用的表盘。",
        "text": """
每一款支持 Connect IQ 的 Garmin 手表都可以使用非 Garmin 制作的表盘：fēnix、epix、Forerunner、Venu、vívoactive、Instinct、Enduro、MARQ 等等。表盘通过手机上的 Garmin Connect IQ Store 应用安装，安装后会一直留在手表上。

## 从手机安装表盘

1. 从 App Store 或 Google Play 安装 Connect IQ Store 应用，并用你的 Garmin 账户登录：就是 Garmin Connect 使用的那个账户。
2. 确认应用顶部选中的是你的手表。如果你有多款 Garmin 设备，商店只显示能在所选设备上运行的表盘。
3. 在商店里按名称搜索表盘，或从本站的表盘页面进入：每个表盘页面都有一个按钮，可在商店中打开它。
4. 选择安装。付费表盘会先请你通过 Garmin 一次性付款。
5. 同步时让手表靠近手机。下载完成后，表盘就会出现在手表上。

## 在手表上切换表盘

在表盘界面长按菜单键，选择表盘菜单；在带触摸屏的 Venu 或 vívoactive 上，也可以直接长按表盘。滑动浏览已安装的表盘，选择一个即可使用。Garmin 自带的表盘仍在列表中，随时可以换回去。

## 修改表盘显示的内容

表盘的设置在手机上修改，而不是在手表上。在 Connect IQ Store 应用中打开手表已安装的表盘，选择该表盘，再选择设置。保存后，手表会在下次同步时应用更改。[[customize-garmin-watch-face|如何修改表盘显示的内容]] 介绍了可以选择的项目。

## 删除表盘

在应用中同一个已安装表盘列表里，选择表盘并删除。手表能容纳的表盘和应用数量有限，所以值得删掉不再使用的表盘。已购买的表盘可以随时重新安装，无需再次付款。

## 先试用，再付款

[[siffra]]、[[kol]]、[[gitter]]、[[flyg]] 和 [[glob]] 在商店里各有一个免费试用版：像安装其他表盘一样安装它，完整表盘可使用两天，再决定是否购买。想要保留，可以在商店购买表盘，或在本站购买[[unlock|解锁码]]。

[[cards:siffra,kol,glob]]

## 当某项显示 --

表盘在还没有真实数据可显示的地方会显示 --：天气要等手表通过手机上的 Garmin Connect 收到预报，日出日落要等手表知道你在哪里。[[help|帮助页面]]（英文）逐一解释了每种情况。
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "如何修改 Garmin 表盘显示的内容 · Glean",
        "h1": "如何修改 Garmin 表盘显示的内容",
        "description": "选择 Connect IQ 表盘的读数、颜色和时间格式：心率、Body Battery、天气、日出、12 或 24 小时制，以及值得了解的设置。",
        "text": """
大多数 Connect IQ 表盘把选择权交给你：哪些读数放在哪里、用什么颜色、是否显示秒。Garmin 把这些选择保存在手机上，让表盘本身保持简单。

## 设置在哪里

1. 在手机上打开 Connect IQ Store 应用，并在顶部选中你的手表。
2. 打开手表已安装的表盘，选择该表盘。
3. 选择设置，修改你想改的内容并保存。
4. 让手表靠近手机：它会在下次同步时应用更改。

## 可以选择什么

在 Glean 表盘上，每个显示读数的位置都可以从多达二十种数据源中任选其一，也可以留空：

- 心率、步数、卡路里、距离、楼层和强度分钟数
- Body Battery、压力、呼吸和脉搏血氧
- 天气及当天最高最低温度、日出和日落
- 气压和海拔
- 恢复时间，以及较新手表上的最大摄氧量和睡眠分数
- 通知和手表电量

刻度、圆环和弧线需要有目标或完整刻度的数据源：步数、Body Battery、压力、楼层、强度分钟数或电量。

## 颜色、时间格式和秒

大多数表盘都有主题或配色可选。以数字显示时间的付费表盘会跟随手表的 12 或 24 小时制设置，也可以由你指定；付费表盘按手表的设置或你的选择以 °C 或 °F 显示温度；每款付费表盘都有"秒"设置，默认开启。

## 长按读数即可打开

在带触摸屏且固件为最新的手表上，长按付费 Glean 表盘上的某个读数：手表会打开它自己的该项概览，也就是你滑动浏览时会看到的那一页，包含全部细节。长按日期可打开日历。

## 可选项最多的表盘

[[datum]] 有六个读数和两个表圈刻度；[[lage]] 有六个读数，每个都会告诉你是否在正轨上，下方还有最近几小时的图表；[[knut]] 有六个读数和两个目标刻度；[[ruta]] 有五个，放在醒目的彩色方块上。[[data|我们所有的数据表盘]]都以同样的方式设置。

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Garmin Instinct 3、Instinct E 和 Instinct 2 表盘 · Glean",
        "h1": "Garmin Instinct 表盘",
        "description": "专为 Instinct 黑白屏幕及其圆形小窗设计的 Connect IQ 表盘：哪些可在 Instinct 3 Solar、Instinct E 和 Instinct 2 上运行，以及如何免费试用。",
        "text": """
Instinct 的屏幕和其他任何 Garmin 都不一样：黑白显示，切成半八角形，右上角有一个小小的圆形窗口。为圆形彩色屏幕设计的表盘放不进去，所以能在 Instinct 上运行的 Connect IQ 表盘少之又少。[[kol]]、[[gitter]] 和 [[flyg]] 就是为它绘制的：每一款都围绕圆窗布局并充分利用它，每一款都有黑底亮字和浅底暗字两种版本。

[[cards:kol,gitter,flyg]]

## Kol：大号时间和你的数据

[[kol]] 是一款战术风格表盘：一条碳纤维斜纹带，时间大到面板所能容纳的极限并带有秒，一条步数条和三个带标签的读数。圆窗中是显示心率的圆环，旁边是日期和 Body Battery 条。

## Gitter：瑞士网格

[[gitter]] 用极粗的无衬线字体把小时叠在分钟上方，分钟在黑色方块中反白，秒在圆窗中反白，网格单元里放着三个读数。

## Flyg：飞行员的高度表

[[flyg]] 在圆窗旁放置一个飞机高度表，用宽大的指针显示时和分，并把圆窗变成它的高度鼓：像飞行员那样读出你的海拔。

## 哪些 Instinct

- Instinct 3 Solar 45 毫米和 50 毫米、Instinct E 40 毫米和 45 毫米：Garmin 商店出售这三款表盘及其免费试用版。
- Instinct 2、Instinct 2S、Instinct 2X Solar 和 Descent G1：Garmin 不在这些手表上出售付费表盘，所以免费试用版就是入口。从商店安装试用版，两天试用期结束后，用本站的[[unlock|解锁码]]即可让它永久留在你的手表上。

指针真实划过屏幕的 Instinct Crossover，以及彩色的 Instinct 3 AMOLED，目前还不在列表中。

## 圆形手表同样可用

这三款表盘也能在圆形彩色 Garmin 手表上运行，从 fēnix、Forerunner 到 Venu，所以换表时表盘也能跟着你。[[instinct|Instinct 页面]]把它们放在一起展示，[[install-garmin-watch-face|如何安装表盘]]则逐步讲解安装方法。
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Garmin fēnix 8 表盘：AMOLED、Solar 和 Pro · Glean",
        "h1": "Garmin fēnix 8 表盘",
        "description": "适用于每款 fēnix 8 的 Connect IQ 表盘：哪些适合 AMOLED、哪些适合 Solar 的 MIP 屏幕和 Pro，以及表盘在它上面能做到哪些旧款手表做不到的事。",
        "text": """
每一款 Glean 表盘都能在每一款 fēnix 8 上运行：43、47 和 51 毫米的 AMOLED 版，47 和 51 毫米的 Solar 版，以及包括 MicroLED 在内的 fēnix 8 Pro，还有屏幕相同的 tactix 8 和 quatix 8。哪款表盘适合你的手表，首先取决于屏幕。

## AMOLED 屏幕

AMOLED 能显示深邃的黑色和完整的色彩，所以以画面为主的表盘在它上面效果最好：[[norrsken]] 的极光、[[gren]] 发光的分形树、[[julnatt]] 雪中广场上的圣诞树。手表静置时，常亮模式会去掉画面，只保留简洁、调暗的表盘，让屏幕耗电很少。

[[cards:norrsken,gren,julnatt]]

## Solar 屏幕

Solar 的 MIP（像素内存）屏幕始终点亮，在强烈阳光下最清晰，有 64 种颜色。适合数字大、对比鲜明的表盘：[[klar]] 在这里以浅色底配深色时间，[[stor]] 有 Paper 主题，[[siffra]] 把小时叠在分钟上方，大到屏幕所能容纳的极限。在这种屏幕上，手表静置时秒数也会继续走动。

[[cards:klar,stor,siffra]]

## fēnix 8 带来的新能力

- 触摸：长按付费 Glean 表盘上的读数，手表会打开它自己的该项概览；长按日期可打开日历。
- 最大摄氧量和睡眠分数，旧款手表无法提供给表盘的读数。
- 足以在表盘背后放一张生成画面的内存，所以我们的画面表盘只在较新的手表上运行。

## 户外数据

fēnix 是为户外长途而生的手表，数据表盘把你要查看的一切放在一屏上：[[karta]] 在深色地形图上放置七个读数，[[knut]] 有六个读数和两个目标刻度，[[lage]] 有六个读数，每个都告诉你是超前还是落后，并附最近几小时的图表。[[flyg]] 像飞行员的高度表一样读出你的海拔。

[[cards:karta,knut,lage]]

每个表盘的页面都列出了它支持的手表，[[install-garmin-watch-face|如何安装表盘]]则逐步讲解安装方法。
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "显示 Body Battery 的 Garmin 表盘 · Glean",
        "h1": "显示 Body Battery 的 Garmin 表盘",
        "description": "显示你的 Body Battery 的表盘：以数字、刻度、最近几小时的图表，或随它变化的画面呈现，从飘落的树叶到退去的潮水。",
        "text": """
Body Battery 是 Garmin 对你储备能量的估算，范围 0 到 100：睡眠和休息时充电，活动和压力会消耗它。Garmin 自带的表盘即使显示它，也只是塞进一个小格子里。这些表盘把它放在你一眼就能看到的地方。

## 画面就是你的 Body Battery

在这些表盘上，画面本身就告诉你还剩多少：

- [[lov]]：休息充足时，十八片红、橙、金色的叶子都挂在枝头；随着一天消耗你的能量，它们纷纷飘落到下方的山坡上。
- [[blom]]：睡个好觉后，每一朵樱花都盛开着，然后一朵接一朵地合上。
- [[eng]]：一片一直开到地平线的薰衣草田，渐渐退回花苞。
- [[hav]]：早晨潮水涨到沙丘脚下，随着一天过去慢慢退去。
- [[fjaril]]：一只彩色玻璃蝴蝶，玻璃从翅尖往下一格格变暗。它是免费的。

[[cards:lov,hav,fjaril]]

## 最近几小时的图表

[[kurva]] 把 Body Battery 与心率、压力、气压或海拔并排绘制，最多回溯十二小时，并标出这段时间的最高值和最低值。[[lage]] 在时间下方绘制最近 4、12 或 24 小时的图表，[[logg]] 则给它单独一行，配一条十格的进度条。

## 刻度或圆环

[[kol]] 默认在表圈的两条弧线之一上显示 Body Battery，[[datum]] 可以把它放在表圈刻度上，[[ringar]] 可以放在它的三个目标圆环之一上。

[[cards:kurva,kol,ringar]]

## 任意位置，任意表盘

在每一款带读数的 Glean 表盘上，任何位置都可以显示 Body Battery：在 Connect IQ Store 应用的表盘设置中选择即可。[[customize-garmin-watch-face|如何修改表盘显示的内容]]讲解了具体做法。只要手表能测量 Body Battery，表盘就能显示它。
""",
    },
]
