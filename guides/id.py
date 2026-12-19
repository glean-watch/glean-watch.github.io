"""The guides in Indonesian: guides/en.py's, translated; the syntax is there."""

GUIDES = [
    {
        "slug": "install-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Cara Memasang Tampilan Jam di Jam Tangan Garmin · Glean",
        "h1": "Cara memasang tampilan jam di jam tangan Garmin",
        "description": "Pasang tampilan jam Connect IQ dari ponsel dalam semenit, ganti tampilan jam di jam tangan, "
                       "ubah pengaturannya, dan hapus yang tidak lagi Anda pakai.",
        "text": """
Setiap jam tangan Garmin yang menjalankan Connect IQ bisa memakai tampilan jam buatan pihak selain Garmin: fēnix, epix, Forerunner, Venu, vívoactive, Instinct, Enduro, MARQ, dan lainnya. Anda memasangnya dari ponsel, lewat aplikasi Connect IQ Store milik Garmin, dan jam tangan menyimpannya sejak itu.

## Pasang tampilan jam dari ponsel

1. Pasang aplikasi Connect IQ Store dari App Store atau Google Play, lalu masuk dengan akun Garmin Anda: akun yang sama dengan Garmin Connect.
2. Pastikan jam tangan Anda adalah perangkat yang dipilih di bagian atas aplikasi. Jika Anda punya lebih dari satu Garmin, toko hanya menampilkan tampilan jam yang berjalan di perangkat yang dipilih.
3. Cari tampilan jam berdasarkan namanya di pencarian toko, atau dari halamannya di sini: setiap halaman tampilan jam punya tombol yang membukanya di toko.
4. Pilih Pasang. Tampilan jam berbayar meminta Anda membayar dulu, sekali saja, lewat Garmin.
5. Dekatkan jam tangan ke ponsel selama sinkronisasi. Tampilan jam muncul di jam tangan begitu unduhan selesai.

## Ganti tampilan jam di jam tangan

Dari tampilan jam, tekan dan tahan tombol Menu lalu pilih menu tampilan jam; di Venu atau vívoactive berlayar sentuh, Anda juga bisa menyentuh dan menahan tampilan jamnya. Gulir tampilan jam yang terpasang dan pilih satu untuk dipakai. Tampilan jam bawaan Garmin tetap ada di daftar, jadi Anda selalu bisa kembali.

## Ubah apa yang ditampilkan

Pengaturan tampilan jam diubah di ponsel, bukan di jam tangan. Di aplikasi Connect IQ Store, buka tampilan jam yang terpasang di jam tangan Anda, pilih tampilan jamnya, lalu Pengaturan. Simpan, dan jam tangan menerapkan perubahan itu saat sinkronisasi berikutnya. [[customize-garmin-watch-face|Cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan apa saja yang bisa Anda pilih.

## Hapus tampilan jam

Di daftar tampilan jam terpasang yang sama di aplikasi, pilih tampilan jamnya lalu hapus. Jam tangan hanya punya ruang untuk sejumlah terbatas tampilan jam dan aplikasi, jadi sebaiknya hapus yang tidak lagi Anda pakai. Tampilan jam yang sudah Anda beli bisa dipasang lagi kapan saja, tanpa membayar dua kali.

## Coba sebelum membayar

[[siffra]], [[kol]], [[gitter]], [[flyg]], dan [[glob]] masing-masing punya edisi uji coba gratis di toko: pasang seperti tampilan jam lainnya dan seluruh tampilan jam berjalan selama dua hari sebelum Anda memutuskan. Untuk menyimpannya, beli tampilan jamnya di toko, atau [[unlock|kode buka kunci]] di sini.

[[cards:siffra,kol,glob]]

## Saat sesuatu menampilkan --

Tampilan jam menampilkan -- di tempat yang belum punya data yang benar untuk ditampilkan: cuaca sampai jam tangan menerima prakiraan lewat Garmin Connect di ponsel Anda, matahari terbit dan terbenam sampai jam tangan tahu di mana Anda berada. [[help|Halaman bantuan]] (dalam bahasa Inggris) menjelaskan setiap kasus.

## Saat tampilan jam tidak mau terpasang

Tampilan jam yang terus berada dalam antrean, atau tidak pernah muncul di daftar di jam tangan, belum sampai ke sana: [[garmin-watch-face-not-showing|tampilan jam yang tidak mau terpasang atau tidak muncul]] menjelaskan cara mengatasinya.
""",
    },
    {
        "slug": "customize-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Cara Mengubah Apa yang Ditampilkan Tampilan Jam Garmin · Glean",
        "h1": "Cara mengubah apa yang ditampilkan tampilan jam Garmin",
        "description": "Pilih data, warna, dan format waktu tampilan jam Connect IQ: detak jantung, Body Battery, cuaca, "
                       "matahari terbit, 12 atau 24 jam, dan pengaturan yang perlu Anda ketahui.",
        "text": """
Sebagian besar tampilan jam Connect IQ menyerahkan pilihannya kepada Anda: data mana di mana, warna apa, apakah detik ditampilkan. Garmin menyimpan pilihan itu di ponsel Anda, supaya tampilan jamnya sendiri tetap sederhana.

## Di mana pengaturannya

1. Buka aplikasi Connect IQ Store di ponsel, dengan jam tangan Anda dipilih di bagian atas.
2. Buka tampilan jam yang terpasang di jam tangan Anda dan pilih tampilan jamnya.
3. Pilih Pengaturan, ubah apa yang Anda mau, lalu simpan.
4. Dekatkan jam tangan ke ponsel: perubahan diterapkan saat sinkronisasi berikutnya.

## Apa yang bisa Anda pilih

Di tampilan jam Glean, setiap tempat yang menampilkan data bisa diisi salah satu dari hingga dua puluh sumber, atau dibiarkan kosong:

- Detak jantung, langkah, kalori, jarak, lantai, dan menit intensitas
- Body Battery, stres, pernapasan, dan Pulse Ox
- Cuaca beserta suhu tertinggi dan terendah hari itu, matahari terbit dan terbenam
- Tekanan barometrik dan ketinggian
- Waktu pemulihan, dan di jam tangan yang lebih baru VO2 max dan skor tidur
- Notifikasi dan baterai jam tangan

Pengukur, cincin, dan busur memakai sumber yang punya target atau skala penuh: langkah, Body Battery, stres, lantai, menit intensitas, atau baterai.

## Warna, jam, dan detik

Sebagian besar tampilan jam punya tema atau pilihan warna. Tampilan jam berbayar yang menulis waktu dengan angka mengikuti pengaturan 12 atau 24 jam di jam tangan, atau yang Anda pilih; tampilan jam berbayar menampilkan suhu dalam °C atau °F sesuai pengaturan jam tangan, atau sesuai pilihan Anda; dan setiap tampilan jam berbayar punya pengaturan Detik, aktif secara bawaan.

## Tahan data untuk membukanya

Di jam tangan berlayar sentuh dengan firmware terbaru, sentuh dan tahan data di tampilan jam Glean berbayar: jam tangan membuka ringkasan miliknya sendiri untuk data itu, yang biasanya Anda capai dengan menggulir, lengkap dengan detailnya. Tahan tanggal untuk membuka kalender Anda.

## Tampilan jam dengan pilihan terbanyak

[[datum]] punya enam data dan dua pengukur di bezel; [[lage]] enam yang masing-masing memberi tahu apakah Anda sesuai jalur, di atas grafik beberapa jam terakhir; [[knut]] enam dengan dua pengukur target; dan [[ruta]] lima, di atas ubin warna yang mencolok. Semua [[data|tampilan jam data kami]] bekerja dengan cara yang sama.

[[cards:datum,lage,ruta]]
""",
    },
    {
        "slug": "garmin-instinct-watch-faces",
        "date": "2026-12-07",
        "title": "Tampilan Jam untuk Garmin Instinct 3, Instinct E, dan Instinct 2 · Glean",
        "h1": "Tampilan jam untuk Garmin Instinct",
        "description": "Tampilan jam Connect IQ yang dibuat untuk layar hitam putih Instinct dan jendela bundarnya: mana "
                       "yang berjalan di Instinct 3 Solar, Instinct E, dan Instinct 2, serta cara mencobanya gratis.",
        "text": """
Layar Instinct tidak seperti Garmin lainnya: hitam putih, dipotong berbentuk setengah oktagon, dengan jendela bundar kecil di kanan atas. Tampilan jam yang dibuat untuk layar bundar berwarna tidak muat di sana, karena itu sangat sedikit tampilan jam Connect IQ yang bisa berjalan di Instinct. [[kol]], [[gitter]], dan [[flyg]] digambar khusus untuknya: masing-masing menata dialnya di sekitar jendela itu dan memanfaatkannya, dan masing-masing punya versi terang di atas hitam dan gelap di atas terang.

[[cards:kol,gitter,flyg]]

## Kol: waktu besar dan data Anda

[[kol]] adalah tampilan jam taktis: pita anyaman karbon, waktu sebesar yang dimungkinkan panel beserta detiknya, bilah langkah, dan tiga data berlabel. Jendela bundar memuat detak jantung Anda dalam sebuah cincin, dengan tanggal dan bilah Body Battery di sebelahnya.

## Gitter: grid Swiss

[[gitter]] menempatkan jam di atas menit dengan huruf tanpa kait yang sangat tebal, menit dibalik di dalam blok hitam dan detik di jendela bundar, dengan tiga data di sel-sel grid.

## Flyg: altimeter pilot

[[flyg]] menempatkan altimeter pesawat di samping jendela, dengan jarum lebar untuk jam dan menit, dan menjadikan jendela itu drum ketinggiannya: ketinggian Anda, dibaca seperti pilot membacanya.

## Instinct yang mana

- Instinct 3 Solar 45 mm dan 50 mm, Instinct E 40 mm dan 45 mm: toko Garmin menjual ketiga tampilan jam ini, beserta edisi uji coba gratisnya.
- Instinct 2, Instinct 2S, Instinct 2X Solar, dan Descent G1: Garmin tidak menjual tampilan jam berbayar untuk model ini, jadi edisi uji coba gratis adalah jalan masuknya. Pasang dari toko, dan setelah dua harinya habis, [[unlock|kode buka kunci]] dari situs ini mempertahankannya di jam tangan Anda untuk selamanya.

Instinct Crossover, yang jarum aslinya menyapu layar, dan Instinct 3 AMOLED berwarna belum masuk daftar.

## Juga di jam tangan bundar

Ketiga tampilan jam ini juga berjalan di jam tangan Garmin bundar berwarna, dari fēnix dan Forerunner hingga Venu, jadi tampilan jam bisa ikut ke jam tangan Anda berikutnya. [[instinct|Halaman Instinct]] menampilkannya bersama, dan [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan langkah-langkahnya.
""",
    },
    {
        "slug": "garmin-fenix-8-watch-faces",
        "date": "2026-12-07",
        "title": "Tampilan Jam untuk Garmin fēnix 8: AMOLED, Solar, dan Pro · Glean",
        "h1": "Tampilan jam untuk Garmin fēnix 8",
        "description": "Tampilan jam Connect IQ untuk setiap fēnix 8: yang cocok untuk AMOLED, layar memory-in-pixel "
                       "Solar, dan Pro, serta apa yang bisa dilakukan tampilan jam di sana yang tidak bisa di jam tangan lama.",
        "text": """
Setiap tampilan jam Glean berjalan di setiap fēnix 8: AMOLED 43, 47, dan 51 mm, Solar 47 dan 51 mm, dan fēnix 8 Pro, termasuk MicroLED, bersama tactix 8 dan quatix 8 yang memakai layar yang sama. Tampilan jam yang cocok untuk jam tangan Anda pertama-tama bergantung pada layarnya.

## Di AMOLED

AMOLED menampilkan hitam pekat dan rentang warna penuh, jadi tampilan jam yang dibangun di atas gambar terlihat paling baik di sana: aurora [[norrsken]], pohon fraktal [[gren]] yang berpendar, pohon Natal [[julnatt]] di alun-alun bersalju. Saat jam tangan beristirahat, mode selalu aktif meninggalkan gambar dan mempertahankan versi dial yang hemat dan redup, supaya layar memakai sedikit daya.

[[cards:norrsken,gren,julnatt]]

## Di Solar

Layar memory-in-pixel Solar selalu menyala, paling mudah dibaca di bawah terik matahari, dan punya 64 warna. Tampilan jam dengan angka besar dan kontras jelas cocok untuknya: [[klar]] menggambar waktu gelap di atas latar terang di sana, [[stor]] punya tema Paper, dan [[siffra]] menumpuk jam di atas menit sebesar yang dimungkinkan layar. Di layar ini detik tetap berdetak saat jam tangan beristirahat.

[[cards:klar,stor,siffra]]

## Yang ditambahkan fēnix 8

- Layar sentuh: tahan data di tampilan jam Glean berbayar dan jam tangan membuka ringkasan miliknya sendiri; tahan tanggal untuk kalender Anda.
- VO2 max dan skor tidur, data yang tidak bisa diberikan jam tangan lama kepada tampilan jam.
- Memori untuk membawa gambar yang dihasilkan di balik dial, karena itu tampilan jam bergambar kami hanya berjalan di jam tangan yang lebih baru.

## Data untuk jalur pendakian

fēnix adalah jam tangan untuk hari-hari panjang di alam, dan tampilan jam data menaruh semua yang Anda periksa di satu layar: [[karta]] menempatkan tujuh data di atas peta topografi gelap, [[knut]] enam dengan dua pengukur target, dan [[lage]] enam yang masing-masing memberi tahu apakah Anda di depan atau tertinggal, dengan grafik beberapa jam terakhir. [[flyg]] membaca ketinggian Anda seperti altimeter pilot.

[[cards:karta,knut,lage]]

Halaman setiap tampilan jam mencantumkan jam tangan tempat ia berjalan, dan [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan langkah-langkahnya.
""",
    },
    {
        "slug": "body-battery-watch-face",
        "date": "2026-12-07",
        "title": "Tampilan Jam Garmin yang Menampilkan Body Battery · Glean",
        "h1": "Tampilan jam Garmin yang menampilkan Body Battery",
        "description": "Tampilan jam yang menampilkan Body Battery Anda: sebagai angka, pengukur, grafik beberapa jam "
                       "terakhir, atau gambar yang berubah bersamanya, dari daun yang gugur hingga air laut yang surut.",
        "text": """
Body Battery adalah perkiraan Garmin tentang cadangan energi Anda, dari 0 sampai 100: terisi saat Anda tidur dan beristirahat, dan terkuras oleh aktivitas dan stres. Tampilan jam bawaan Garmin menyelipkannya di kolom kecil, kalau pun ada. Tampilan jam ini menempatkannya di tempat yang Anda lihat sekilas.

## Gambar yang menjadi Body Battery Anda

Di tampilan jam ini, gambarnya sendiri memberi tahu berapa banyak yang tersisa:

- [[lov]]: saat cukup istirahat, kedelapan belas daun ada di dahan dalam warna merah, jingga, dan emas; saat hari menguras energi Anda, daun-daun itu gugur dan melayang ke bukit di bawahnya.
- [[blom]]: setelah tidur nyenyak, setiap bunga sakura mekar, lalu menguncup satu per satu.
- [[eng]]: ladang lavender yang mekar sampai ke cakrawala, yang kembali menjadi kuncup.
- [[hav]]: pagi hari air pasang mencapai kaki bukit pasir dan surut sepanjang hari.
- [[fjaril]]: kupu-kupu kaca patri yang panel kacanya meredup dari ujung sayap. Gratis.

[[cards:lov,hav,fjaril]]

## Grafik beberapa jam terakhir

[[kurva]] menggambar Body Battery di samping detak jantung, stres, tekanan udara, atau ketinggian, hingga dua belas jam ke belakang, dengan nilai tertinggi dan terendah periode itu. [[lage]] menggambar grafik 4, 12, atau 24 jam terakhir di bawah waktu, dan [[logg]] memberinya baris sendiri dengan bilah sepuluh sel.

## Pengukur atau cincin

[[kol]] dimulai dengan Body Battery di salah satu dari dua busur di tepi, [[datum]] bisa menaruhnya di pengukur bezel, dan [[ringar]] di salah satu dari tiga cincin targetnya.

[[cards:kurva,kol,ringar]]

## Tempat mana pun, di setiap tampilan jam

Di setiap tampilan jam Glean yang punya data, tempat mana pun bisa menampilkan Body Battery: pilih di pengaturan tampilan jam di aplikasi Connect IQ Store. [[customize-garmin-watch-face|Cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan caranya. Tampilan jam menampilkannya di jam tangan mana pun yang mengukur Body Battery.
""",
    },
    {
        "slug": "garmin-forerunner-watch-faces",
        "date": "2026-12-07",
        "title": "Tampilan Jam untuk Garmin Forerunner 255, 265, 955 dan Semua Model · Glean",
        "updated": "2026-12-11",
        "h1": "Tampilan jam untuk Garmin Forerunner",
        "description": "Tampilan jam Connect IQ untuk setiap Forerunner: yang cocok untuk AMOLED 165, 265, 570, 965 dan 970, "
                       "untuk 255 dan 955 di bawah terik matahari, dan yang berjalan di 245 dan 945 yang lebih lama.",
        "text": """
Forerunner adalah jam tangan untuk berlatih, dan tampilan jamnya adalah yang Anda lihat di antara lari: waktu, pemulihan Anda, berapa banyak energi yang masih tersisa hari itu. Setiap tampilan jam Glean berjalan di Forerunner 70, 165, 170, 255, 265, 570, 955, 965 dan 970, di setiap ukuran dan edisi Music. Mana yang cocok untuk jam Anda terutama bergantung pada layarnya.

## Di Forerunner AMOLED

Forerunner 70, 165, 170, 265, 570, 965 dan 970 punya layar AMOLED: hitam pekat dan rentang warna penuh, jadi tampilan jam yang dibangun di atas gambar terlihat paling bagus di sana. [[norrsken]] menaruh waktu di atas aurora utara, [[gren]] di samping pohon fraktal dari cahaya bara, [[dyning]] di samping ombak yang pecah. Saat jam beristirahat, layar selalu menyala meninggalkan gambarnya dan menyisakan versi tampilan jam yang hemat dan redup.

[[cards:norrsken,gren,dyning]]

## Di 255 dan 955

Forerunner 255 dan 955 punya layar memory-in-pixel: selalu menyala, paling mudah dibaca di bawah terik matahari, dengan 64 warna. Tampilan jam dengan angka besar dan kontras jelas cocok untuknya: [[klar]] menggambar waktu gelap di atas latar terang di sana, [[stor]] punya tema Paper, dan [[tavla]] menaruh empat data dalam huruf besar di bawah waktu. Di layar ini detik terus berjalan saat jam beristirahat.

[[cards:klar,stor,tavla]]

## Data untuk hari latihan

Tampilan jam data mengumpulkan dalam satu layar apa yang dicek pelari. [[lage]] memberi empat belas data di sekitar waktu yang besar, dan masing-masing memberi tahu apakah Anda di depan atau di belakang pace Anda. [[kurva]] menggambar grafik beberapa jam terakhir detak jantung, Body Battery dan stres Anda. [[ruta]] menaruh setiap data di ubin berwarna tegas, terbaca sejauh lengan. Di semuanya, satu tempat bisa menampilkan waktu pemulihan Anda, dan di Forerunner yang lebih baru juga VO2 max dan skor tidur.

[[cards:lage,kurva,ruta]]

## Yang ditambahkan Forerunner yang lebih baru

- Sentuhan: di Forerunner berlayar sentuh, tekan dan tahan data di tampilan jam Glean berbayar dan jam membuka glance miliknya sendiri untuk data itu; tahan tanggal untuk kalender Anda.
- VO2 max dan skor tidur, data yang tidak bisa diberikan jam lama kepada tampilan jam.
- Memori untuk membawa gambar hasil generasi di belakang tampilan jam, karena itulah tampilan jam bergambar kami butuh jam yang lebih baru.

## Forerunner 245, 645, 745 dan 945

Garmin tidak menjual tampilan jam berbayar untuk jam-jam ini, jadi tampilan jam berbayar kami tidak ada di tokonya untuk jam tersebut. Yang gratis ada: [[vila]], [[sida]], [[fjaril]] dan [[lykt]]. Begitu juga edisi uji coba gratis [[siffra]], [[kol]], [[gitter]] dan [[flyg]]: pasang satu dari toko, dan saat dua harinya habis, [[unlock|kode buka kunci]] dari situs ini menyimpannya di jam Anda untuk selamanya.

[[cards:siffra,kol,vila]]

Halaman setiap tampilan jam mencantumkan jam tangan tempat ia berjalan, dan [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan langkah-langkahnya.
""",
    },
    {
        "slug": "garmin-weather-watch-face",
        "date": "2026-12-07",
        "title": "Tampilan Jam Garmin dengan Cuaca dan Prakiraan · Glean",
        "h1": "Tampilan jam Garmin dengan cuaca",
        "description": "Tampilan jam yang menampilkan cuaca: suhu, suhu tertinggi dan terendah hari itu, prakiraan yang "
                       "digambar sebagai pemandangan, matahari terbit dan terbenam, dan kenapa tampilan jam kadang menampilkan --.",
        "text": """
Jam tangan Garmin mendapat cuacanya dari ponsel Anda: Garmin Connect mengambil prakiraan untuk tempat Anda berada dan menyerahkannya ke jam saat keduanya sinkron. Tampilan jam bisa menampilkan semuanya, dari suhu sekarang sampai dua belas jam ke depan.

## Prakiraan sebagai gambar

Di [[prognos]], pemandangannya adalah prakiraan: sebuah bukit yang punggungnya adalah suhu dua belas jam ke depan, jam terpanas paling tinggi, dengan garis hujan di atas jam-jam yang kemungkinan basah dan di bawahnya suhu tiga, enam dan sembilan jam lagi. [[dygn]] menggambar hari Anda sebagai cincin 24 jam yang menyala dari matahari terbit sampai terbenam, di bawah langit berwarna sesuai jamnya, dengan cuaca serta suhu tertinggi dan terendah hari itu. [[karta]] memberi delapan data di atas peta topografi gelap, cuaca salah satunya.

[[cards:prognos,dygn,karta]]

## Cuaca di tempatnya sendiri

Beberapa tampilan jam menyediakan tempat untuk cuaca di samping waktu. [[klar]] menampilkannya di bawah waktunya yang besar dan bertumpuk, di samping tanggal; [[tavla]] memulai dengannya di salah satu dari empat ubin besarnya; [[dag]] menampilkannya di bawah nama hari.

[[cards:klar,tavla,dag]]

## Di tempat mana pun

Di setiap tampilan jam Glean yang punya data, satu tempat bisa menampilkan:

- Cuaca: suhu sekarang, dengan ikon untuk langit
- Prakiraan suhu tertinggi dan terendah hari itu, sebagai 19°/9°
- Matahari terbit atau terbenam berikutnya

Pilih di pengaturan tampilan jam; [[customize-garmin-watch-face|Cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan caranya. Suhu mengikuti satuan jam Anda, dan tampilan jam berbayar membiarkan Anda memilih °C atau °F khusus untuk tampilan jamnya.

## Langit yang mengikuti matahari

Di [[fjell]], [[hav]], [[eng]], [[blom]] dan [[lov]], langit itu sendiri memberi tahu waktu: ia berganti dari fajar ke siang, senja dan malam mengikuti posisi matahari yang sebenarnya, dihitung dari lokasi Anda.

[[cards:fjell,hav,eng]]

## Saat cuaca menampilkan --

Tampilan jam menampilkan -- di tempat yang tidak punya apa pun yang benar untuk ditampilkan, tidak pernah menebak. Cuaca muncul begitu jam menerima prakiraan: jaga ponsel tetap terhubung dan Garmin Connect berjalan, dan periksa apakah glance cuaca bawaan jam menampilkannya. Matahari terbit dan terbenam perlu tahu di mana Anda berada, dari lokasi cuaca atau aktivitas terakhir Anda dengan GPS. [[help|Halaman bantuan]] menjelaskan setiap kasus.
""",
    },
    {
        "slug": "garmin-moon-phase-watch-face",
        "date": "2026-12-07",
        "title": "Tampilan Jam Garmin dengan Fase Bulan · Glean",
        "h1": "Tampilan jam Garmin dengan fase bulan",
        "description": "Tampilan jam yang menampilkan bulan dalam fase sebenarnya malam ini, dihitung di jam: di jendela pada "
                       "pukul enam, di samping tanggal, di atas pemakaman, ladang labu atau laut.",
        "text": """
Tidak banyak tampilan jam yang menampilkan bulan sebagaimana sebenarnya malam ini. Yang ini menampilkannya: masing-masing menghitung fase di jam, hanya dari tanggal, dan menggambar bulan dari sabit tipis sampai purnama dan kembali lagi. Tidak perlu ponsel atau koneksi, jadi tetap tepat di jalur pendakian dan di laut.

## Di sebuah jendela

[[natt]] adalah tampilan jam analog bergaya gotik: jarum berwarna tulang di atas pelat gelap, dan pada pukul enam sebuah jendela setengah lingkaran ke langit malam, dengan bulan dalam fase sebenarnya. [[stjarna]] menyalakan rasi zodiak Anda dengan bintang sungguhan mengikuti Body Battery Anda dan menaruh bulan di samping tanggal; layar selalu menyala mempertahankan tepinya yang bercahaya.

[[cards:natt,stjarna,raket]]

[[raket]] menerbangkan roket mengelilingi tampilan jam dari Bumi ke Bulan saat Anda berjalan, dan mendaratkannya di samping bulan, dalam fase malam ini, saat target langkah Anda tercapai.

## Di sebuah pemandangan

- [[hav]]: setelah gelap, langit berubah menjadi Måne, bulan di atas air dalam fase sebenarnya, dengan jalur cahayanya di laut.
- [[dimma]]: pemakaman di atas bukit di bawah bulan, kabutnya terangkat saat Body Battery Anda terisi. Gratis.
- [[pumpa]]: ladang labu di bawah bulan panen, lentera labunya menyala saat Anda berjalan. Juga gratis.

[[cards:hav,dimma,pumpa]]

## Kenapa bulan

Bulan purnama menerangi lari malam atau perjalanan pulang yang larut; bulan baru memberi langit paling gelap untuk bintang. Pemancing, fotografer dan tukang kebun merencanakan sesuai bulan, dan sebagian orang hanya ingin tahu. Halaman setiap tampilan jam mencantumkan jam tangan tempat ia berjalan, dan [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan langkah-langkahnya.
""",
    },
    {
        "slug": "easy-to-read-garmin-watch-face",
        "date": "2026-12-07",
        "title": "Tampilan Jam Garmin yang Mudah Dibaca: Angka Besar, Tanpa Kacamata · Glean",
        "h1": "Tampilan jam Garmin yang mudah dibaca",
        "description": "Tampilan jam yang bisa Anda baca tanpa kacamata, di bawah terik matahari atau setengah tidur: angka "
                       "besar, kontras tinggi, tema terang dan jam hari yang memberi tahu hari apa.",
        "text": """
Layar jam tangan itu kecil, dan banyak tampilan jam mengisinya dengan tulisan kecil. Yang ini dibuat untuk dibaca sejauh lengan, sekali lihat, tanpa kacamata: angka besar, bentuk sederhana dan kontras kuat, dan tidak ada apa pun di tampilan jam yang tidak Anda perlukan.

## Angka paling besar

[[stor]] menaruh jam di atas menit, setiap baris hampir sepertiga tinggi layar: Anda bisa membacanya dari seberang ruangan. [[klar]] juga menumpuknya, dua kali lebih tinggi dari yang dimungkinkan satu baris, dengan satu data di setiap sisi. [[siffra]] membuat angka sebesar yang muat di layar bulat, dengan indikator di setiap sisi, dan punya edisi uji coba gratis.

[[cards:stor,klar,siffra]]

## Angka besar dan data Anda

[[tavla]] menaruh waktu dalam satu baris dengan angka gaya rambu jalan dan di bawahnya empat data dalam huruf besar di atas ubin, dengan target harian Anda di sepanjang tepi. [[rad]] memakai angka yang sama dengan dua data dalam kotak membulat. [[ruta]] memberi setiap data ubin berwarna tegas, setiap angka sebesar yang dimungkinkan ubinnya.

[[cards:tavla,rad,ruta]]

## Analog, tanpa kacamata

[[visare]] punya dua belas angka besar di sekeliling tampilan jam dan dua jarum yang tidak mungkin tertukar: jarum jam yang pendek, lebar dan putih, dan jarum menit yang panjang dan berwarna. Di tempat jarum melintasi data, jarum terbuka menjadi garis tepi, sehingga tidak ada yang tertutup.

## Jam hari

[[dag]] memberi tahu hari apa: nama hari ditulis lengkap melintasi layar, dan di bawahnya apakah sedang pagi, siang, sore atau malam, dengan waktu dan tanggal. Ini dibuat untuk siapa saja yang ingin tahu hari dalam sekali lihat, dan untuk siapa saja yang menyiapkan jam untuk orang tua atau kakek nenek.

[[cards:visare,dag]]

## Terang atau gelap

Tavla, Rad, Stor, Visare dan Dag masing-masing punya tema Paper: angka gelap di atas latar terang, untuk siapa saja yang lebih mudah membaca begitu. Di layar memory-in-pixel, seperti pada fēnix Solar, Forerunner 255 atau Instinct, latar terang paling mudah dibaca di bawah terik matahari. Di layar AMOLED, angka terang di atas hitam paling mudah dibaca di malam hari.

## Buat tampilan jam apa pun lebih sederhana

Lebih sedikit, lebih cepat dibaca. Di pengaturan tampilan jam mana pun, matikan data yang tidak Anda perlukan, sembunyikan detik dan pilih 12 atau 24 jam; [[customize-garmin-watch-face|Cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan caranya. [[big-numbers|Halaman angka besar]] menampilkan setiap tampilan jam dengan angka besar.
""",
    },
    {
        "slug": "garmin-watch-face-battery-life",
        "date": "2026-12-07",
        "title": "Apakah Tampilan Jam Menguras Baterai Garmin? Layar Selalu Menyala · Glean",
        "h1": "Tampilan jam dan baterai Garmin Anda",
        "description": "Berapa banyak baterai yang dipakai tampilan jam Connect IQ, berapa biaya layar selalu menyala di Garmin "
                       "AMOLED, dan pengaturan yang membuat jam Anda bertahan lebih lama.",
        "text": """
Tampilan jam dari Connect IQ Store berjalan di jam Anda seperti tampilan jam bawaan Garmin: digambar sekali semenit dan tidur di antaranya. Yang menentukan baterai Anda sebagian besar adalah layar dan sensor, bukan tampilan jam. Tapi di jam AMOLED satu pengaturan lebih penting dari semua yang lain, dan tampilan jam bisa membuatnya lebih hemat.

## Di jam AMOLED, layar selalu menyala yang paling penting

Venu, vívoactive 5 atau 6, Forerunner 165, 265, 570, 965 atau 970, fēnix 8 AMOLED atau epix menyalakan sendiri setiap piksel layarnya. Dengan layar selalu menyala, sebagian piksel tetap menyala sepanjang hari dan malam, dan angka baterai resmi Garmin untuk jam-jam ini turun jelas saat fitur itu aktif. Anda mengubahnya di pengaturan layar jam. Saat dimatikan, layar menyala ketika Anda mengangkat pergelangan tangan dan padam lagi ketika Anda menurunkannya.

## Yang digambar tampilan jam saat jam beristirahat

Jika Anda tetap memakai layar selalu menyala, tampilan jamlah yang menentukan seberapa banyak layar tetap menyala. Setiap tampilan jam Glean menggambar tampilan selalu menyala tersendiri untuk itu, dirancang dan bukan sekadar diredupkan: tanpa gambar, waktu dalam huruf tipis, beberapa penanda. Masing-masing menyalakan kurang dari sepersepuluh piksel layar, dan banyak yang jauh lebih sedikit: [[atelier]] menyisakan jarum dan empat indeksnya sebagai garis tepi pada 1%, [[artefact]] angkanya seperti kawat tipis pada 1%, [[fjell]] siluet gunung dan waktu pada 3%, [[klar]] waktunya yang bertumpuk pada 4%.

[[cards:atelier,artefact,klar]]

## Tampilan jam gelap di AMOLED

Di layar AMOLED piksel hitam mati, jadi tampilan jam gelap memakai daya lebih sedikit daripada yang terang, bahkan saat layar menyala. Simpan tema terang, seperti tema Paper kami, untuk layar memory-in-pixel dan terik matahari, dan pilih tema gelap di jam AMOLED.

## Di jam memory-in-pixel

fēnix Solar, Forerunner 255 atau 955, Instinct atau Enduro punya layar yang selalu menyala dan nyaris tidak memakan daya, jadi soal layar selalu menyala tidak berlaku di sana. Tampilan jam yang menampilkan detik bangun setiap detik untuk menggambar ulang kotak kecil: Garmin memberinya anggaran daya yang ketat untuk itu dan menghentikan detik jika tampilan jam melewatinya. Matikan detik di pengaturan tampilan jam untuk menghemat itu juga.

## Apa lagi yang dibaca tampilan jam

Tampilan jam Glean membaca apa yang sudah ada di jam: cuaca paling sering sekali semenit, grafik dari riwayat jam itu sendiri sedikit demi sedikit. Tidak ada yang meminta lokasi Anda, jadi tidak ada yang menyalakan GPS.

## Pengaturan yang paling menghemat

- Di AMOLED: layar selalu menyala dimatikan, atau dinyalakan dengan tampilan jam yang versi selalu menyalanya hemat.
- Di AMOLED: tema gelap.
- Detik dimatikan, di layar apa pun.
- Kecerahan layar yang lebih rendah, di pengaturan jam itu sendiri.
- Pulse Ox sepanjang hari, di pengaturan kesehatan jam, memakan daya lebih banyak dari tampilan jam mana pun: ubah ke saat tidur, atau matikan.

[[customize-garmin-watch-face|Cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan pengaturan tampilan jam.
""",
    },
    {
        "slug": "garmin-watch-face-icons-explained",
        "date": "2026-12-11",
        "title": "Arti Ikon dan Simbol di Tampilan Jam Garmin · Glean",
        "h1": "Arti ikon dan simbol di tampilan jam Garmin",
        "description": "Arti gambar kecil di tampilan jam Garmin: hati, jejak kaki, api, petir, tangga, simbol ponsel, "
                       "lonceng, dan bulan, serta kenapa sebuah data menampilkan --.",
        "text": """
Tampilan jam punya ruang untuk angka, bukan untuk kata yang menjelaskan angka itu. Jadi tampilan jam memberi label setiap data dengan gambar kecil: hati untuk detak jantung, jejak kaki untuk langkah. Sebagian besar tampilan jam, termasuk bawaan Garmin, memakai gambar sejenis untuk hal yang sama, meski setiap tampilan jam menggambarnya dengan caranya sendiri. Inilah artinya, sebagaimana tampilan jam kami menggambarnya.

## Data

- Hati: detak jantung Anda saat ini, dalam denyut per menit.
- Jejak kaki: langkah hari ini.
- Api: kalori yang terbakar hari ini.
- Rute berkelok: jarak hari ini, dalam kilometer atau mil sesuai pengaturan jam tangan Anda.
- Tangga: lantai yang didaki hari ini.
- Stopwatch: menit intensitas minggu ini, yaitu menit aktivitas sedang atau berat yang dihitung Garmin untuk target mingguan.
- Petir: Body Battery, perkiraan Garmin tentang cadangan energi Anda, dari 0 sampai 100.
- Kepala dengan roda gigi: stres, dari 0 sampai 100; di bawah 25 berarti istirahat.
- Gunung: ketinggian, dalam meter atau kaki.
- Dial: tekanan barometrik.
- Paru-paru: pernapasan, jumlah napas Anda per menit.
- Tetesan bertanda O2: Pulse Ox, kadar oksigen dalam darah Anda.
- Jam pasir: waktu pemulihan, jam yang tersisa sampai Anda siap berlatih berat lagi.
- Hati dengan garis melintang: VO2 max, ukuran kebugaran Anda dari Garmin.
- Bulan sabit: skor tidur, tidur semalam dari skala 100.

## Cuaca dan matahari

- Matahari, awan, hujan, salju, badai, atau kabut: cuaca saat ini, dengan suhu di sebelahnya.
- Termometer: prakiraan suhu tertinggi dan terendah hari itu, ditulis sebagai 19°/9°.
- Matahari di cakrawala: matahari terbit berikutnya, dengan sinarnya, atau matahari terbenam berikutnya, setengah matahari yang tenggelam di bawah garis.

## Simbol di bagian atas

Beberapa simbol bukan data, melainkan keadaan jam tangan, dan tampilan jam yang dibuat dengan baik hanya menampilkannya saat ada yang perlu diberitahukan:

- Baterai: daya jam tangan, tingkat isinya, dan sering kali persentasenya.
- Simbol Bluetooth yang dicoret, atau ponsel: ponsel Anda tidak terhubung, jadi notifikasi dan cuaca tidak masuk.
- Lonceng, sering dengan angka: notifikasi yang menunggu.
- Lingkaran dengan garis, atau di banyak tampilan jam bulan sabit: mode jangan ganggu aktif.
- Jam weker: alarm sudah diatur.

Di tampilan jam kami, bulan selalu berarti skor tidur dan jangan ganggu selalu lingkaran dengan garis, jadi keduanya tidak pernah tertukar.

## Kata pendek sebagai pengganti gambar

Beberapa tampilan jam memberi label datanya dengan kata pendek, seperti terminal atau instrumen: HR untuk detak jantung, STP langkah, CAL kalori, FLR lantai, BOD Body Battery, STR stres, ELV ketinggian, PRS tekanan udara, TMP suhu, SUN matahari terbit atau terbenam, REC pemulihan, SLP skor tidur. [[logg]] terbaca seperti terminal; [[blackline]] menandai keenam kolomnya masing-masing dengan ikon di atas angka berhuruf stensil.

[[cards:datum,blackline,matare]]

## Saat data menampilkan --

Dua tanda strip berarti tampilan jam belum punya data yang benar untuk ditampilkan, dan tidak akan menebak: cuaca sampai jam tangan menerima prakiraan dari ponsel Anda, matahari terbit dan terbenam sampai jam tahu di mana Anda berada, VO2 max sampai Anda cukup sering berlari atau berjalan di luar ruangan agar Garmin bisa menghitungnya. [[help|Halaman bantuan]] menjelaskan setiap kasus.

## Pilih apa yang ditampilkan setiap tempat

Di setiap tampilan jam Glean yang punya data, setiap tempat bisa menampilkan salah satu dari hingga dua puluh data, atau dibiarkan kosong, dan gambarnya mengikuti pilihan Anda: [[customize-garmin-watch-face|cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan caranya. Buku panduan jam tangan Anda sendiri mencantumkan ikon status tampilan jam bawaan Garmin.
""",
    },
    {
        "slug": "garmin-fenix-9-watch-faces",
        "date": "2026-12-11",
        "title": "Tampilan Jam untuk Garmin fēnix 9, fēnix 9 Pro, dan Pro Solar · Glean",
        "h1": "Tampilan jam untuk Garmin fēnix 9",
        "description": "Tampilan jam Connect IQ untuk setiap fēnix 9: AMOLED 43, 47, dan 51 mm, Pro dengan layar 51 mm-nya, "
                       "layar memory-in-pixel Pro Solar, dan cara mengganti tampilan jam.",
        "text": """
Setiap tampilan jam Glean berjalan di setiap fēnix 9: fēnix 9 ukuran 43, 47, dan 51 mm, fēnix 9 Pro ukuran 43, 47, dan 51 mm, serta fēnix 9 Pro Solar ukuran 47 dan 51 mm. Ada empat layar di antaranya, dan setiap tampilan jam digambar untuk masing-masing, huruf dan angkanya dibuat untuk ukuran itu, bukan diregangkan dari ukuran lain.

## Layar mana yang dimiliki fēnix 9 Anda

- fēnix 9 dan fēnix 9 Pro, 43 mm: AMOLED, 416 x 416 piksel.
- fēnix 9 47 dan 51 mm, serta fēnix 9 Pro 47 mm: AMOLED, 454 x 454.
- fēnix 9 Pro 51 mm: AMOLED, 466 x 466, layar terbesar di antara semua jam tangan tempat tampilan jam kami berjalan.
- fēnix 9 Pro Solar 47 dan 51 mm: memory-in-pixel, 260 dan 280 piksel, selalu menyala dan paling mudah dibaca di bawah terik matahari.

## Ganti tampilan jam di fēnix 9

1. Pasang tampilan jam dari aplikasi Connect IQ Store di ponsel Anda, dengan fēnix 9 Anda dipilih di bagian atas: [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan caranya.
2. Di jam tangan, dari tampilan jam, tekan dan tahan tombol MENU (tombol tengah di sebelah kiri) lalu pilih menu tampilan jam.
3. Gulir ke tampilan jamnya dan pilih. Pengaturannya ada di ponsel, di aplikasi Connect IQ Store.

## Di AMOLED

Tampilan jam yang dibangun di atas gambar tampil paling indah di hitam pekat AMOLED: aurora [[norrsken]] di atas pegunungan bersalju, pohon fraktal [[gren]] dari cahaya bara, ombak [[dyning]] yang pecah. Saat jam tangan beristirahat, layar selalu menyala meninggalkan gambarnya dan hanya menyisakan dial yang hemat, dan itu penting di jam tangan yang Anda pakai berhari-hari di pegunungan: [[garmin-watch-face-battery-life|berapa banyak baterai yang dipakai tampilan jam]] menjelaskannya.

[[cards:norrsken,gren,dyning]]

## Di Pro Solar

Layar memory-in-pixel Pro Solar menampilkan 64 warna dan justru membutuhkan cahaya, bukan menghabiskannya. Tampilan jam dengan angka besar dan kontras kuat paling mudah dibaca di sana: [[klar]], [[stor]] dengan tema Paper, dan [[kol]], panel taktis di atas anyaman karbon. Di sini detik tetap berdetak meski pergelangan tangan Anda diturunkan.

[[cards:klar,stor,kol]]

## Data untuk hari-hari panjang di alam

fēnix adalah jam tangan untuk hari-hari di pegunungan, dan tampilan jam data menaruh apa yang Anda periksa di satu layar. [[karta]] menempatkan data Anda dan pengukur di tepi dial di atas peta topografi gelap; [[lage]] memberi setiap data penilaian, di depan atau tertinggal; [[blackline]] menjalankan pita arah langsung di bagian atas, kompas di tampilan jamnya sendiri; dan [[flyg]] membaca ketinggian Anda seperti altimeter pilot.

[[cards:karta,lage,blackline]]

## Yang ditambahkan fēnix 9

- Layar sentuh: tahan data di tampilan jam Glean berbayar dan jam tangan membuka ringkasan miliknya sendiri untuk data itu; tahan tanggal untuk kalender Anda.
- VO2 max dan skor tidur sebagai data, di samping detak jantung, Body Battery, stres, dan lainnya: [[garmin-watch-face-icons-explained|arti setiap ikon]].
- Memori untuk membawa gambar yang dihasilkan di balik dial.

Beralih dari fēnix 8? [[garmin-fenix-8-watch-faces|Tampilan jam untuk fēnix 8]] menunjukkan apa yang cocok untuknya; tampilan jam yang sudah Anda beli juga berjalan di jam tangan baru Anda, tanpa membayar dua kali.
""",
    },
    {
        "slug": "garmin-venu-watch-faces",
        "date": "2026-12-11",
        "title": "Tampilan Jam untuk Garmin Venu 4, Venu 3, dan Venu 2 · Glean",
        "h1": "Tampilan jam untuk Garmin Venu",
        "description": "Tampilan jam Connect IQ untuk Venu 4, Venu 3, 3S, Venu 2, 2S, dan 2 Plus: cara mengganti tampilan "
                       "jam, tampilan jam yang cocok untuk layar AMOLED, dan biaya baterai layar selalu menyala.",
        "text": """
Venu adalah jam pintar sehari-hari dari Garmin, dengan layar AMOLED terang yang menampilkan tampilan jam dengan sangat baik. Setiap tampilan jam Glean berjalan di Venu 4 ukuran 41 dan 45 mm, Venu 3 dan 3S, serta Venu 2, 2S, dan 2 Plus, masing-masing digambar untuk ukuran layarnya sendiri.

## Ganti tampilan jam di Venu

1. Pasang tampilan jam dari aplikasi Connect IQ Store di ponsel Anda, dengan Venu Anda dipilih di bagian atas: [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan caranya.
2. Di jam tangan, sentuh dan tahan tampilan jam, atau buka pengaturan jam tangan lalu pilih menu tampilan jam.
3. Geser ke tampilan jamnya dan pilih. Pengaturannya ada di ponsel, di aplikasi Connect IQ Store.

## Tampilan jam yang dibuat untuk AMOLED

Layar Venu menampilkan hitam pekat dan rentang warna penuh. [[norrsken]] menaruh angka besar di atas aurora utara; [[blom]] dahan sakura yang bunganya adalah Body Battery Anda, di bawah langit yang mengikuti matahari; [[glimt]] sapaan lembut dalam gradasi biru, ungu, dan merah muda.

[[cards:norrsken,blom,glimt]]

## Tampilan jam elegan untuk Venu yang lebih kecil

Di Venu 4 41 mm, Venu 3S, dan Venu 2S, tampilan jam dengan detail halus terlihat seperti perhiasan. [[parla]] punya dial mutiara dengan jarum rose gold dan batu potong di setiap jam; [[krans]] karangan mawar yang membuka satu bunga untuk setiap seperdua belas target langkah Anda; [[stjarna]] rasi zodiak Anda dengan bintang sungguhan, dengan bulan dalam fase sebenarnya.

[[cards:parla,krans,stjarna]]

## Layar selalu menyala di Venu

Dengan layar selalu menyala, Venu membiarkan sebagian layarnya tetap menyala saat Anda tidak melihat, dan baterainya terkuras jauh lebih cepat. Setiap tampilan jam Glean menggambar dial selalu menyala yang hemat miliknya sendiri, menyalakan kurang dari sepersepuluh piksel layar, dan meninggalkan gambarnya. Matikan layar selalu menyala dan tampilan jam menyala saat Anda mengangkat pergelangan tangan. [[garmin-watch-face-battery-life|Tampilan jam dan baterai Garmin Anda]] menjelaskannya.

## Sentuh dan tahan

Di Venu 3 atau 4, sentuh dan tahan data di tampilan jam Glean berbayar dan jam tangan membuka ringkasan miliknya sendiri untuk data itu, lengkap dengan detailnya; tahan tanggal untuk membuka kalender Anda. Venu 3 dan 4 juga memberi tampilan jam skor tidur dan VO2 max Anda.

## Venu yang mana

Venu generasi pertama hanya menjalankan tampilan jam gratis dan edisi uji coba gratis, karena Garmin tidak menjual tampilan jam berbayar untuknya. Venu Sq dan Venu X1 punya layar persegi, sedangkan tampilan jam kami digambar untuk layar bundar.

Saat sesuatu tidak tampil sebagaimana mestinya, [[garmin-watch-face-not-showing|tampilan jam yang tidak mau terpasang atau tidak muncul]] punya cara mengatasinya.
""",
    },
    {
        "slug": "garmin-vivoactive-watch-faces",
        "date": "2026-12-11",
        "title": "Tampilan Jam untuk Garmin vívoactive 6 dan vívoactive 5 · Glean",
        "h1": "Tampilan jam untuk Garmin vívoactive",
        "description": "Tampilan jam Connect IQ untuk vívoactive 6 dan vívoactive 5: cara mengganti tampilan jam, tampilan "
                       "jam yang cocok untuk layar AMOLED yang terang, dan mana yang berjalan di vívoactive 4.",
        "text": """
vívoactive 5 dan 6 memakai layar yang sama: AMOLED bundar yang terang, 390 x 390 piksel, dengan layar sentuh dan dua tombol. Setiap tampilan jam Glean berjalan di keduanya, digambar untuk layar itu.

## Ganti tampilan jam di vívoactive 5 atau 6

1. Pasang tampilan jam dari aplikasi Connect IQ Store di ponsel Anda, dengan vívoactive Anda dipilih di bagian atas: [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan caranya.
2. Di jam tangan, sentuh dan tahan tampilan jam, atau buka pengaturan jam tangan lalu pilih menu tampilan jam.
3. Geser ke tampilan jamnya dan pilih. Pengaturannya ada di ponsel, di aplikasi Connect IQ Store.

Jika tampilan jam tidak mau berganti, atau tampilan jam baru tidak ada di daftar, biasanya pemasangannya belum sampai ke jam tangan: [[garmin-watch-face-not-showing|tampilan jam yang tidak mau terpasang atau tidak muncul]] punya cara mengatasinya.

## Tampilan jam untuk layar yang terang

AMOLED vívoactive membuat warna berpendar. [[lov]] adalah dahan maple yang daun musim gugurnya adalah Body Battery Anda, berguguran saat hari menguras energi Anda; [[raket]] menerbangkan roket mengelilingi dial ke bulan saat Anda berjalan; [[kompis]] memelihara hewan peliharaan kecil yang suasana hatinya mengikuti Body Battery Anda.

[[cards:lov,raket,kompis]]

## Untuk setiap hari dan setiap latihan

vívoactive dipakai untuk segala hal, dan tampilan jam ini memberi gambaran hari Anda dalam sekali lihat: [[ringar]] menaruh tiga cincin target di sekitar waktu yang besar dan tenang; [[ruta]] menaruh data Anda di ubin berwarna tegas, terbaca sejauh lengan; [[vecka]] menggambar minggu Anda sebagai tujuh batang dibandingkan target Anda.

[[cards:ringar,ruta,vecka]]

## Sentuh dan tahan

Sentuh dan tahan data di tampilan jam Glean berbayar dan jam tangan membuka ringkasan miliknya sendiri untuk data itu, lengkap dengan detailnya; tahan tanggal untuk kalender Anda.

## Baterai

Di vívoactive AMOLED, layar selalu menyala adalah penentu baterai Anda, lebih dari tampilan jam mana pun. Setiap tampilan jam Glean menggambar dial selalu menyala yang hemat miliknya sendiri; dengan layar selalu menyala dimatikan, tampilan jam menyala saat Anda mengangkat pergelangan tangan. [[garmin-watch-face-battery-life|Tampilan jam dan baterai Garmin Anda]] menjelaskannya.

## vívoactive 4, 4S, dan 3 Music

Garmin tidak menjual tampilan jam berbayar untuk model ini, jadi tampilan jam berbayar kami tidak ada di tokonya. Tampilan jam gratis ada, [[vila]], [[sida]], [[fjaril]], dan [[lykt]], begitu juga edisi uji coba gratis [[siffra]], [[kol]], [[gitter]], dan [[flyg]]: setelah dua hari uji cobanya habis, [[unlock|kode buka kunci]] dari situs ini mempertahankannya.
""",
    },
    {
        "slug": "garmin-forerunner-165-watch-faces",
        "date": "2026-12-11",
        "title": "Tampilan Jam untuk Garmin Forerunner 165, 170, dan 70 · Glean",
        "h1": "Tampilan jam untuk Garmin Forerunner 165",
        "description": "Tampilan jam Connect IQ untuk Forerunner 165 dan 165 Music, serta 170 dan 70 yang memakai layar yang "
                       "sama: cara mengganti tampilan jam dan mana yang cocok untuk jam lari AMOLED.",
        "text": """
Forerunner 165 membawa layar AMOLED ke jam lari Garmin yang paling terjangkau: 390 x 390 piksel, terang dan tajam. Forerunner 170 dan 70 punya layar yang sama, dan setiap tampilan jam Glean berjalan di ketiganya, termasuk edisi Music, digambar untuk ukuran itu.

## Ganti tampilan jam di Forerunner 165

1. Pasang tampilan jam dari aplikasi Connect IQ Store di ponsel Anda, dengan Forerunner Anda dipilih di bagian atas: [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan caranya.
2. Di jam tangan, dari tampilan jam, tekan dan tahan tombol UP (yang juga bertuliskan MENU) lalu pilih menu tampilan jam.
3. Gulir ke tampilan jamnya dan pilih. Pengaturannya ada di ponsel, di aplikasi Connect IQ Store.

## Besar dan jelas di antara lari

Di jam seukuran ini, tampilan jam yang terbaca sekali lihat sambil berlari sangat berharga. [[tavla]] menaruh waktu dengan angka gaya rambu jalan dan empat data dalam huruf besar di bawahnya; [[siffra]] membuat angka sebesar yang muat di layar bundar, dan punya edisi uji coba gratis; [[klar]] menumpuk jam di atas menit.

[[cards:tavla,siffra,klar]]

## Data latihan di tampilan jam

Atur satu tempat ke waktu pemulihan dan Anda tahu kapan siap berlatih berat lagi; detak jantung, Body Battery, dan stres menunjukkan bagaimana hari Anda berjalan. [[lage]] memberi setiap data penilaian, di depan atau tertinggal; [[kurva]] menggambar grafik beberapa jam terakhir detak jantung, Body Battery, dan stres; [[vecka]] menggambar minggu Anda sebagai tujuh batang dibandingkan target Anda. [[garmin-running-watch-face|Tampilan jam untuk pelari]] punya lebih banyak lagi.

[[cards:lage,kurva,vecka]]

## Gambar di AMOLED

Layar 165 juga menampilkan warna dengan baik: aurora utara [[norrsken]], pohon fraktal [[gren]] dari cahaya bara, matahari terbenam neon [[kust]] di atas laut.

[[cards:norrsken,gren,kust]]

## Layar sentuh dan baterai

Forerunner 165 punya layar sentuh: tahan data di tampilan jam Glean berbayar dan jam tangan membuka ringkasan miliknya sendiri untuk data itu, dan tahan tanggal untuk kalender Anda. Dengan layar selalu menyala baterai terkuras lebih cepat; setiap tampilan jam Glean menggambar dial selalu menyala yang hemat miliknya sendiri, dan [[garmin-watch-face-battery-life|tampilan jam dan baterai Garmin Anda]] menjelaskan pilihannya.

[[garmin-forerunner-watch-faces|Panduan Forerunner]] membahas setiap Forerunner lainnya, dan [[garmin-forerunner-970-watch-faces|panduan Forerunner 970]] model andalannya.
""",
    },
    {
        "slug": "garmin-forerunner-970-watch-faces",
        "date": "2026-12-11",
        "title": "Tampilan Jam untuk Garmin Forerunner 970, 965, dan 570 · Glean",
        "h1": "Tampilan jam untuk Garmin Forerunner 970",
        "description": "Tampilan jam Connect IQ untuk Forerunner 970 serta 965 dan 570 47 mm yang memakai layarnya: cara "
                       "mengganti tampilan jam, tampilan jam data untuk latihan, dan gambar untuk AMOLED.",
        "text": """
Forerunner 970 adalah jam lari andalan Garmin, dengan layar AMOLED 454 x 454 piksel; Forerunner 965 dan 570 47 mm memakai layar yang sama, dan 570 42 mm punya layar 390 piksel. Setiap tampilan jam Glean berjalan di semuanya, digambar untuk setiap ukuran.

## Ganti tampilan jam di Forerunner 970

1. Pasang tampilan jam dari aplikasi Connect IQ Store di ponsel Anda, dengan Forerunner Anda dipilih di bagian atas: [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan caranya.
2. Di jam tangan, dari tampilan jam, tekan dan tahan tombol UP (yang juga bertuliskan MENU) lalu pilih menu tampilan jam; atau sentuh dan tahan tampilan jamnya.
3. Gulir ke tampilan jamnya dan pilih. Pengaturannya ada di ponsel, di aplikasi Connect IQ Store.

## Data untuk blok latihan

Jam untuk latihan serius layak punya tampilan jam yang menunjukkan posisi Anda. [[lage]] memberi setiap data di sekitar waktunya yang besar sebuah penilaian: di depan atau di belakang pace Anda, naik atau turun. [[knut]] punya enam data, dua pengukur target, serta kemarin, hari ini, dan besok di dalam tali yang dikepang. [[logg]] menampilkan tujuh baris data, masing-masing dengan bilah menuju targetnya atau grafik garis dua jam.

[[cards:lage,knut,logg]]

Tempat mana pun bisa menampilkan waktu pemulihan, VO2 max, atau skor tidur, data yang diberikan 970 kepada tampilan jam tetapi tidak oleh jam tangan yang lebih lama: [[garmin-watch-face-icons-explained|arti setiap ikon]]. [[garmin-running-watch-face|Tampilan jam untuk pelari]] punya lebih banyak lagi.

## Gambar di AMOLED yang besar

Layar 970 cukup besar dan tajam untuk tampilan jam yang dibangun di atas gambar: aurora [[norrsken]], ombak [[dyning]] yang pecah dalam cahaya hijau kebiruan, pakis fraktal [[ormbunke]].

[[cards:norrsken,dyning,ormbunke]]

## Layar sentuh, dan baterai

Tahan data di tampilan jam Glean berbayar dan jam tangan membuka ringkasan miliknya sendiri untuk data itu; tahan tanggal untuk kalender Anda. Dengan layar selalu menyala baterai terkuras lebih cepat, jadi setiap tampilan jam Glean menggambar dial selalu menyala yang hemat miliknya sendiri: [[garmin-watch-face-battery-life|tampilan jam dan baterai Garmin Anda]] menjelaskannya.

[[garmin-forerunner-watch-faces|Panduan Forerunner]] membahas setiap Forerunner lainnya, dan [[garmin-forerunner-165-watch-faces|panduan Forerunner 165]] AMOLED yang lebih kecil.
""",
    },
    {
        "slug": "garmin-fenix-7-epix-watch-faces",
        "date": "2026-12-11",
        "title": "Tampilan Jam untuk Garmin fēnix 7 dan epix (Gen 2, Pro) · Glean",
        "h1": "Tampilan jam untuk Garmin fēnix 7 dan epix",
        "description": "Tampilan jam Connect IQ untuk fēnix 7, 7S, 7X, dan Pro, serta epix Gen 2 dan epix Pro: cara "
                       "mengganti tampilan jam, yang cocok untuk memory-in-pixel dan AMOLED, dan datanya.",
        "text": """
fēnix 7 dan epix (Gen 2) adalah jam yang sama dengan dua jenis layar: fēnix 7 dengan layar memory-in-pixel, selalu menyala dan paling mudah dibaca di bawah sinar matahari, epix dengan AMOLED. Setiap tampilan jam Glean berjalan di semuanya, dari fēnix 7S sampai epix Pro 51 mm, digambar untuk setiap layar.

## Layar mana yang dimiliki jam Anda

- fēnix 7S dan 7S Pro: memory-in-pixel, 240 piksel.
- fēnix 7 dan 7 Pro: memory-in-pixel, 260 piksel.
- fēnix 7X dan 7X Pro, bersama Enduro 2 dan tactix 7: memory-in-pixel, 280 piksel.
- epix Pro 42 mm: AMOLED, 390 piksel. epix (Gen 2) dan epix Pro 47 mm: 416. epix Pro 51 mm: 454.

## Ganti tampilan jam

1. Pasang tampilan jam dari aplikasi Connect IQ Store di ponsel Anda, dengan jam tangan Anda dipilih di bagian atas: [[install-garmin-watch-face|cara memasang tampilan jam]] menjelaskan caranya.
2. Di jam tangan, dari tampilan jam, tekan dan tahan tombol MENU (tombol tengah di sebelah kiri) lalu pilih menu tampilan jam.
3. Gulir ke tampilan jamnya dan pilih. Pengaturannya ada di ponsel, di aplikasi Connect IQ Store.

## Di fēnix 7

Memory-in-pixel menampilkan 64 warna dan paling mudah dibaca dalam cahaya terang, jadi tampilan jam dengan angka besar dan kontras kuat cocok untuknya, dan detik tetap berdetak meski pergelangan tangan Anda diturunkan. [[klar]] menggambar waktu gelap di atas latar terang; [[blackline]] adalah instrumen taktis dengan pita arah langsung, kompas di bagian atas tampilan jam; [[fjell]] adalah gunung yang dipenuhi salju saat Anda bergerak, di bawah langit yang mengikuti matahari.

[[cards:klar,blackline,fjell]]

## Di epix

AMOLED epix membuat gambar berpendar: aurora utara [[norrsken]], dial gotik [[natt]] dengan bulan dalam fase sebenarnya, pohon fraktal [[gren]] dari cahaya bara. Saat jam beristirahat, layar selalu menyala hanya menyisakan dial yang hemat dan meninggalkan gambarnya: [[garmin-watch-face-battery-life|berapa banyak baterai yang dipakai tampilan jam]] menjelaskannya.

[[cards:norrsken,natt,gren]]

## Kolom data

fēnix menampilkan banyak hal, dan tampilan jam data menatanya agar mudah dibaca: [[datum]] menaruh datanya di sekitar waktu yang besar dan jelas; [[karta]] menempatkan data Anda dan pengukur di tepi dial di atas peta topografi gelap; [[kol]] memberi waktu yang sangat besar, dua pengukur busur, dan lima data di atas anyaman karbon. Setiap data ditandai dengan ikonnya: [[garmin-watch-face-icons-explained|arti setiap ikon]].

[[cards:datum,karta,kol]]

## Layar sentuh di fēnix 7 dan epix

Keduanya punya layar sentuh: tahan data di tampilan jam Glean berbayar dan jam tangan membuka ringkasan miliknya sendiri untuk data itu; tahan tanggal untuk kalender Anda. Nanti beralih ke fēnix 8 atau 9? Tampilan jam yang sudah Anda beli ikut bersama Anda: lihat [[garmin-fenix-8-watch-faces|fēnix 8]] dan [[garmin-fenix-9-watch-faces|fēnix 9]].
""",
    },
    {
        "slug": "garmin-watch-face-not-showing",
        "date": "2026-12-11",
        "title": "Tampilan Jam Garmin Tidak Muncul atau Tidak Bisa Dipasang: Solusinya · Glean",
        "h1": "Saat tampilan jam Garmin tidak mau terpasang, muncul, atau berganti",
        "description": "Yang perlu dilakukan saat tampilan jam Connect IQ tertahan dalam antrean, tidak terpasang, tidak ada "
                       "di daftar di jam, tidak mau berganti, menampilkan --, atau simbol IQ.",
        "text": """
Pemasangan tampilan jam berjalan dari aplikasi Connect IQ Store, lewat Garmin Connect dan Bluetooth, ke jam tangan. Saat tampilan jam tidak muncul, salah satu langkah itu belum terjadi. Berikut penyebab yang biasa, sesuai urutan yang layak diperiksa.

## Tertahan dalam antrean, atau tidak terpasang

Tampilan jam yang berstatus dalam antrean sedang menunggu jam tangan melakukan sinkronisasi. Ia terkirim saat jam tangan berikutnya sinkron dengan Garmin Connect di ponsel Anda.

1. Dekatkan jam tangan ke ponsel, dengan Bluetooth aktif.
2. Buka Garmin Connect di ponsel dan sinkronkan jam tangan secara manual: tarik ke bawah di layar utama, atau pakai tombol sinkronisasi di halaman perangkat Anda.
3. Biarkan Garmin Connect terbuka sampai sinkronisasi selesai; tampilan jam butuh satu atau dua menit.
4. Masih dalam antrean? Mulai ulang jam tangan dan ponsel, lalu sinkronkan lagi.

Kedua aplikasi sebaiknya versi terbaru, begitu juga firmware jam tangan: aplikasi Connect IQ Store atau firmware yang lama adalah penyebab yang umum.

## Tampilan jam tidak ada di daftar di jam tangan

Dari tampilan jam, buka daftar tampilan jam (tekan dan tahan MENU atau UP lalu pilih menu tampilan jam, atau sentuh dan tahan tampilan jam di jam berlayar sentuh). Jika tampilan jam baru tidak ada di sana, pemasangannya belum sampai ke jam tangan: sinkronkan seperti di atas. Periksa juga bahwa perangkat yang dipilih di bagian atas aplikasi Connect IQ Store adalah jam tangan yang sedang Anda pakai: jika Anda punya lebih dari satu Garmin, tampilan jam bisa terkirim ke jam yang lain.

## Jam tangan sudah penuh

Jam tangan hanya bisa menampung sejumlah terbatas tampilan jam, aplikasi, dan widget. Saat penuh, yang baru tidak bisa masuk. Di aplikasi Connect IQ Store, buka tampilan jam yang terpasang di jam tangan Anda dan hapus yang tidak lagi Anda pakai, lalu sinkronkan. Tampilan jam yang sudah Anda beli bisa dipasang lagi kapan saja, tanpa membayar dua kali.

## Tampilan jam tidak mau berganti

Tampilan jam yang Anda pilih di jam tangan adalah yang dipakainya. Jika kembali ke yang lama, atau daftarnya tidak bergerak, mulai ulang jam tangan. Di jam berlayar sentuh, pastikan layar sentuh tidak terkunci.

## Pengaturan yang tidak diterapkan

Pengaturan tampilan jam disimpan di ponsel dan dikirim ke jam tangan saat sinkronisasi berikutnya. Simpan di aplikasi Connect IQ Store, dekatkan jam tangan, dan sinkronkan. Jika masih belum terlihat, ganti ke tampilan jam lain lalu kembali, supaya tampilan jam membaca pengaturannya lagi.

## Tampilan jam membeku, atau menampilkan simbol IQ

Tampilan jam yang berhenti, atau huruf IQ dengan tanda seru di tempat tampilan jam, berarti tampilan jam mengalami galat. Mulai ulang jam tangan dulu. Jika terjadi lagi, periksa di toko apakah ada pembaruan untuk tampilan jam itu, dan jika tidak ada, tulis ke pengembangnya lewat kontak di halaman tokonya, seperti dijelaskan di [[help#contact|halaman bantuan]]: kami memperbaiki apa yang dilaporkan.

## Data menampilkan --

Itu tanda tampilan jam jujur, bukan rusak: ia belum punya data yang benar untuk ditampilkan. Cuaca muncul begitu jam tangan menerima prakiraan dari ponsel Anda; matahari terbit dan terbenam begitu jam tahu di mana Anda berada. [[help|Halaman bantuan]] menjelaskan setiap kasus, dan [[garmin-watch-face-icons-explained|arti setiap ikon]] menjelaskan bagian lain tampilan jam.

## Uji coba menampilkan Trial over

Edisi uji coba gratis menjalankan seluruh tampilan jam selama dua hari, lalu terkunci dan menampilkan kode QR. Untuk menyimpan tampilan jamnya, beli di toko atau dapatkan [[unlock|kode buka kunci]] di sini.
""",
    },
    {
        "slug": "garmin-sunrise-sunset-watch-face",
        "date": "2026-12-11",
        "title": "Tampilan Jam Garmin dengan Waktu Matahari Terbit dan Terbenam · Glean",
        "h1": "Tampilan jam Garmin dengan matahari terbit dan terbenam",
        "description": "Tampilan jam yang menampilkan matahari terbit dan terbenam: sebagai waktu di tempat mana pun, cincin "
                       "siang 24 jam, busur siang, langit yang mengikuti matahari, dan golden hour.",
        "text": """
Garmin Anda tahu kapan matahari terbit dan terbenam di tempat Anda berada, dan tampilan jam bisa menampilkannya: sebagai waktu matahari terbit atau terbenam berikutnya, sebagai cahaya sepanjang hari yang digambar di sekeliling dial, atau sebagai langit yang berwarna sesuai jamnya. Tidak perlu GPS: tampilan jam memakai lokasi cuaca jam tangan Anda, atau lokasi aktivitas terakhir Anda.

## Cahaya sepanjang hari

[[dygn]] menggambar hari Anda sebagai cincin 24 jam dengan tengah hari di atas, cahaya siang hari ini menyala hangat dari matahari terbit sampai terbenam dan matahari berdiri di jam saat ini, dengan waktu matahari terbit dan terbenam hari ini di bawahnya, atau sisa waktu siang. [[blackline]] menjalankan busur siang di sepanjang tepi bawahnya yang terisi dari matahari terbit sampai terbenam, di bawah pita arah langsung.

[[cards:dygn,blackline]]

## Langit yang mengikuti matahari

Di pemandangan ini, langit itu sendiri memberi tahu di mana matahari berada: fajar, siang, senja, dan malam, dihitung dari lokasi Anda, bukan sekadar dari jam.

- [[fjell]]: gunung yang dipenuhi salju saat Anda bergerak.
- [[hav]]: teluk yang air pasangnya adalah Body Battery Anda, dengan bulan di atas air setelah gelap.
- [[eng]], [[blom]], dan [[lov]]: ladang lavender, dahan sakura, dan dahan maple.

[[cards:fjell,hav,eng]]

## Matahari terbit atau terbenam berikutnya di tempat mana pun

Di setiap tampilan jam Glean yang punya data, tempat mana pun bisa menampilkan matahari terbit atau terbenam berikutnya: di pagi hari matahari terbenam yang akan datang, setelah gelap matahari terbit berikutnya, ditandai dengan matahari di cakrawala. Pilih di pengaturan tampilan jam: [[customize-garmin-watch-face|cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan caranya. [[siffra]] juga mengubah angkanya menjadi merah malam setelah matahari terbenam, agar mata Anda nyaman dalam gelap.

## Golden hour dan blue hour

Untuk fotografer, [[ljus]] adalah widget untuk cahaya itu sendiri: hitung mundur ke golden hour dan blue hour di ringkasannya, cahaya hari ini di sekeliling dial, dan kompas ke arah matahari terbenam.

[[cards:ljus,siffra]]

## Saat matahari terbit menampilkan --

Tampilan jam menampilkan -- sampai ia tahu di mana Anda berada, alih-alih menebak. Biarkan jam tangan menerima cuaca lewat Garmin Connect di ponsel Anda, atau rekam aktivitas di luar ruangan dengan GPS, dan waktunya akan muncul. [[help|Halaman bantuan]] menjelaskannya.
""",
    },
    {
        "slug": "garmin-watch-face-with-seconds",
        "date": "2026-12-11",
        "title": "Tampilan Jam Garmin dengan Detik dan Jarum Detik · Glean",
        "h1": "Tampilan jam Garmin dengan detik",
        "description": "Tampilan jam dengan detik dalam angka atau jarum detik yang menyapu: kenapa detik berhenti di sebagian "
                       "layar saat Anda menurunkan pergelangan tangan, dan berapa biaya baterainya.",
        "text": """
Banyak tampilan jam Connect IQ hanya menampilkan jam dan menit. Setiap tampilan jam Glean berbayar bisa menampilkan detik, dan punya pengaturan untuk mematikannya. Apakah detik tetap berjalan saat pergelangan tangan Anda diturunkan bergantung pada layar jam tangan Anda.

## Jarum detik

Di tampilan jam analog ini, detik punya jarumnya sendiri:

- [[visare]]: jarum detik ramping dengan penyeimbang bundar yang berdetak atau menyapu, di dial dengan dua belas angka besar.
- [[frost]]: jarum detik dengan penyeimbang berbentuk kepingan salju, berdetak atau menyapu, di atas dial es.
- [[matare]]: jarum detik yang berdetak atau menyapu mengelilingi lintasan menit, di atas tiga pengukur instrumen.
- [[atelier]]: detik kecil yang menyapu di posisi pukul enam, dalam subdialnya sendiri, seperti pada jam tangan formal.
- [[flyg]]: penanda oranye yang bergerak di sepanjang tepi bersama detik, di altimeter pilot.

[[cards:visare,frost,matare]]

## Detik dalam angka

Tampilan jam digital menaruh detik di samping atau di bawah waktu: [[kol]] di samping waktu putih yang besar di atas anyaman karbon, [[knut]] di samping waktu dengan nomor minggu, dan [[datum]] dengan detik langsung di samping tanggal. [[artefact]] mendenyutkan titik dua neon di antara tabung nixie-nya setiap detik.

[[cards:kol,knut,artefact]]

## Kenapa detik berhenti saat pergelangan tangan diturunkan

- Di layar memory-in-pixel, seperti fēnix 7, fēnix Solar, Forerunner 255, atau Instinct, detik terus berjalan sepanjang waktu: Garmin mengizinkan tampilan jam menggambar ulang sebagian kecil layar setiap detik, dalam anggaran daya yang ketat.
- Di layar AMOLED, seperti Venu, vívoactive 5, Forerunner 165 atau 970, fēnix 8, atau epix, detik tampil selama layar menyala. Layar selalu menyala tidak menampilkannya, untuk menghemat layar dan baterai.

## Biaya detik

Sangat kecil di layar memory-in-pixel, karena tampilan jam hanya menggambar ulang kotak kecil detik. Jika Anda ingin setiap jam baterai yang tersisa, matikan detik di pengaturan tampilan jam: [[garmin-watch-face-battery-life|tampilan jam dan baterai Garmin Anda]] punya pengaturan lain yang lebih berpengaruh.

[[customize-garmin-watch-face|Cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan pengaturan tampilan jam, dan halaman [[analog|tampilan jam analog]] menampilkan setiap tampilan jam berjarum.
""",
    },
    {
        "slug": "garmin-running-watch-face",
        "date": "2026-12-11",
        "title": "Tampilan Jam Garmin Terbaik untuk Pelari · Glean",
        "h1": "Tampilan jam Garmin untuk pelari",
        "description": "Tampilan jam untuk lari: waktu pemulihan, VO2 max, detak jantung, Body Battery, dan aktivitas minggu "
                       "Anda di satu layar, plus angka besar yang terbaca sambil bergerak.",
        "text": """
Saat berlari, jam tangan Anda menampilkan layar aktivitasnya, bukan tampilan jam. Tampilan jam adalah yang Anda lihat sepanjang sisa hari: apakah Anda sudah pulih, bagaimana minggu Anda berjalan, berapa banyak energi yang tersisa untuk sesi latihan nanti malam. Tampilan jam ini menaruh semua itu di satu layar.

## Data yang penting bagi pelari

Di setiap tampilan jam Glean yang punya data, setiap tempat bisa menampilkan salah satu dari hingga dua puluh data. Bagi pelari, yang berguna adalah:

- Waktu pemulihan: jam yang tersisa sampai Anda siap berlatih berat lagi.
- VO2 max: ukuran kebugaran Anda dari Garmin, di jam tangan yang melaporkannya.
- Detak jantung saat ini, serta Body Battery dan stres, untuk seberapa siap Anda hari ini.
- Skor tidur, untuk bagaimana tidur Anda semalam.
- Menit intensitas minggu ini, jarak dan langkah hari ini.

Di jam tangan terkini, tempat Jarak juga bisa menampilkan jarak lari minggu ini, dihitung dari hari pertama minggu di jam tangan Anda. [[customize-garmin-watch-face|Cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan caranya, dan [[garmin-watch-face-icons-explained|arti setiap ikon]] menjelaskan gambar di sampingnya.

## Tampilan jam yang dibangun dari data Anda

[[lage]] memberi setiap data di sekitar waktunya yang besar sebuah penilaian, di depan atau di belakang pace Anda, di atas grafik beberapa jam terakhir. [[kurva]] menggambar grafik detak jantung, Body Battery, stres, dan tekanan udara selama beberapa jam terakhir, masing-masing dengan nilai tertinggi dan terendahnya. [[vecka]] menggambar minggu Anda sebagai tujuh batang, setiap hari dibandingkan targetnya, dengan hari-hari minggu lalu yang belum tiba sebagai garis tepi, jadi selalu ada yang bisa dikalahkan.

[[cards:lage,kurva,vecka]]

## Terbaca sambil bergerak

Saat jogging pemanasan atau berjalan pulang, tampilan jam yang terbaca sekali lihat lebih berharga daripada yang padat. [[tavla]] menaruh waktu dengan angka gaya rambu jalan dan empat data dalam huruf besar; [[ruta]] menaruh setiap data di ubin berwarna tegas; [[ringar]] menaruh tiga cincin target di sekitar waktu yang besar dan tenang.

[[cards:tavla,ruta,ringar]]

## Setiap langkah dihitung

[[one-more-step]] menjumlahkan jarak yang diukur jam tangan Anda setiap hari menjadi perjalanan mengelilingi khatulistiwa, 40.075 km, dengan jarak-jarak terkenal yang dilewati di sepanjang jalan: lari dan jalan kaki Anda semuanya ikut dihitung.

Panduan untuk [[garmin-forerunner-watch-faces|Forerunner]], [[garmin-forerunner-165-watch-faces|Forerunner 165]], dan [[garmin-forerunner-970-watch-faces|Forerunner 970]] menunjukkan apa yang cocok untuk setiap layar.
""",
    },
    {
        "slug": "garmin-analog-watch-face",
        "date": "2026-12-11",
        "title": "Tampilan Jam Analog Terbaik untuk Garmin: Jarum Klasik, Data Pintar · Glean",
        "h1": "Tampilan jam analog untuk Garmin",
        "description": "Tampilan jam Connect IQ analog dengan jarum sungguhan: jam tangan formal, dial yang mudah dibaca, panel "
                       "instrumen, altimeter pilot, dan lainnya, dengan data Anda di sekelilingnya.",
        "text": """
Tampilan jam analog terbaca sekali lihat, dari sudut jarumnya, sebelum Anda membaca satu angka pun. Tampilan jam ini digambar seperti dial jam tangan sungguhan, masing-masing dengan karakternya sendiri, dan menyimpan data Anda tetap dekat di sekelilingnya.

## Klasik dan formal

[[atelier]] adalah jam tangan formal untuk jam pintar: dial guilloche bermotif sinar matahari, jarum dauphine yang dipoles, jendela hari dan tanggal serta tiga subdial, dengan nama atau inisial Anda di bawah angka dua belas. [[parla]] adalah perhiasan: dial mutiara, jarum rose gold, dan batu potong di setiap jam. [[frost]] adalah dial musim dingin dari es dengan indeks kristal dan kepingan salju di tengah yang tumbuh bersama langkah Anda.

[[cards:atelier,parla,frost]]

## Mudah dibaca

[[visare]] punya dua belas angka besar dan dua jarum yang tidak mungkin tertukar: jarum jam yang pendek, lebar, dan putih, dan jarum menit yang panjang dan berwarna. Ini dibuat untuk dibaca tanpa kacamata.

## Instrumen

[[matare]] adalah panel instrumen: tiga pengukur dengan skala dan jarum, empat data di sudut, dan jarum bergaris tepi agar semuanya tetap terbaca. [[flyg]] adalah altimeter pilot, dengan jarum putih yang lebar dan ketinggian Anda di jendelanya; ia punya edisi uji coba gratis. [[dack]] adalah roda balap yang dilihat dari samping, bannya terisi oleh langkah Anda.

[[cards:matare,flyg,dack]]

## Dengan cerita

[[natt]] adalah dial gotik dengan bulan dalam fase sebenarnya di jendela pada pukul enam. [[skold]] adalah perisai Viking bundar yang 24 runenya menyala satu per satu saat langkah Anda mencapai targetnya.

[[cards:natt,skold,visare]]

## Detik, dan dial selalu menyala

Sebagian besar tampilan jam ini punya jarum detik, berdetak atau menyapu, atau dimatikan: [[garmin-watch-face-with-seconds|tampilan jam dengan detik]] menjelaskan kapan ia berjalan. Di jam tangan AMOLED yang sedang beristirahat, masing-masing menyisakan dial yang hemat, jarumnya sebagai garis tepi; [[atelier]] hanya menyalakan 1% layar.

Halaman [[analog|tampilan jam analog]] menampilkan semuanya bersama.
""",
    },
    {
        "slug": "minimalist-garmin-watch-face",
        "date": "2026-12-11",
        "title": "Tampilan Jam Sederhana dan Minimalis untuk Garmin · Glean",
        "h1": "Tampilan jam sederhana dan minimalis untuk Garmin",
        "description": "Tampilan jam Connect IQ yang bersih tanpa hal yang tidak Anda perlukan: grid Swiss, angka besar, "
                       "cakrawala sebuah planet, tiga cincin yang tenang, dan cara menyederhanakan tampilan jam apa pun.",
        "text": """
Tampilan jam minimalis menampilkan waktu lebih dulu dan membuat yang lain tetap tenang. Yang ini digambar seperti itu: masing-masing satu ide yang kuat, banyak ruang hitam, dan data hanya di tempat yang Anda minta.

## Waktu, dan sedikit yang lain

[[stor]] menaruh jam di atas menit dengan angka setinggi yang dimungkinkan jam tangan Anda. [[klar]] juga menumpuk waktunya, sebesar yang dimungkinkan layar, dengan satu data di setiap sisi. [[siffra]] membuat angka sebesar yang muat di layar bundar, dengan pengukur di setiap sisi; ia punya edisi uji coba gratis.

[[cards:stor,klar,siffra]]

## Desain yang menarik perhatian

[[gitter]] adalah International Typographic Style di pergelangan tangan Anda: grid enam kolom, jam yang tebal di atas menit dalam warna aksen Anda, tiga data di sel-sel grid. [[horisont]] punya planet gelap yang terbit melintasi dial, cakrawalanya berupa garis cahaya tipis yang memanjang seiring langkah Anda, dalam hitam putih atau salah satu dari empat warna. [[ringar]] menaruh tiga cincin target yang tenang di sekitar waktu yang besar.

[[cards:gitter,horisont,ringar]]

## Tenang seperti kertas

Dua tampilan jam gratis terbaca seperti e-reader: [[sida]] menuliskan waktu sebagai kalimat bahasa Inggris dalam huruf serif buku, "It is a quarter to noon", dan [[vila]] menaruh waktu serif yang besar di atas jam pasir berukir yang pasirnya mengalir saat Anda berjalan.

[[cards:sida,vila]]

## Buat tampilan jam apa pun lebih sederhana

Setiap tampilan jam Glean memungkinkan Anda mematikan datanya, satu per satu, di pengaturannya, dan menyembunyikan detik. Lebih sedikit berarti lebih cepat dibaca dan sedikit lebih hemat baterai: [[customize-garmin-watch-face|cara mengubah apa yang ditampilkan tampilan jam]] menjelaskan caranya. Halaman [[simple|tampilan jam sederhana]] menampilkan semuanya bersama, dan [[easy-to-read-garmin-watch-face|tampilan jam yang mudah dibaca]] menampilkan yang dibuat untuk dibaca tanpa kacamata.
""",
    },
    {
        "slug": "garmin-christmas-tree-watch-face",
        "date": "2026-12-11",
        "updated": "2026-12-19",
        "title": "Pohon Natal Garmin: Cara Memasang Pohon Natal di Jam Garmin Anda · Glean",
        "h1": "Cara memasang pohon Natal di jam tangan Garmin Anda",
        "description": "Pohon Natal di Garmin Anda dalam dua menit: tampilan jam yang pohonnya Anda hias sambil berjalan, "
                       "lampu demi lampu, dengan bintang saat target tercapai dan hitung mundur ke Natal.",
        "text": """
Pohon Natal di Garmin Anda adalah tampilan jam: Anda memasangnya dari ponsel, dan jam tangan memakainya sampai Anda memilih yang lain. Yang ini tidak sekadar berdiri di sana: Anda sendiri yang menghias pohonnya, dengan setiap langkah.

## Langkah demi langkah

1. Di ponsel, buka aplikasi Connect IQ Store dan pastikan jam tangan Anda terpilih di bagian atas.
2. Cari Gran, atau buka [[gran]] di sini dan pilih tombol toko.
3. Pilih Instal. Gran dibayar sekali, melalui Garmin; dekatkan jam tangan ke ponsel selama sinkronisasi.
4. Di jam tangan, tekan dan tahan tombol Menu, pilih Tampilan Jam, lalu pilih Gran. Di Venu atau vívoactive layar sentuh, tekan dan tahan tampilan jamnya langsung.

[[cards:gran]]

## Hias pohonnya sambil bergerak

[[gran]] adalah pohon cemara di malam bersalju dengan 24 lampu di dahannya. Pagi hari lampunya padam dan menyala satu per satu seiring langkah Anda bertambah; bintang di puncak menyala saat Anda mencapai target harian. Berjalan lebih banyak dan pohonnya terhias penuh; beristirahat dan pohon itu menunggu Anda. Di pengaturannya, lampu bisa mengikuti Body Battery, menit intensitas, atau lantai, bukan langkah.

## Hari menuju Natal di bawah pohon

Gran menghitung hari menuju Hari Natal di bawah pohon, di samping kado. Ia juga bisa menghitung ke Malam Natal atau Malam Tahun Baru, atau mematikan hitung mundur, dan empat datanya menampilkan detak jantung, cuaca, Body Battery, dan lainnya.

## Sesuai selera Anda

- Lima tema: Midnight, Snowfall, Nordic, Gold, dan Candy
- Lampu warna-warni, putih hangat, emas, atau biru
- Salju turun ringan, lebat, atau tidak sama sekali, dan salju di dahan atau tidak
- 12 atau 24 jam, detik dan tanggal aktif atau tidak

## Pohon raksasa, atau pohon dalam bola salju

[[julnatt]] menaruh angka besar yang mudah dibaca di atas pohon raksasa yang menyala di alun-alun bersalju. [[glob]] menyimpan pondok, pohon Natalnya, dan kereta luncur Sinterklas dalam bola salju, dan punya edisi uji coba gratis: instal dan seluruh tampilan jam berjalan selama dua hari sebelum Anda memutuskan. Untuk menyimpannya, beli di toko atau dapatkan [[unlock|kode buka kunci]] di sini.

[[cards:julnatt,glob]]

## Saat pohonnya tidak muncul

Tampilan jam yang tetap dalam antrean, atau tidak pernah muncul di jam tangan, belum sampai ke sana: [[garmin-watch-face-not-showing|tampilan jam yang tidak terpasang atau tidak muncul]] membahas solusinya, dan [[install-garmin-watch-face|cara memasang tampilan jam]] setiap langkahnya.

## Lebih banyak untuk musim liburan

Kereta luncur Sinterklas melintasi bulan, Sinterklas sendiri, keluarga manusia salju, dan sweter Natal yang merajut dirinya sendiri saat Anda berjalan: halaman [[christmas|tampilan jam Natal]] menampilkan semuanya.
""",
    },
    {
        "slug": "garmin-new-year-countdown-watch-face",
        "date": "2026-12-19",
        "title": "Tampilan Jam Garmin Hitung Mundur Tahun Baru: Kembang Api, Sampanye, Tengah Malam · Glean",
        "h1": "Tampilan jam Garmin dengan hitung mundur Tahun Baru",
        "description": "Hitung mundur ke Tahun Baru di Garmin Anda: kembang api yang menyala dengan langkah Anda, menara "
                       "sampanye, jam angka Romawi untuk tengah malam, dan tampilan jam untuk resolusi Anda.",
        "text": """
Di Malam Tahun Baru, jam tangan Anda yang menghitung: hari menuju Tahun Baru sepanjang Desember dan, di sebagian besar tampilan jam ini, jam dan menit di hari terakhir, lalu detik-detik terakhir menuju tengah malam. Semuanya berjalan di jam tangan Garmin bulat, dari fēnix dan Forerunner hingga Venu dan vívoactive.

## Kembang api yang menjadi data Anda

[[salva]] meluncurkan tiga kembang api di atas kota pada malam hari, dan masing-masing adalah pengukur: sinarnya menyala satu per satu seiring langkah, Body Battery, atau detak jantung Anda naik, dan saat target tercapai ia mekar dengan cincin percikan kedua. Hitung mundurnya ada di atap, di bawah waktu yang besar dan tegas.

[[nyar]] menaruh angka besar yang mudah dibaca di bawah kembang api Malam Tahun Baru di atas kota tua bersalju, dengan hari menuju Tahun Baru, data pilihan Anda, dan bilah target.

[[cards:salva,nyar]]

## Sampanye di tengah malam

[[bubbel]] adalah art deco emas di atas hitam: menara gelas sampanye yang terisi gelas demi gelas dengan langkah Anda, empat data, waktu yang elegan, dan hitung mundur Tahun Baru di samping sebotol minuman bersoda.

## Menara jam pukul dua belas

[[tolv]] adalah tampilan jam analog klasik untuk tengah malam: angka Romawi dengan XII berwarna emas, jarum emas, sub-dial yang menghitung mundur ke Tahun Baru, dan konfeti yang jatuh melintasi tampilan jam dari pukul dua belas kurang sepuluh hingga pukul satu dini hari.

[[cards:bubbel,tolv]]

## Kembang api tangan yang menyala bersama hari Anda

[[bloss]] melengkungkan kembang api tangan di sepanjang tepi yang terbakar habis seiring hari berlalu, di bawah waktu neon yang berpendar, dengan tiga chip untuk hitung mundur, detak jantung, dan langkah Anda.

## Pegang resolusi Anda

[[lofte]] membentangkan seluruh tahun sebagai jam: dua belas kalender bulanan di mana setiap hari Anda mencapai target akan menyala, dengan rentetan Anda dan hari yang tercapai di tengah. Pilih langkah, lantai, atau menit intensitas sebagai resolusi. Sampai tengah malam ia menghitung mundur ke Tahun Baru; pada 1 Januari tahun baru dimulai.

[[cards:bloss,lofte]]

## Setelah tengah malam

Pada Hari Tahun Baru, Salva, Bubbel, Tolv, dan Bloss menampilkan angka tahun yang baru. Jika Anda lebih suka melihat hal lain, tempat hitung mundur bisa diisi data mereka yang lain sepanjang tahun. Dari [[christmas|tampilan jam Natal]], [[gran]], [[tomte]], dan [[snemand]] juga bisa menghitung ke Malam Tahun Baru.

## Cara memasangnya

Buka aplikasi Connect IQ Store di ponsel dengan jam tangan Anda terpilih, cari tampilan jam berdasarkan nama atau buka dari halamannya di sini, lalu pilih Instal. [[install-garmin-watch-face|Cara memasang tampilan jam]] membahas setiap langkah.
""",
    },
    {
        "slug": "chinese-new-year-garmin-watch-face",
        "date": "2026-12-19",
        "title": "Tampilan Jam Imlek untuk Garmin: Hitung Mundur Tahun Baru Imlek 2027 · Glean",
        "h1": "Tampilan jam Imlek untuk Garmin",
        "description": "Hitung mundur di Garmin Anda ke Tahun Baru Imlek pada 6 Februari 2027, Tahun Kambing, di bawah lampion "
                       "merah, dengan angka besar, data Anda, dan bilah target.",
        "text": """
Tahun Baru Imlek 2027 jatuh pada hari Sabtu 6 Februari, hari pertama Tahun Kambing. [[varfest]] menghitung mundur ke sana di Garmin Anda, di bawah lampion merah yang tergantung di atas jalan tua pada malam hari.

[[cards:varfest]]

## Hitung mundur

Lampion kecil dan sisa hari ada di samping waktu. Selama perayaan, dari Hari Tahun Baru hingga Cap Go Meh pada hari kelima belas, lampion tampil sendiri; setelah itu tampilan jam menghitung ke tahun berikutnya, dengan tanggal yang tertanam hingga 2038, jadi siap untuk setiap Festival Musim Semi berikutnya.

## Waktu yang mudah dibaca

Waktu berada di satu baris, selebar yang dimungkinkan layar bulat: jam berwarna putih, menit dalam warna tema Anda, setiap angka diberi garis tepi agar tetap tajam di atas lampion. Tanggal dalam bahasa jam tangan Anda, dengan detik di samping waktu dan baterai di bagian atas.

## Data Anda

- Dua data: hitung mundur, detak jantung, cuaca, langkah, Body Battery, skor tidur, dan lainnya, dari dua puluh sumber
- Bilah target untuk langkah, lantai, menit intensitas, Body Battery, baterai, atau stres
- Empat tema, Gold, Red, Jade, dan Blossom, atau gambar dimatikan untuk tampilan jam hitam yang polos
- 12 atau 24 jam, °C atau °F

## Cara memasangnya

Buka aplikasi Connect IQ Store di ponsel dengan jam tangan Anda terpilih, cari Varfest atau buka dari halamannya di sini, lalu pilih Instal. [[install-garmin-watch-face|Cara memasang tampilan jam]] membahas setiap langkah.

## Tampilan jam perayaan lainnya

[[christmas|Tampilan jam Natal]] menghitung mundur ke Natal, dan [[garmin-new-year-countdown-watch-face|tampilan jam hitung mundur Tahun Baru]] ke tengah malam 31 Desember.
""",
    },
]
