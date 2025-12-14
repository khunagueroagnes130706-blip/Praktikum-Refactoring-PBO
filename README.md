Nama: Muhammad Habibullah
NIM: 2411102441027
Kelas: B

HASIL ANALISIS:
**A. Pelanggaran OCP (Open-Closed Principle) dan DIP (Dependency Inversion Principle)**
OCP adalah prinsip terbuka/tertutup, simpelnya: kelas, modul, ataupun fungsi harus terbuka untuk diperluas dan tertutup untuk dimodifikasi. Kita harus bisa menambahkan fungsionalitas baru tanpa mengubah kode yang sudah ada dan sudah teruji.

Sedangkan DIP merupakan prinsip yang tidak memperbolehkan sebuah modul yang memiliki tingkatan tinggi untuk bergantung kepada yang lebih rendah. Daripada membuatnya seperti itu, lebih baik modul tingkat tinggi dibuat bergantung pada sebuah Abstraksi (Interface), lalu modul yang dibawahnya harus mengimplementasikan interface yang sama.

Pelanggarannya masih sama berada pada modul "models", yang dimana metode pembayaran menggunakan percabangan if-else dan bahkan kelas "OrderManager" masih bergantung pada logika pembayaran yang ada dibawahnya. Oleh karena itu, jika kita ingin menambahkan metode pembayaran yang baru. Maka kita harus memodifikasi ulang kelas tersebut, yang dimana itu sangat merepotkan karena harus menambahkan detail ulang terkait metode pembayarannya. Belum lagi fungsi lainnya dapat ikut terganggu dan bermasalah.

Solusinya kita harus membuat kelas baru yang menggunakan Abstraksi (Interface). Setelah itu definisikan hal yang harus dilakukan kelas tersebut (yang berfungsi sebagai metode pembayaran). Terakhir, perluas atau tambahkan berbagai macam metode pembayaran yang diinginkan (contoh: Gopay, DANA, OVO, dsb).

**B. Pelanggaran SRP (Single Responsibility Principle)**
Pelanggaran SRP merupakan pelanggaran yang dimana sebuah kelas atau modul, menanggung banyak macam tugas. SRP itu harus melakukan 1 tugas secara spesifik agar di masa depan program bisa bertahan lebih lama dan tidak error duluan.

Misal pada modul "models" yang merupakan modul berisikan kode yang belum di refactor, terdapat kelas "OrderManager" yang mengemban 3 tugas atau 3 fungsi sebagai:
1. Metode Pembayaran
2. Notifikasi
3. Checkout

Alangkah baiknya jika kita memisahkannya menjadi 3 kelas dalam sebuah modul baru khusus; "services". Dengan begitu program tidak akan kewalahan dan dapat bertahan lama untuk menjalankan tugasnya masing-masing.