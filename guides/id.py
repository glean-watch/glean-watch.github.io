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
        "title": "Tampilan Jam untuk Garmin Forerunner 265, 965, 570 dan 970 · Glean",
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

Garmin tidak menjual tampilan jam berbayar untuk jam-jam ini, jadi tampilan jam berbayar kami tidak ada di tokonya untuk jam tersebut. Yang gratis ada: [[vila]], [[fjaril]] dan [[lykt]]. Begitu juga edisi uji coba gratis [[siffra]], [[kol]], [[gitter]] dan [[flyg]]: pasang satu dari toko, dan saat dua harinya habis, [[unlock|kode buka kunci]] dari situs ini menyimpannya di jam Anda untuk selamanya.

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
]
