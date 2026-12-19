"""Kata-kata halaman daftar, dalam bahasa Indonesia: build.py's guide() puts
each under its page's grid; the keys and the syntax are as in en.py."""

PAGES = {
    "christmas": """
## Cara memasang pohon Natal di Garmin Anda

Instal [[gran]] dari aplikasi Connect IQ Store di ponsel, lalu pilih di jam tangan: pohon cemara yang 24 lampunya Anda nyalakan dengan langkah Anda, dengan bintang saat target tercapai. [[garmin-christmas-tree-watch-face|Cara memasang pohon Natal di Garmin Anda]] membahasnya langkah demi langkah, dan setelah Natal [[garmin-new-year-countdown-watch-face|tampilan jam hitung mundur Tahun Baru]] mengambil alih.

## Hitung mundur menuju Natal

Sebagian besar tampilan jam ini menghitung hari menuju Natal. [[gran]] menampilkannya di bawah pohon, di samping kado; [[tomte]], [[snemand]], [[julnatt]], dan [[glob]] memberi hitung mundur itu datanya sendiri, kado kecil dan hari yang tersisa. Gran, Tomte, dan Snemand juga bisa menghitung ke Malam Natal atau Malam Tahun Baru, dan di Tomte, Snemand, Julnatt, dan Glob posisi hitung mundur bisa diisi data lain setelah liburan usai.

## Sebuah gambar, dan waktu yang mudah dibaca

[[tomte]] adalah Sinterklas yang tertawa di samping waktu yang besar dan jelas; [[snemand]] sekeluarga manusia salju bersyal merah. [[julnatt]] menaruh angka besar di atas pohon Natal raksasa yang menyala di alun-alun kota bersalju, dan [[glob]] pondok bersalju serta kereta luncur Sinterklas di dalam bola salju. Setiap angka digambar di atas garis tepi gelap, sehingga waktu tetap tajam di atas lampu dan salju.

## Tampilan jam yang terisi saat Anda bergerak

[[gran]] menyalakan 24 bohlam pohonnya satu per satu seiring langkah Anda bertambah, dan bintangnya saat target tercapai. [[kofta]] memakaikan jam tangan sweter Natal Nordik yang pita rusa kutubnya merajut dirinya sendiri, jahitan demi jahitan, saat Anda berjalan.

## Coba dulu

[[glob]] punya edisi uji coba gratis: pasang dari Connect IQ Store dan seluruh tampilan jam berjalan selama dua hari sebelum Anda memutuskan. [[help#install|Halaman bantuan]] menunjukkan cara memasang tampilan jam.
""",

    "big-numbers": """
## Dibuat untuk dibaca dalam sekali lihat

Tampilan jam ini mengutamakan waktu, dalam angka sebesar yang dimungkinkan layar bundar: saat lari, di bawah terik matahari, dari seberang ruangan, atau begitu bangun pagi sebelum memakai kacamata. Bedanya ada pada apa lagi yang ditampilkan.

## Angka terbesar

[[siffra]], [[stor]], dan [[klar]] menumpuk jam di atas menit, sehingga setiap angka bisa dua kali lebih tinggi dari yang dimungkinkan satu baris. [[gitter]] menata tumpukan yang sama dalam grid Swiss. [[rad]] dan [[tavla]] mempertahankan waktu dalam satu baris dengan angka besar, dengan data berhuruf besar di bawahnya.

## Angka besar dan data Anda

[[knut]], [[kol]], dan [[datum]] memadukan waktu yang besar dengan banyak data: detak jantung, langkah, Body Battery, cuaca, dan lainnya. [[ringar]] menambahkan tiga cincin target yang tenang.

## Analog dan jam hari

[[visare]] adalah tampilan jam analog dengan dua belas angka besar dan dua jarum yang tidak mungkin tertukar. [[dag]] menulis nama hari secara lengkap dan apakah sedang pagi, siang, sore, atau malam.

## Di setiap layar

Di layar memory-in-pixel, yang paling mudah dibaca di siang hari, angka gelap di atas latar terang bisa menjadi yang paling jelas: [[klar]] menggambarnya seperti itu di sana, dan [[stor]] punya tema Paper. Di AMOLED angka digambar putih atau berwarna di atas hitam.
""",

    "data": """
## Semua yang Anda cek, dalam satu dial

Tampilan jam data menaruh angka yang Anda lihat sepanjang hari di sekitar waktu: detak jantung, langkah, Body Battery, stres, cuaca serta suhu tertinggi dan terendah hari itu, matahari terbit dan terbenam, kalori, lantai, ketinggian, dan di jam tangan yang lebih baru VO2 max dan skor tidur. Di sebagian besar tampilan jam ini setiap slot bisa Anda pilih, dari hingga dua puluh sumber, atau dibiarkan kosong.

## Berapa banyak data

[[datum]] menampilkan dua belas, [[lage]] empat belas, dan setiap angka di Lage Pro juga memberi tahu apakah itu baik: di depan laju Anda atau tertinggal. [[karta]] menaruh delapan di atas peta topografi gelap, [[logg]] tujuh baris masing-masing dengan bar atau sparkline dua jam, dan [[knut]] enam dengan dua pengukur target dan nomor minggu.

## Terbaca sejauh rentang lengan

[[ruta]] memberi setiap data ubin warna yang tegas, angkanya sebesar yang dimungkinkan ubin, dan [[tavla]] serta [[rad]] menulisnya dengan huruf besar. [[dygn]] menggambar hari Anda sebagai cincin 24 jam yang menyala dari matahari terbit hingga terbenam; [[prognos]] mengubah suhu dua belas jam ke depan menjadi punggung bukit.

## Sentuh data

Di sebagian besar tampilan jam ini, di jam tangan berlayar sentuh, tekan lama data untuk membukanya secara penuh di jam tangan Anda, atau tanggal untuk membuka kalender Anda.
""",

    "instinct": """
## Tampilan jam untuk Instinct hitam-putih

Garmin Instinct 3 Solar dan Instinct E punya layar tersendiri: hitam-putih, dengan jendela bundar kecil di kanan atas. Hanya sedikit tampilan jam yang digambar untuknya. Ini di antaranya, dan masing-masing juga berjalan di jam tangan bundar berwarna.

## Apa yang dilakukan masing-masing

[[kol]] adalah panel data taktis di atas karbon anyaman: waktu yang sangat besar, dua pengukur busur, lima data, dan bar target. [[gitter]] menata jam yang tebal di atas menit dalam grid Swiss enam kolom, dengan tiga data di selnya. [[flyg]] adalah altimeter pesawat, dengan penunjuk lebar serta ketinggian dan tekanan di jendelanya.

## Jendela bundar

Tidak satu pun yang merupakan dial berwarna yang diperkecil: masing-masing digambar ulang untuk layar hitam-putih, dan masing-masing memberi jendela bundar itu tugas. Kol menaruh detak jantung di cincin di dalamnya, Gitter detiknya, dan di Flyg jendela itu menjadi drum ketinggian altimeter. Pilih gelap di atas terang atau terang di atas hitam.

## Coba dulu

Masing-masing punya edisi uji coba gratis di Connect IQ Store: seluruh tampilan jam selama dua hari, di jam tangan Anda sendiri, sebelum Anda membeli.

## Cara mengunduh tampilan jam ke Instinct 3

Buka aplikasi Connect IQ Store di ponsel dengan Instinct Anda terpilih di bagian atas, cari Kol, Gitter, atau Flyg, lalu pilih Instal: masing-masing punya edisi uji coba gratis di samping edisi berbayar. Di jam tangan, tekan dan tahan tombol Menu, pilih Tampilan Jam, lalu pilih tampilan itu. [[garmin-instinct-watch-faces|Tampilan jam untuk Garmin Instinct]] menjelaskan di Instinct mana masing-masing berjalan.
""",

    "halloween": """
## Labu, pemakaman, dan bulan

[[lykt]] mengubah seluruh dial menjadi lentera labu ukiran: waktu adalah seringainya, setiap mata memuat data, dan hidungnya terisi dengan Body Battery Anda. [[pumpa]] adalah kebun labu saat senja yang tujuh lentera labunya menyala satu per satu seiring langkah Anda bertambah. [[dimma]] adalah pemakaman bermandikan cahaya bulan, tempat kabut terangkat seiring Body Battery Anda terisi.

## Pilih malamnya

Lykt hadir dalam lima labu: oranye klasik, labu hantu putih dengan pendar biru dingin, merah bara, hijau racun, dan labu hitam tengah malam. Kebun Pumpa bisa tetap saat senja atau berubah menjadi embun beku, emas panen, malam, atau bulan darah, atau biarkan langit mengikuti matahari. Malam Dimma bisa cerah, bulan darah, jam penyihir, kabut, atau jam biru.

## Semuanya gratis

Ketiganya gratis di Connect IQ Store. Bulan Pumpa dan Dimma menampilkan fase sebenarnya, jadi tetap terlihat pas lama setelah Oktober.
""",

    "digital": """
## Waktu dalam angka, dan hari Anda di sekitarnya

Tampilan jam digital menulis waktu dalam angka dan membangun sisa dial dari data Anda. Ada yang soal membaca dalam sekali lihat, ada yang soal melihat semuanya sekaligus.

## Besar dan jelas

[[rad]] dan [[tavla]] menaruh waktu dalam satu baris dengan angka besar dan data berhuruf besar di bawahnya. [[kol]] adalah panel taktis dengan waktu yang sangat besar, dan juga berjalan di Instinct hitam-putih.

## Banyak data

[[datum]] menampilkan dua belas data, [[lage]] empat belas dengan penilaian apakah masing-masing baik, [[karta]] delapan di atas peta topografi, dan [[knut]] enam dengan pengukur target. [[ruta]] memberi masing-masing ubin warna yang tegas, [[blackline]] menambahkan pita arah kompas, dan [[kurva]] menggambar grafik beberapa jam terakhir detak jantung, Body Battery, stres, dan tekanan udara.

## Hari dan cuaca

[[dygn]] menggambar hari sebagai cincin 24 jam yang menyala dari matahari terbit hingga terbenam, dan [[prognos]] mengubah prakiraan dua belas jam ke depan menjadi lanskap.

## Balapan

[[varv]] adalah layar timing balapan yang sektornya berubah ungu saat target tercapai, dan [[ratt]] bagian tengah setir balap dengan lima belas lampu perpindahan gigi yang menyala seiring langkah Anda.
""",

    "fun": """
## Tampilan jam yang melakukan sesuatu saat Anda bergerak

Tampilan jam yang seru mengubah hari Anda menjadi gambar yang berubah. Berjalanlah, dan sesuatu terjadi: [[raket]] menerbangkan roket dari Bumi ke bulan dan mendaratkannya saat target langkah Anda tercapai, dan sebuah mobil mengitari sirkuit [[bana]] sekali per jam. Di [[klotter]] halaman buku catatan penuh coretan diwarnai seiring target Anda terisi.

## Natal

Sebagian besar tampilan jam Natal ada di sini: Sinterklas di [[tomte]], sekeluarga manusia salju di [[snemand]], bola salju di [[glob]], pohon yang menyala di atas alun-alun kota di [[julnatt]], pohon yang lampunya terisi dengan langkah Anda di [[gran]], dan sweter Natal rajutan di [[kofta]]. Lihat semuanya di [[christmas|halaman Natal]].

## Halloween

[[lykt]] adalah lentera labu ukiran yang setiap lubangnya punya tugas, dan [[pumpa]] kebun labu yang menyala saat Anda berjalan. Keduanya gratis.
""",

    "nature": """
## Lanskap yang mengikuti hari Anda

Di tampilan jam alam, gambarnya adalah data Anda, dan Anda membacanya seperti membaca aslinya. Di [[fjell]] puncaknya masih batu gundul saat sarapan, dan garis salju turun menuruni gunung seiring target langkah Anda terisi. Di [[blom]] delapan belas kuntum bunga sakura menguncup dari ujung ke dalam seiring hari menguras Body Battery Anda, masing-masing menjatuhkan kelopak ke rumput. [[eng]] adalah ladang lavender dan [[lov]] dahan maple di musim gugur, keduanya mengikuti Body Battery Anda, dan [[krans]] adalah karangan dua belas bunga yang mekar satu per satu saat Anda berjalan.

## Langit yang mengikuti matahari

Fjell, Blom, Eng, dan Löv mewarnai langit sesuai jamnya: fajar setelah matahari terbit, biru sepanjang siang, senja sebelum matahari terbenam, dan malam berbintang sesudahnya. Atau pertahankan satu langit sepanjang hari.

## Cahaya

[[gren]], [[ormbunke]], dan [[dyning]] adalah fraktal cahaya: pohon bara, pakis hijau, dan ombak teal, masing-masing di samping kolom rapi berisi waktu, tanggal, dan empat data pilihan Anda. [[norrsken]] menaruh angka besar yang mudah dibaca di atas cahaya utara di atas pegunungan bersalju, digambar di atas garis tepi gelap agar tetap tajam di atas tirai cahaya yang paling terang.
""",

    "analog": """
## Jarum, dan apa yang ada di antaranya

Tampilan jam analog mempertahankan jarum dan menambahkan apa yang diketahui jam pintar. [[atelier]] adalah jam tangan formal klasik dengan dial guilloche sinar matahari, tiga register, dan jendela hari-tanggal, dan [[matare]] panel instrumen dengan tiga pengukur berskala dan berjarum, empat data di sudut, dan jarum bergaris tepi agar terbaca di atas semuanya.

## Mudah dibaca

[[visare]] dibuat untuk dibaca tanpa kacamata: dua belas angka besar bergaya rambu jalan dan dua jarum yang tidak akan tertukar, jarum jam pendek, lebar, dan putih, jarum menit panjang dan berwarna.

## Masing-masing dengan ceritanya

[[parla]] adalah induk mutiara dan rose gold, dengan batu potong di setiap jam dan mutiara yang bergerak menuju target langkah Anda. [[natt]] bergaya gotik, dengan jarum tulang, huruf gotik, dan bulan dalam fase sebenarnya di jendela pukul enam. [[frost]] punya dial es dengan embun beku di tepinya dan kepingan salju yang tumbuh seiring langkah Anda bertambah. [[dack]] digambar sebagai roda balap yang pita bannya terisi dengan langkah Anda, dan [[flyg]] adalah altimeter pesawat, dengan ketinggian dan tekanan di jendelanya, yang juga berjalan di Instinct hitam-putih.
""",

    "simple": """
## Waktu, dan sedikit hal lain

Tampilan jam sederhana menampilkan waktu yang besar dan menyingkirkan yang lain. [[klar]] menumpuk jam yang tebal di atas menit, sehingga angka bisa dua kali lebih tinggi dari yang dimungkinkan satu baris, dengan satu data di setiap sisi dan tidak lebih. Di layar memory-in-pixel tampilannya hitam di atas putih, yang paling mudah dibaca di siang hari; satu pengaturan membaliknya.

[[stor]] membuat setiap angka hampir sepertiga tinggi layar, putih di atas hitam atau gelap di atas tema Paper yang putih, sehingga Anda bisa membacanya dari seberang ruangan sebelum memakai kacamata. Bar tipis di antara baris terisi dengan langkah Anda, jadi kemajuan sama sekali tidak butuh angka.

## Detail yang tenang

[[ringar]] membingkai waktu yang besar dan tenang dengan tiga cincin target, masing-masing berlabel dalam warnanya sendiri agar Anda tahu yang mana. [[gitter]] menata jam yang tebal di atas menit dalam grid Swiss enam kolom, tiga data di selnya, dan juga berjalan di Instinct hitam-putih.
""",

    "geek": """
## Untuk yang terbiasa membaca kode

[[kod]] menampilkan waktu sebagai diff: menit yang baru lewat dihapus di baris merah, menit sekarang ditambahkan di baris hijau, dan data Anda sebagai baris berpoin yang berubah hijau saat targetnya tercapai. [[tanke]] adalah terminal yang selalu berpikir: spinner berputar di samping kata kerja baru setiap menit, dan target Anda tergantung di bawahnya sebagai daftar tugas yang mencentang dirinya sendiri.

## Data, gaya terminal

[[logg]] menulis tujuh baris data di bawah waktu dengan huruf monospace, masing-masing dengan bar sepuluh sel menuju targetnya atau dua jam terakhir sebagai sparkline, di atas prompt dengan kursor yang diam. Kursornya tidak berkedip, begitu pula kursor Tanke: kedipan akan membangunkan jam tangan setiap detik.

## HUD sebuah game

[[stad]] adalah HUD game open world di atas peta kota rekaan: lima bintang untuk stres Anda, langkah Anda sebagai uang tunai, bar nyawa dan armor untuk Body Battery dan baterai, dan panah pemain yang menunjuk ke menit.
""",

    "stylish": """
## Tampilan jam untuk dikenakan

Tampilan jam stylish sama-sama soal rupa dial dan apa yang ditampilkannya. [[glimt]] menyapa Anda, dari selamat pagi hingga selamat tidur sesuai jamnya, dalam gradien dari biru lewat ungu ke merah mawar, dengan langkah Anda mengisi busur berwarna sama di sepanjang tepi dan empat data dalam chip bersudut bulat.

[[horisont]] memunculkan planet gelap melintasi dial. Cakrawalanya adalah garis cahaya tipis yang makin terang dari kiri seiring langkah Anda bertambah, dengan suar di tepi depannya seperti matahari terbit yang dilihat dari orbit, di bawah waktu dalam huruf yang lebar dan tebal.

[[stjarna]] menggambar rasi zodiak Anda dari bintang sungguhan, masing-masing di posisi dan kecerahan aslinya. Bintang-bintang itu adalah Body Battery Anda dan meredup satu per satu seiring hari menguraskannya, dan di samping tanggal bulan menampilkan fase sebenarnya.

## Gratis

[[vila]] adalah layar yang ditampilkan e-reader saat beristirahat: waktu serif yang besar di atas jam pasir ukiran yang pasirnya turun saat Anda berjalan. Gratis di Connect IQ Store.
""",

    "fantasy": """
## Cerita di pergelangan tangan Anda

Tampilan jam fantasi menceritakan kisah kecil sepanjang hari Anda. Di [[vik]], teluk di utara saat senja di bawah dahan pohon dunia, kapal panjang berlayar bergaris berangkat dari pantai barat di pagi hari dan mendayung melintasi air seiring langkah Anda bertambah, lalu berlabuh saat target Anda tercapai.

[[skold]] adalah perisai Viking bundar dari papan kayu ek dan bingkai besi. 24 rune elder futhark terukir di sepanjang tepinya, dan rune itu berpendar seperti bara satu per satu seiring langkah Anda mengisi target, sampai seluruh bingkai menyala. Pilih kayu ek polos, atau cat darah, gagak, embun beku, atau lumut.

[[dimma]] adalah pemakaman di atas bukit pada malam hari, tempat selapis kabut menutupi setiap batu nisan saat energi Anda terkuras dan terangkat seiring Body Battery Anda pulih. Bulannya menampilkan fase sebenarnya. Dimma gratis.
""",

    "retro": """
## Teknologi lama, jam tangan baru

[[artefact]] adalah instrumen vintage dalam wadah hasil mesin: empat tabung Nixie dengan katode yang tidak menyala terlihat di belakang setiap angka, titik dua neon yang berdenyut setiap detik, meter VU yang jarumnya melacak target langkah Anda, dan lampu neon untuk ponsel, pesan, alarm, dan jangan ganggu. Pilih lima warna tabung dan tiga lapisan wadah.

[[kust]] menaruh waktu dalam tabung neon yang berpendar di atas pantai saat senja, pohon palem di kedua sisi, dan mataharinya tenggelam ke laut seiring langkah Anda mengisi target.

[[hoppa]] adalah satu level game pixel art: kucing oranye berselendang merah berlari menuju bendera saat Anda berjalan, mengumpulkan koin, dan lima hati di atasnya adalah Body Battery Anda. Capai target Anda dan benderanya naik. Angkanya disusun blok demi blok untuk setiap layar, sehingga tetap tajam sempurna.
""",

    "utility": """
## Tampilan jam yang mengerjakan satu tugas dengan baik

[[siffra]] membuat waktu sebesar yang muat di layar bundar, jam di atas menit, dengan pengukur di tiap sisi dan dua data, dan berubah menjadi merah malam setelah matahari terbenam agar nyaman di mata dalam gelap. Ada edisi uji coba gratisnya.

[[dag]] adalah jam hari. Ia menulis nama hari secara lengkap dengan huruf besar, dan di bawahnya apakah sedang pagi, siang, sore, atau malam, dengan waktu dan tanggal beserta tahunnya. Untuk siapa pun yang sering lupa hari, dan bagian hari ditulis dalam sepuluh bahasa.

[[vecka]] menampilkan minggu Anda sebagai tujuh batang, satu per hari, mulai dari hari pertama minggu sesuai pengaturan jam tangan Anda. Hari yang mencapai target menyala, dan hari yang belum tiba menampilkan minggu lalu sebagai garis tepi, jadi selalu ada yang bisa dikalahkan. Di bawahnya, total minggu ini, rata-rata harian, dan berapa hari yang mencapai target.
""",

    "paid": """
## Dibeli sekali

Tampilan jam Glean berbayar adalah pembelian sekali di Connect IQ Store, lewat Garmin: tanpa langganan, dan setiap pembaruan tampilan jam setelahnya sudah termasuk. Toko menampilkan harga sebelum Anda membeli, dan tampilan jam dipasang seperti yang lain dari aplikasi Connect IQ di ponsel Anda atau dari toko di jam tangan Anda.

## Apa yang dibawa tampilan jam berbayar

Sebagian besar tampilan jam berbayar memungkinkan Anda memilih setiap data dari hingga dua puluh sumber, dari detak jantung dan Body Battery hingga cuaca, VO2 max, dan skor tidur. Tersedia beberapa tema, mengikuti jam 12 atau 24 jam di jam tangan Anda atau bisa Anda atur sendiri, dan tanggal ditulis dalam bahasa jam tangan Anda sendiri. Di jam tangan berlayar sentuh, tekan lama data untuk membukanya secara penuh.

## Coba sebelum membeli

Beberapa tampilan jam berbayar juga punya edisi uji coba gratis: seluruh tampilan jam selama dua hari, di jam tangan Anda sendiri. Lihat semuanya di [[trial|halaman Uji coba gratis]].
""",

    "trial": """
## Cara kerja uji coba gratis

Setiap tampilan jam ini punya listing kedua di Connect IQ Store, yaitu edisi uji coba gratisnya. Pasang dan seluruh tampilan jam berjalan di jam tangan Anda sendiri selama dua hari, termasuk semua pengaturannya, sehingga Anda bisa melihat bagaimana tampilannya terbaca di layar dan dalam cahaya Anda sebelum membayar.

## Setelah uji coba

Saat dua hari itu berakhir, tampilan jam menampilkan dial terkunci tanpa waktu, hanya kode QR ke halaman pembuka kunci dan ID jam tangannya. Untuk mempertahankannya, beli tampilan jam di Connect IQ Store, atau beli [[unlock|kode buka kunci]] di situs ini dan ketik di pengaturan edisi uji coba di aplikasi Garmin Connect: sejak itu tampilan jam berjalan selamanya, tanpa perlu dipasang ulang.

## Jika toko tidak bisa menerima pembayaran Anda

Garmin tidak menjual aplikasi berbayar di setiap negara. Kode buka kunci dibayar lewat situs ini, sehingga edisi uji coba menjadi tampilan jam penuh di mana pun Anda berada. Satu kode dibuat untuk satu jam tangan, dari ID jam tangan yang ditampilkan tampilan jam.
""",
}
