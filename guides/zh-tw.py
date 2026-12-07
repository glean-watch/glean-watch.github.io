"""The guides in Traditional Chinese: guides/en.py's, translated; the syntax
is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "如何在 Garmin 手錶上安裝錶面 · Glean",
        "h1": "如何在 Garmin 手錶上安裝錶面",
        "description": "一分鐘內從手機安裝 Connect IQ 錶面，在手錶上切換錶面，修改錶面設定，並刪除不再使用的錶面。",
        "text": """
每一款支援 Connect IQ 的 Garmin 手錶都可以使用非 Garmin 製作的錶面：fēnix、epix、Forerunner、Venu、vívoactive、Instinct、Enduro、MARQ 等等。錶面透過手機上的 Garmin Connect IQ Store 應用程式安裝，安裝後會一直留在手錶上。

## 從手機安裝錶面

1. 從 App Store 或 Google Play 安裝 Connect IQ Store 應用程式，並用你的 Garmin 帳戶登入：就是 Garmin Connect 使用的那個帳戶。
2. 確認應用程式頂端選取的是你的手錶。如果你有多款 Garmin 裝置，商店只會顯示能在所選裝置上執行的錶面。
3. 在商店裡依名稱搜尋錶面，或從本站的錶面頁面進入：每個錶面頁面都有一個按鈕，可在商店中開啟它。
4. 選擇安裝。付費錶面會先請你透過 Garmin 一次性付款。
5. 同步時讓手錶靠近手機。下載完成後，錶面就會出現在手錶上。

## 在手錶上切換錶面

在錶面畫面長按選單鍵，選擇錶面選單；在有觸控螢幕的 Venu 或 vívoactive 上，也可以直接長按錶面。捲動瀏覽已安裝的錶面，選擇一個即可使用。Garmin 內建的錶面仍在清單中，隨時可以換回去。

## 修改錶面顯示的內容

錶面的設定在手機上修改，而不是在手錶上。在 Connect IQ Store 應用程式中開啟手錶已安裝的錶面，選擇該錶面，再選擇設定。儲存後，手錶會在下次同步時套用變更。[[customize-garmin-watch-face|如何修改錶面顯示的內容]]介紹了可以選擇的項目。

## 刪除錶面

在應用程式中同一個已安裝錶面清單裡，選擇錶面並刪除。手錶能容納的錶面和應用程式數量有限，所以值得刪掉不再使用的錶面。已購買的錶面可以隨時重新安裝，不必再次付款。

## 先試用，再付款

[[siffra]]、[[kol]]、[[gitter]]、[[flyg]] 和 [[glob]] 在商店裡各有一個免費試用版：像安裝其他錶面一樣安裝它，完整錶面可使用兩天，再決定是否購買。想要保留，可以在商店購買錶面，或在本站購買[[unlock|解鎖碼]]。

[[cards:siffra,kol,glob]]

## 當某項顯示 --

