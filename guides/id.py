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
]