錶面在還沒有真實資料可顯示的地方會顯示 --：天氣要等手錶透過手機上的 Garmin Connect 收到預報，日出日落要等手錶知道你在哪裡。[[help|說明頁面]]（英文）逐一解釋了每種情況。
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "如何修改 Garmin 錶面顯示的內容 · Glean",
        "h1": "如何修改 Garmin 錶面顯示的內容",
        "description": "選擇 Connect IQ 錶面的讀數、顏色和時間格式：心率、Body Battery、天氣、日出、12 或 24 小時制，以及值得了解的設定。",
        "text": """
大多數 Connect IQ 錶面把選擇權交給你：哪些讀數放在哪裡、用什麼顏色、是否顯示秒。Garmin 把這些選擇保存在手機上，讓錶面本身保持簡單。

## 設定在哪裡

1. 在手機上開啟 Connect IQ Store 應用程式，並在頂端選取你的手錶。
2. 開啟手錶已安裝的錶面，選擇該錶面。
3. 選擇設定，修改你想改的內容並儲存。
4. 讓手錶靠近手機：它會在下次同步時套用變更。

## 可以選擇什麼

在 Glean 錶面上，每個顯示讀數的位置都可以從多達二十種資料來源中任選其一，也可以留空：

- 心率、步數、卡路里、距離、樓層和熱血時間
- Body Battery、壓力、呼吸和脈搏血氧
- 天氣及當天最高最低溫、日出和日落
- 氣壓和海拔
- 恢復時間，以及較新手錶上的最大攝氧量和睡眠分數
- 通知和手錶電量

刻度、圓環和弧線需要有目標或完整刻度的資料來源：步數、Body Battery、壓力、樓層、熱血時間或電量。

## 顏色、時間格式和秒

大多數錶面都有主題或配色可選。以數字顯示時間的付費錶面會跟隨手錶的 12 或 24 小時制設定，也可以由你指定；付費錶面依手錶的設定或你的選擇以 °C 或 °F 顯示溫度；每款付費錶面都有「秒」設定，預設開啟。

## 長按讀數即可開啟

在有觸控螢幕且韌體為最新的手錶上，長按付費 Glean 錶面上的某個讀數：手錶會開啟它自己的該項概覽，也就是你捲動瀏覽時會看到的那一頁，包含所有細節。長按日期可開啟行事曆。

## 可選項最多的錶面

[[datum]] 有六個讀數和兩個錶圈刻度；[[lage]] 有六個讀數，每個都會告訴你是否在正軌上，下方還有最近幾小時的圖表；[[knut]] 有六個讀數和兩個目標刻度；[[ruta]] 有五個，放在醒目的彩色方塊上。[[data|我們所有的資料錶面]]都以同樣的方式設定。

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Garmin Instinct 3、Instinct E 和 Instinct 2 錶面 · Glean",
        "h1": "Garmin Instinct 錶面",
        "description": "專為 Instinct 黑白螢幕及其圓形小窗設計的 Connect IQ 錶面：哪些可在 Instinct 3 Solar、Instinct E 和 Instinct 2 上執行，以及如何免費試用。",
        "text": """
Instinct 的螢幕和其他任何 Garmin 都不一樣：黑白顯示，切成半八角形，右上角有一個小小的圓形窗口。為圓形彩色螢幕設計的錶面放不進去，所以能在 Instinct 上執行的 Connect IQ 錶面少之又少。[[kol]]、[[gitter]] 和 [[flyg]] 就是為它繪製的：每一款都圍繞圓窗排版並充分利用它，每一款都有黑底亮字和淺底暗字兩種版本。

[[cards:kol,gitter,flyg]]

## Kol：大字時間和你的資料

[[kol]] 是一款戰術風格錶面：一條碳纖維斜紋帶，時間大到面板所能容納的極限並帶有秒，一條步數條和三個附標籤的讀數。圓窗中是顯示心率的圓環，旁邊是日期和 Body Battery 條。

## Gitter：瑞士網格

[[gitter]] 用極粗的無襯線字體把小時疊在分鐘上方，分鐘在黑色方塊中反白，秒在圓窗中反白，網格單元裡放著三個讀數。

## Flyg：飛行員的高度表

[[flyg]] 在圓窗旁放置一個飛機高度表，用寬大的指針顯示時和分，並把圓窗變成它的高度鼓：像飛行員那樣讀出你的海拔。

## 哪些 Instinct

- Instinct 3 Solar 45 公釐和 50 公釐、Instinct E 40 公釐和 45 公釐：Garmin 商店販售這三款錶面及其免費試用版。
- Instinct 2、Instinct 2S、Instinct 2X Solar 和 Descent G1：Garmin 不在這些手錶上販售付費錶面，所以免費試用版就是入口。從商店安裝試用版，兩天試用期結束後，用本站的[[unlock|解鎖碼]]即可讓它永久留在你的手錶上。

指針真實劃過螢幕的 Instinct Crossover，以及彩色的 Instinct 3 AMOLED，目前還不在清單中。

## 圓形手錶同樣可用

這三款錶面也能在圓形彩色 Garmin 手錶上執行，從 fēnix、Forerunner 到 Venu，所以換錶時錶面也能跟著你。[[instinct|Instinct 頁面]]把它們放在一起展示，[[install-garmin-watch-face|如何安裝錶面]]則逐步說明安裝方法。
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Garmin fēnix 8 錶面：AMOLED、Solar 和 Pro · Glean",
        "h1": "Garmin fēnix 8 錶面",
        "description": "適用於每款 fēnix 8 的 Connect IQ 錶面：哪些適合 AMOLED、哪些適合 Solar 的 MIP 螢幕和 Pro，以及錶面在它上面能做到哪些舊款手錶做不到的事。",
        "text": """
每一款 Glean 錶面都能在每一款 fēnix 8 上執行：43、47 和 51 公釐的 AMOLED 版，47 和 51 公釐的 Solar 版，以及包括 MicroLED 在內的 fēnix 8 Pro，還有螢幕相同的 tactix 8 和 quatix 8。哪款錶面適合你的手錶，首先取決於螢幕。

## AMOLED 螢幕

AMOLED 能顯示深邃的黑色和完整的色彩，所以以畫面為主的錶面在它上面效果最好：[[norrsken]] 的極光、[[gren]] 發光的碎形樹、[[julnatt]] 雪中廣場上的聖誕樹。手錶靜置時，恆亮模式會去掉畫面，只保留簡潔、調暗的錶面，讓螢幕耗電很少。

[[cards:norrsken,gren,julnatt]]

## Solar 螢幕

Solar 的 MIP（像素記憶體）螢幕始終點亮，在強烈陽光下最清晰，有 64 種顏色。適合數字大、對比鮮明的錶面：[[klar]] 在這裡以淺色底配深色時間，[[stor]] 有 Paper 主題，[[siffra]] 把小時疊在分鐘上方，大到螢幕所能容納的極限。在這種螢幕上，手錶靜置時秒數也會繼續走動。

[[cards:klar,stor,siffra]]

## fēnix 8 帶來的新能力

- 觸控：長按付費 Glean 錶面上的讀數，手錶會開啟它自己的該項概覽；長按日期可開啟行事曆。
- 最大攝氧量和睡眠分數，舊款手錶無法提供給錶面的讀數。
- 足以在錶面背後放一張生成畫面的記憶體，所以我們的畫面錶面只在較新的手錶上執行。

## 戶外資料

fēnix 是為戶外長途而生的手錶，資料錶面把你要查看的一切放在一個畫面上：[[karta]] 在深色地形圖上放置七個讀數，[[knut]] 有六個讀數和兩個目標刻度，[[lage]] 有六個讀數，每個都告訴你是超前還是落後，並附最近幾小時的圖表。[[flyg]] 像飛行員的高度表一樣讀出你的海拔。

[[cards:karta,knut,lage]]

每個錶面的頁面都列出了它支援的手錶，[[install-garmin-watch-face|如何安裝錶面]]則逐步說明安裝方法。
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "顯示 Body Battery 的 Garmin 錶面 · Glean",
        "h1": "顯示 Body Battery 的 Garmin 錶面",
        "description": "顯示你的 Body Battery 的錶面：以數字、刻度、最近幾小時的圖表，或隨它變化的畫面呈現，從飄落的樹葉到退去的潮水。",
        "text": """
Body Battery 是 Garmin 對你儲備能量的估算，範圍 0 到 100：睡眠和休息時充電，活動和壓力會消耗它。Garmin 內建的錶面即使顯示它，也只是塞進一個小格子裡。這些錶面把它放在你一眼就能看到的地方。

## 畫面就是你的 Body Battery

在這些錶面上，畫面本身就告訴你還剩多少：

- [[lov]]：休息充足時，十八片紅、橙、金色的葉子都掛在枝頭；隨著一天消耗你的能量，它們紛紛飄落到下方的山坡上。
- [[blom]]：睡個好覺後，每一朵櫻花都盛開著，然後一朵接一朵地合上。
- [[eng]]：一片一直開到地平線的薰衣草田，漸漸退回花苞。
- [[hav]]：早晨潮水漲到沙丘腳下，隨著一天過去慢慢退去。
- [[fjaril]]：一隻彩色玻璃蝴蝶，玻璃從翅尖往下一格格變暗。它是免費的。

[[cards:lov,hav,fjaril]]

## 最近幾小時的圖表

[[kurva]] 把 Body Battery 與心率、壓力、氣壓或海拔並排繪製，最多回溯十二小時，並標出這段時間的最高值和最低值。[[lage]] 在時間下方繪製最近 4、12 或 24 小時的圖表，[[logg]] 則給它單獨一行，配一條十格的進度條。

## 刻度或圓環

[[kol]] 預設在錶圈的兩條弧線之一上顯示 Body Battery，[[datum]] 可以把它放在錶圈刻度上，[[ringar]] 可以放在它的三個目標圓環之一上。

[[cards:kurva,kol,ringar]]

## 任意位置，任意錶面

在每一款帶讀數的 Glean 錶面上，任何位置都可以顯示 Body Battery：在 Connect IQ Store 應用程式的錶面設定中選擇即可。[[customize-garmin-watch-face|如何修改錶面顯示的內容]]說明了具體做法。只要手錶能測量 Body Battery，錶面就能顯示它。
""",
    },
]
