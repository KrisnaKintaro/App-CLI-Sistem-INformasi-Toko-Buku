import datetime
def garis():
    print('+','='*40,'+')

class sistem:
    def __init__(self):
        self.dbPelanggan = []
        self.dbBuku = []
        self.dbPembelian = []
        self.keranjang = []
        self.idKeranjang = 0
                
    def loginPelanggan(self):
        garis()
        namaLogin = str(input('MASUKKAN NAMA UNTUK LOGIN : '))
        userDitemukan = False
        def tampilDataKeranjang():
            garis()
            print('LIST KERANJANG')
            garis()
            for i,data in enumerate(self.keranjang):
                if namaLogin == data['namaPelanggan']:
                    print(f'{i + 1}. {'ID KERANJANG':<25} : {data['idKeranjang']}')
                    print(f'   {'ID BUKU':<25} : {data['idBuku']}')
                    print(f'   {'JUDUL BUKU':<25} : {data['judulBuku']}')
                    print(f'   {'PENERBIT BUKU':<25} : {data['penerbitBuku']}')
                    print(f'   {'HARGA BUKU':<25} : Rp. {data['hargaBuku']:,.0f}')
                    print(f'   {'JUMLAH BUKU YG DIBELI':<25} : {data['jumlahBeliBuku']}')
                    print(f'   {'SUB TOTAL':<25} : Rp. {data['subTotal']:,.0f}\n')
                        
        for data in self.dbPelanggan:
            if data['namaPelanggan'] == namaLogin :
                userDitemukan = True
                if data['statusBlokir'] == 0:
                    while True:
                        garis()
                        print(f'SELAMAT DATANG "{data['namaPelanggan']}"')
                        print('LANJUTKAN PROSES SELANJUTNYA')
                        garis()
                        print('1. TAMPILKAN SEMUA DATA BUKU')
                        print('2. BELI BUKU')
                        print('3. LOG OUT')
                        try:
                            pilihan = int(input('MASUKKAN PILIHAN : '))
                        except ValueError:
                            garis()
                            print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                            continue
                        if pilihan == 1:
                            garis()
                            self.tampilkanDataBuku()
                            garis()
                        elif pilihan == 2:
                            if self.dbBuku:
                                while True:
                                    garis()
                                    print('OPSI : ')
                                    print('1. PILIH BUKU')
                                    print('2. LIHAT KERANJANG')
                                    print('3. BAYAR')
                                    print('4. KEMBALI')
                                    try:
                                        opsiBeli = int(input('MASUKKAN PILIHAN : '))
                                    except ValueError:
                                        garis()
                                        print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                                        continue
                                    
                                    if opsiBeli == 1:
                                        while True:
                                            garis()
                                            self.tampilkanDataBuku()
                                            garis()
                                            print('KETIKAN "SELESAI" JIKA SELESAI MEMILIH')
                                            pilihanIdBuku = input('MASUKKAN ID BUKU : ')
                                            if pilihanIdBuku.lower() == 'selesai':
                                                break
                                            
                                            ditemukan = False
                                            for dataBuku in self.dbBuku:
                                                if pilihanIdBuku == str(dataBuku['idBuku']):
                                                    ditemukan = True
                                                    if dataBuku['stokBuku'] == 0:
                                                        garis()
                                                        print(f'STOK UNTUK BUKU "{dataBuku["judulBuku"]}" TELAH HABIS')
                                                        break
                                                    while True:
                                                        try:
                                                            jumlahBeli = int(input('INPUTKAN JUMLAH YANG MAU DIBELI : '))
                                                            if jumlahBeli > dataBuku['stokBuku']:
                                                                garis()
                                                                print(f'JUMLAH STOK TIDAK CUKUP,STOK YANG TERSEDIA : "{dataBuku['stokBuku']}"')
                                                            else:    
                                                                break
                                                        except ValueError:
                                                            garis()
                                                            print('MASUKKAN ANGKA BUKAN HURUF!')
                                                            
                                                    dataBuku['stokBuku'] -= jumlahBeli
                                                    subTotal = dataBuku['hargaBuku'] * jumlahBeli
                                                        
                                                    dataKeranjang = {
                                                        'idKeranjang' : self.idKeranjang,
                                                        'namaPelanggan' : namaLogin,
                                                        'idBuku' : dataBuku['idBuku'],
                                                        'judulBuku' : dataBuku['judulBuku'],
                                                        'penerbitBuku' : dataBuku['penerbitBuku'],
                                                        'hargaBuku' : dataBuku['hargaBuku'],
                                                        'jumlahBeliBuku' : jumlahBeli,
                                                        'subTotal' : subTotal,
                                                    }
                                                    self.keranjang.append(dataKeranjang)
                                                    self.idKeranjang += 1
                                            
                                            if not ditemukan:
                                                garis()
                                                print('BUKU TIDAK DITEMUKKAN')
                                    
                                    elif opsiBeli == 2:
                                        if not self.keranjang:
                                            garis()
                                            print('KERANJANG MASIH KOSONG')
                                        else:
                                            for data in self.keranjang:
                                                if namaLogin == data['namaPelanggan']:
                                                    tampilDataKeranjang()
                                                    total = 0
                                                    for hitungTotal in self.keranjang:
                                                        if namaLogin == hitungTotal['namaPelanggan']:
                                                            total += hitungTotal['subTotal']
                                                    print(f"TOTAL YANG HARUS DIBAYAR : Rp. {total:,.0f}")
                                                    garis()
                                                    while True:
                                                        try:
                                                            print('KETIKAN "SELESAI" JIKA INGIN MENGAKHIRI')
                                                            hapusKeranjang = input("MASUKKAN ID KERANJANG YANG INGIN DIHAPUS : ")
                                                            
                                                            if hapusKeranjang.lower() == "selesai":
                                                                break
                                                            
                                                            hapusKeranjang = int(hapusKeranjang)
                                                            for data in self.keranjang:
                                                                if hapusKeranjang == data['idKeranjang']:
                                                                    for dataBuku in self.dbBuku:
                                                                        if data['idBuku'] == dataBuku['idBuku']:
                                                                            dataBuku['stokBuku'] += data['jumlahBeliBuku']
                                                                    self.keranjang.remove(data)
                                                                    print(f'KERANJANG "{data['idKeranjang']}" TELAH DIHAPUS')
                                                                    break
                                                                else:
                                                                    print(f'ID KERANJANG "{hapusKeranjang}" TIDAK DITEMUKAN')
                                                        except ValueError:
                                                            garis()
                                                            print('MASUKKAN ANGKA BUKAN HURUF!')
                                                if not namaLogin == data['namaPelanggan']:
                                                    garis()
                                                    print('KERANJANGMU MASIH KOSONG')
                                    elif opsiBeli == 3:
                                        if not self.keranjang:
                                            garis()
                                            print('KERANJANG MASIH KOSONG')
                                        else:
                                            for dataPelanggan in self.keranjang:
                                                if namaLogin == dataPelanggan['namaPelanggan']:
                                                    tampilDataKeranjang()
                                                    total = 0
                                                    for hitungTotal in self.keranjang:
                                                        if namaLogin == hitungTotal['namaPelanggan']:
                                                            total += hitungTotal['subTotal']
                                                    
                                                    if total > 0:
                                                        for cekMember in self.dbPelanggan:
                                                            if namaLogin == cekMember['namaPelanggan']:
                                                                if cekMember['statusMember'] == 'ya':
                                                                    nilaiDiskon = total * 0.10
                                                                    diskon = total - nilaiDiskon
                                                                    print(f'ANDA ADALAH MEMBER, MENDAPATKAN DISKON 10% SENILAI Rp. {nilaiDiskon:,.0f}')
                                                                    total = diskon
                                                            break
                                                        
                                                        print(f"TOTAL YANG HARUS DIBAYAR : Rp. {total:,.0f}")
                                                        garis()
                                                        while True:
                                                            try:
                                                                print('KETIK " BATAL " UNTUK MEMBATALKAN PEMBAYARAN')
                                                                bayarTotal = input('MASUKKAN UANG Rp. ')
                                                                
                                                                if bayarTotal.lower() == 'batal':
                                                                    print('PEMBAYARAN DIBATALKAN')
                                                                    break
                                                                
                                                                bayarTotal = int(bayarTotal)
                                                                if bayarTotal > total:            
                                                                    kembali = bayarTotal - total
                                                                    
                                                                    riwayatPembayaran = {
                                                                        'idPembelian': datetime.datetime.now().strftime("%Y%m%d%H%M%S"),
                                                                        'keranjang': self.keranjang.copy(),
                                                                        'total': total,
                                                                        'bayar': bayarTotal,
                                                                        'kembali': kembali,
                                                                    }
                                                                    self.dbPembelian.append(riwayatPembayaran)
                                                                    self.keranjang.remove(dataPelanggan)
                                                                    
                                                                    garis()
                                                                    print('PEMBAYARAN BERHASIL')
                                                                    if kembali > 0:
                                                                        print(f'KEMBALIAN ANDA : Rp. {kembali:,.0f}')
                                                                    break
                                                                elif bayarTotal == total:
                                                                    riwayatPembayaran = {
                                                                        'idPembelian': datetime.datetime.now().strftime("%Y%m%d%H%M%S"),
                                                                        'keranjang': self.keranjang.copy(),
                                                                        'total': total,
                                                                        'bayar': bayarTotal,
                                                                        'kembali': 0,
                                                                    }
                                                                    self.dbPembelian.append(riwayatPembayaran)
                                                                    self.keranjang.remove(dataPelanggan)
                                                                    
                                                                    garis()
                                                                    print('PEMBAYARAN BERHASIL')
                                                                elif bayarTotal < total:
                                                                    garis()
                                                                    print('BAYAR SESUAI TOTAL ATAU LEBIH!')
                                                                    garis()
                                                            except ValueError:
                                                                print('INPUTKAN ANGKA BUKAN HURUF')
                                                if not namaLogin == dataPelanggan['namaPelanggan']:
                                                    garis()
                                                    print('KERANJANGMU MASIH KOSONG')
                                    elif opsiBeli == 4:
                                        break
                            else:
                                garis()
                                print('TIDAK ADA DATA BUKU DI DATABASE BUKU')
                        elif pilihan == 3:
                            print('TERIMAKASIH TELAH MENGGUNAKAN APLIKASI INI')
                            break
                else:
                    garis()
                    print(f'DATA DENGAN NAMA "{namaLogin}" TELAH DIBLOKIR')
                    
        if not userDitemukan:    
            garis()
            print(f'Data dengan nama "{namaLogin}" tidak ada')
            print('Silahkan melakukan Registrasi terlebih dahulu')
            
    
    def registerPelanggan(self):
        garis()
        while True:
            
            namaPelanggan = str(input(f'{'INPUTKAN NAMA PELANGGAN':<30} : '))
            if namaPelanggan == "":
                garis()
                print('INPUTAN TIDAK BOLEH KOSONG!')
                continue
            
            if any(namaPelanggan == data['namaPelanggan'] for data in self.dbPelanggan):
                garis()
                print(f'PELANGGAN DENGAN DATA "{namaPelanggan}" TELAH TERDAFTAR')
                continue
            break
        print('*KEUNTUNGAN MEMBER :')
        print(' MENDAPATKAN DISKON 10% UNTUK TOTAL PEMBELIAN')
        print('*INPUT YA / TIDAK')
        statusMember = str(input(f'{'INPUTKAN STATUS MEMBER':<30} : ')).lower()
        if statusMember not in ['ya','tidak'] :
            garis()
            print('INPUTAN BUKAN YA / TIDAK')
            statusMember = str(input(f'{'INPUTKAN STATUS MEMBER':<30} : ')).lower()
        statusBlokir = 0
        dataPelanggan = {
            'namaPelanggan' : namaPelanggan,
            'statusMember' : statusMember,
            'statusBlokir' : statusBlokir 
        }
        self.dbPelanggan.append(dataPelanggan)
        garis()
        print(f'Hi "{namaPelanggan}",Data anda berhasil terdaftar dengan status Member "{statusMember}"')

    def dataPelanggan(self):
        garis()
        if not self.dbPelanggan:
            print('BELUM ADA DATA PELANGGAN SAMA SEKALI')
        else:
            for no,data in enumerate(self.dbPelanggan):
                print(f'{no + 1}. {'NAMA'} : {data['namaPelanggan']}')
                print(f'   {'STATUS MEMBER':>15} : {data['statusMember']}')
                print(f'   {'STATUS BLOKIR':>15} : {data['statusBlokir']}\n')
            
    def dataPelangganTerblokir(self):
        garis()
        if not self.dbPelanggan:
            print('BELUM ADA DATA PELANGGAN SAMA SEKALI')
        else:
            adaPelangganTerblokir = False
            for no,data in enumerate(self.dbPelanggan):
                if data['statusBlokir'] != 0:
                    print(f'{no + 1}. Nama = {data['namaPelanggan']}, statusMember = {data['statusMember']}, statusBlokir =  {data['statusBlokir']}')
                    adaPelangganTerblokir = True
                
            if not adaPelangganTerblokir:
                print('TIDAK ADA DATA PELANGGAN YANG TERBLOKIR')
            
    def blokirPelanggan(self):
        garis()
        cariNama = str(input('MASUKKAN NAMA YANG INGIN DIBLOKIR : '))
        ditemukan = False
        for i,data in enumerate(self.dbPelanggan):
            if cariNama == data['namaPelanggan']:
                ditemukan = True
                if data['statusBlokir'] == 0:
                    while True:
                        print(f'INGIN MEMBLOKIR "{data['namaPelanggan']}" ?')
                        print('1. Ya')
                        print('2. Tidak')
                        try:
                            opsiBan = int(input('MASUKKAN PILIHAN  : '))
                        except ValueError:
                            print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                            continue
                        if opsiBan == 1:
                            self.dbPelanggan[i]['statusBlokir'] = 1
                            print(f'PELANGGAN DENGAN NAMA "{data['namaPelanggan']}" BERHASIL DI BLOKIR')
                            break
                        elif opsiBan == 2:
                            print(f'PELANGGAN DENGAN NAMA "{data['namaPelanggan']}" TIDAK JADI DI BLOKIR')
                            break
                        else:
                            print('PILIHAN TIDAK VALID')
                            continue
                else:
                    print(f'DATA PELANGGAN DENGAN NAMA "{data['namaPelanggan']}" TELAH DIBLOKIR')
        if not ditemukan:
            garis()
            print(f'DATA PELANGGAN DENGAN NAMA "{cariNama}" TIDAK DITEMUKKAN')
            
    def unblokirPelanggan(self):
        garis()
        cariNama = str(input('MASUKKAN NAMA YANG INGIN DI UNBLOKIR : '))
        ditemukan = False
        for i,data in enumerate(self.dbPelanggan):
            if cariNama == data['namaPelanggan']:
                ditemukan = True
                if data['statusBlokir'] == 1:
                    while True:
                        print(f'INGIN MEN UNBLOKIR "{data['namaPelanggan']}" ?')
                        print('1. Ya')
                        print('2. Tidak')
                        try:
                            opsiUnban = int(input('MASUKKAN PILIHAN  : '))
                        except ValueError:
                            print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                            continue
                        if opsiUnban == 1:
                            self.dbPelanggan[i]['statusBlokir'] = 0
                            print(f'PELANGGAN DENGAN NAMA "{data['namaPelanggan']}" BERHASIL DI UNBLOKIR')
                            break
                        elif opsiUnban == 2:
                            print(f'PELANGGAN DENGAN NAMA "{data['namaPelanggan']}" TIDAK JADI DI UNBLOKIR')
                            break
                        else:
                            print('PILIHAN TIDAK VALID')
                            continue
                else:
                    print(f'DATA PELANGGAN "{data['namaPelanggan']}" TIDAK TERBLOKIR')
                    
        if not ditemukan:
            garis()
            print(f'DATA PELANGGAN DENGAN NAMA "{cariNama}" TIDAK DITEMUKKAN')
    
    def updateStatusMember(self):
        garis()
        cariNama = str(input('MASUKKAN NAMA YANG INGIN DIRUBAH : '))
        ditemukan = False
        for i,data in enumerate(self.dbPelanggan):
            if cariNama == data['namaPelanggan']:
                ditemukan = True
                print(f'STATUS MEMBER PELANGGAN "{data['namaPelanggan']}" ADALAH "{data['statusMember']}"')
                if data['statusMember'] == 'ya':
                    print('UBAH STATUS KE NON-MEMBER?')
                    while True:
                        print('1. Ya')
                        print('2. Tidak')
                        try:
                            pilihan = int(input('MASUKKAN PILIHAN : '))
                        except ValueError:
                            print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                            continue
                        if pilihan == 1:
                            self.dbPelanggan[i]['statusMember'] = 'ya'
                            print(f'STATUS MEMBER "{data['namaPelanggan']}" TELAH DIRUBAH MENJADI "{data['statusMember']}"')
                            break
                        elif pilihan == 2:
                            print(f'STATUS MEMBER "{data['namaPelanggan']}" TIDAK JADI DIRUBAH')
                            break
                elif data['statusMember'] == 'tidak':
                    print('UBAH STATUS KE MEMBER?')
                    while True:
                        print('1. Ya')
                        print('2. Tidak')
                        try:
                            pilihan = int(input('MASUKKAN PILIHAN : '))
                        except ValueError:
                            print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                            continue
                        if pilihan == 1:
                            self.dbPelanggan[i]['statusMember'] = 'tidak'
                            print(f'STATUS MEMBER "{data['namaPelanggan']}" TELAH DIRUBAH MENJADI "{data['statusMember']}"')
                            break
                        elif pilihan == 2:
                            print(f'STATUS MEMBER "{data['namaPelanggan']}" TIDAK JADI DIRUBAH')
                            break
        if not ditemukan:
            garis()
            print(f'DATA PELANGGAN DENGAN NAMA "{cariNama}" TIDAK DITEMUKKAN')
            
    def inputDataBuku(self):
        garis()
        while True:
            print("*KETIKKAN 'SELESAI' JIKA INGIN MENGAKHIRI")
            while True:
                while True:
                    idBuku = input(f'{"MASUKKAN ID BUKU":<25} : ')
                    if idBuku == "":
                        garis()
                        print('INPUTAN TIDAK BOLEH KOSONG!')
                        continue
                    break
                if idBuku.lower() == 'selesai':
                    return
                if any(idBuku == buku['idBuku'] for buku in self.dbBuku):
                    garis()
                    print('ID TERSEBUT TELAH TERDAFTAR')
                    continue
                break
            
            while True:
                while True:
                    judulBuku = input(f'{"MASUKKAN JUDUL BUKU":<25} : ')
                    if judulBuku == "":
                        garis()
                        print('INPUTAN TIDAK BOLEH KOSONG!')
                        continue
                    break
                if any(judulBuku == buku['judulBuku'] for buku in self.dbBuku):
                    garis()
                    print('JUDUL TERSEBUT TELAH TERDAFTAR')
                    continue
                break
            while True:
                penerbitBuku = input(f'{"MASUKKAN PENERBIT BUKU":<25} : ')
                if penerbitBuku == "":
                        garis()
                        print('INPUTAN TIDAK BOLEH KOSONG!')
                        continue
                break
            while True:
                try:
                    stokBuku = int(input(f'{"MASUKKAN STOK BUKU":<25} : '))
                    break
                except ValueError:
                    print("MASUKKAN ANGKA BUKAN HURUF!")
                    continue
                
            while True:
                try:
                    hargaBuku = int(input(f'{"MASUKKAN HARGA BUKU":<25} : Rp. '))
                    break
                except ValueError:
                    print("MASUKKAN ANGKA BUKAN HURUF!")
                    continue
                
            buku = {
                'idBuku': idBuku,
                'judulBuku': judulBuku,
                'penerbitBuku': penerbitBuku,
                'stokBuku': stokBuku,
                'hargaBuku': hargaBuku,
            }
            self.dbBuku.append(buku)

    def tampilkanDataBuku(self):
        garis()
        adaData = False
        if self.dbBuku:
            adaData = True
            for i,data in enumerate(self.dbBuku):
                print(f'{i + 1}. {'ID BUKU':<15} : {data['idBuku']}')
                print(f'   {'JUDUL BUKU':<15} : {data['judulBuku']}')
                print(f'   {'PENERBIT BUKU':<15} : {data['penerbitBuku']}')
                print(f'   {'STOK BUKU':<15} : {data['stokBuku']}')
                print(f'   {'HARGA BUKU':<15} : Rp. {data['hargaBuku']:,.0f}\n')
        
        if not adaData:
            print("BELUM ADA DATA BUKU")
            
    def updateDataBuku(self):
        if self.dbBuku:
            self.tampilkanDataBuku()
            garis()
            while True:
                while True:
                    try:
                        print('KETIK "BATAL" JIKA TIDAK INGIN MENGUPDATE BUKU')
                        cariDataBuku = input('MASUKKAN ID BUKU YANG INGIN DI UPDATE : ')
                        break
                    except ValueError:
                        print("MASUKKAN ANGKA BUKAN HURUF!")
                        continue 
                if cariDataBuku.lower() == 'batal':
                    break
                    
                ditemukkan = False
                for i, data in enumerate(self.dbBuku):
                    if cariDataBuku == data['idBuku']:  
                        ditemukkan = True
                        garis()
                        while True:
                            print(f"{'ID BUKU':<15} : {data['idBuku']}")
                            print(f"{'JUDUL BUKU':<15} : {data['judulBuku']}")
                            print(f"{'PENERBIT BUKU':<15} : {data['penerbitBuku']}")
                            print(f"{'STOK BUKU':<15} : {data['stokBuku']}")
                            print(f"{'HARGA BUKU':<15} : Rp. {data['hargaBuku']:,.0f}")
                            garis()
                            print("PILIH APA YANG INGIN DI EDIT :")
                            print("1. ID BUKU")
                            print("2. JUDUL BUKU")
                            print("3. PENERBIT BUKU")
                            print("4. STOK BUKU")
                            print("5. HARGA BUKU")
                            print("6. BATAL EDIT")
                            try:
                                opsiUpdate = int(input('MASUKKAN OPSI : '))
                            except ValueError:
                                print('INPUTKAN ANGKA BUKAN HURUF!')
                                continue  
                            garis()
                            if opsiUpdate == 1:
                                while True:
                                    print('KETIK "BATAL" UNTUK MEMBATALKAN UPDATE ID BUKU')
                                    idBukuBaru = input("INPUTKAN ID BUKU BARU : ")
                                    if idBukuBaru.lower() == 'batal':
                                        print("UPDATE ID BUKU DIBATALKAN")
                                        break  
                                    
                                    if any(idBukuBaru == buku['idBuku'] for buku in self.dbBuku):
                                        print("ID BUKU SUDAH ADA, MASUKKAN ID LAIN.")
                                        continue
                                    else:            
                                        data['idBuku'] = idBukuBaru 
                                        print(f"ID BUKU TELAH DI UPDATE MENJADI {data['idBuku']}")
                                        break
                            elif opsiUpdate == 2:
                                while True:
                                    print('KETIK "BATAL" UNTUK MEMBATALKAN UPDATE JUDUL BUKU')
                                    judulBukuBaru = input('MASUKKAN JUDUL BUKU BARU : ')
                                    if judulBukuBaru.lower() == 'batal':
                                        print("UPDATE JUDUL BUKU DIBATALKAN")
                                        break
                                    
                                    if any(judulBukuBaru == buku['judulBuku'] for buku in self.dbBuku):
                                        print("JUDUL BUKU SUDAH ADA, MASUKKAN JUDUL LAIN.")
                                        continue
                                    else:
                                        data['judulBuku'] = judulBukuBaru
                                        print(f"JUDUL BUKU TELAH DI UPDATE MENJADI {data['judulBuku']}")
                                        break
                            elif opsiUpdate == 3:
                                while True:
                                    print('KETIK "BATAL" UNTUK MEMBATALKAN UPDATE PENERBIT BUKU')
                                    penerbitBukuBaru = input('MASUKKAN PENERBIT BUKU BARU : ')
                                    if penerbitBukuBaru.lower() == 'batal':
                                        print("UPDATE PENERBIT BUKU DIBATALKAN")
                                        break
                                    data['penerbitBuku'] = penerbitBukuBaru
                                    print(f"PENERBIT BUKU TELAH DI UPDATE MENJADI {data['penerbitBuku']}")
                                    break
                            elif opsiUpdate == 4:
                                while True:
                                    print('KETIK "BATAL" UNTUK MEMBATALKAN UPDATE STOK BUKU')
                                    stokBukuBaru = input('MASUKKAN JUMLAH STOK BUKU YANG BARU : ')
                                    if stokBukuBaru.lower() == 'batal':
                                        print("UPDATE STOK BUKU DIBATALKAN")
                                        break
                                    try:
                                        stokBukuBaru = int(stokBukuBaru)
                                    except ValueError:
                                        garis()
                                        print('INPUTKAN ANGKA BUKAN HURUF!')
                                        continue
                                    
                                    data['stokBuku'] = stokBukuBaru
                                    print(f"STOK BUKU TELAH DI UPDATE MENJADI {data['stokBuku']}")
                                    break
                            elif opsiUpdate == 5:
                                while True:
                                    print('KETIK "BATAL" UNTUK MEMBATALKAN UPDATE HARGA BUKU')
                                    hargaBukuBaru = input('MASUKKAN JUMLAH HARGA BUKU YANG BARU : Rp. ')
                                    if hargaBukuBaru.lower() == 'batal':
                                        print("UPDATE HARGA BUKU DIBATALKAN")
                                        break
                                    try:
                                        hargaBukuBaru = int(hargaBukuBaru)
                                    except ValueError:
                                        garis()
                                        print('INPUTKAN ANGKA BUKAN HURUF!')
                                        continue
                                    
                                    data['hargaBuku'] = hargaBukuBaru
                                    print(f"HARGA BUKU TELAH DI UPDATE MENJADI Rp. {data['hargaBuku']:,.0f}")
                                    break
                            elif opsiUpdate == 6:
                                print("UPDATE DIBATALKAN, KEMBALI KE MENU SEBELUMNYA")
                                break
                            else:
                                print('PILIHAN TIDAK VALID')
                    break
                if not ditemukkan:
                    print("ID BUKU TIDAK DITEMUKKAN!")
                    continue
        else:
            garis()
            print('TIDAK ADA DATA BUKU DI DATABASE BUKU')

    def hapusDataBuku(self):
        if self.dbBuku:
            while True:
                self.tampilkanDataBuku()
                garis()
                print('KETIK "SELESAI" UNTUK SELESAI MENGHAPUS DATA BUKU')
                cariIdBuku = input('MASUKKAN ID BUKU YANG INGIN DIHAPUS : ')
                if cariIdBuku.lower() == "selesai":
                    break
                
                ditemukan = False
                for i,data in enumerate(self.dbBuku):
                    if cariIdBuku == data['idBuku']:
                        self.dbBuku.pop(i)
                        print(f'DATA BUKU DENGAN ID " {data['idBuku']} " BERHASIL DIHAPUS')
                        ditemukan = True
                        break
                if not ditemukan:
                    print(f'ID "{cariIdBuku}" TIDAK DITEMUKAN')
        else:
            garis()
            print('TIDAK ADA DATA BUKU DI DATABASE BUKU')
            
    def tampilDataRiwayatPembelian(self):
        if self.dbPembelian:
            garis()
            print(f'{'RIWAYAT PEMBELIAN':^42}')
            garis()
            for i,dataPembelian in enumerate(self.dbPembelian):
                print(f'{i + 1}. {'ID PEMBELIAN':<25} : {dataPembelian['idPembelian']}')
                for no,dataKeranjang in enumerate(dataPembelian['keranjang']):
                    print(f'{'':>3}{no + 1}. {'ID BUKU':<25} : {dataKeranjang['idBuku']}')
                    print(f'{'':>3}   {'JUDUL BUKU':<25} : {dataKeranjang['judulBuku']}')
                    print(f'{'':>3}   {'PENERBIT BUKU':<25} : {dataKeranjang['penerbitBuku']}')
                    print(f'{'':>3}   {'JUMLAH BUKU YANG DIBELI':<25} : {dataKeranjang['jumlahBeliBuku']}')
                    print(f'{'':>3}   {'SUB TOTAL':<25} : {dataKeranjang['subTotal']}\n')
                print(f'   {'TOTAL':<25} : Rp. {dataPembelian['total']:,.0f}')
                print(f'   {'BAYAR':<25} : Rp. {dataPembelian['bayar']:,.0f}')
                print(f'   {'KEMBALI':<25} : Rp. {dataPembelian['kembali']:,.0f}\n')
        else:
            garis()
            print('BELUM ADA RIWAYAT PEMBELIAN')
    
    def buatLaporan(self,namaAdmin):
        if self.dbPembelian:
            self.totalBukuTerjual = 0
            self.totalUangMasuk = 0
            self.totalUangKeluar = 0
            self.totalPendapatan = 0
            garis()
            print(f'{'LAPORAN PENJUALAN':^42}')
            garis()
            print(f'{'ADMIN':<20} : {namaAdmin}')
            print(f'{'ID LAPORAN':<20} : {datetime.datetime.now().strftime('%Y%m%d%H%M%S')}')
            garis()
            for i,dataPembelian in enumerate(self.dbPembelian):
                print(f'{i + 1}. {'ID PEMBELIAN':<25} : {dataPembelian['idPembelian']}')
                for no,dataKeranjang in enumerate(dataPembelian['keranjang']):
                    print(f'{'':>3}{no + 1}. {'ID BUKU':<25} : {dataKeranjang['idBuku']}')
                    print(f'{'':>3}   {'JUDUL BUKU':<25} : {dataKeranjang['judulBuku']}')
                    print(f'{'':>3}   {'PENERBIT BUKU':<25} : {dataKeranjang['penerbitBuku']}')
                    print(f'{'':>3}   {'JUMLAH BUKU YANG DIBELI':<25} : {dataKeranjang['jumlahBeliBuku']}')
                    print(f'{'':>3}   {'SUB TOTAL':<25} : {dataKeranjang['subTotal']}\n')
                    self.totalBukuTerjual += dataKeranjang['jumlahBeliBuku']
                self.totalUangMasuk += dataPembelian['bayar']
                self.totalUangKeluar += dataPembelian['kembali']
                self.totalPendapatan += dataPembelian['total']
            print(f'{'JUMLAH BUKU TERJUAL':<20} : {self.totalBukuTerjual}')
            print(f'{'JUMLAH UANG MASUK':<20} : Rp. {self.totalUangMasuk:,.0f}')
            print(f'{'JUMLAH UANG KELUAR':<20} : Rp. {self.totalUangKeluar:,.0f}')
            print(f'{'TOTAL PENDAPATAN':<20} : Rp. {self.totalPendapatan:,.0f}')
        else:
            garis()
            print('BELUM ADA RIWAYAT PEMBELIAN')
class app:
    op = sistem()
    while True:
        garis()
        print(f'{'SISTEM PENJUALAN BUKU':^42}')
        print(f'{'SUMBER MAKMUR':^42}')
        garis()
        print('LOGIN SEBAGAI : ')
        print('1. ADMIN ')
        print('2. PEMBELI ')
        try:
            opsi = int(input('MASUKKAN PILIHAN LOGIN : '))
        except ValueError:
            garis()
            print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
            continue
        if opsi == 1:
            while True:
                garis()                
                print(f'{'SELAMAT DATANG DI TOKO BUKU':^42}')
                print(f'{'SUMBER MAKMUR':^42}')
                garis()
                print('1. LANJUT LOGIN ADMIN')
                print('2. KEMBALI KE MENU SEBELUMNYA')
                try:
                    pilihanloginadmin = int(input('MASUKKAN OPSI : '))
                except ValueError:
                    print('MASUKKAN ANGKA BUKAN HURUF!')
                    continue
                if pilihanloginadmin == 1:
                    while True:
                        namaAdmin = str(input('MASUKKAN NAMA ADMIN : '))
                        if namaAdmin == "":
                            garis()
                            print('INPUTAN TIDAK BOLEH KOSONG!')
                            continue
                        break
                    garis()
                    print(f'HALO "{namaAdmin}", LANJUTKAN TUGAS ANDA')
                    while True:
                        garis()
                        print('TUGAS ADMIN :')
                        garis()
                        print('1. CEK DATA PELANGGAN')
                        print('2. CEK DATA PEMBELIAN')
                        print('3. CEK DATA BUKU')
                        print('4. LOG OUT')
                        try:
                            opsiA = int(input('MASUKKAN PILIHAN TUGAS : '))
                        except ValueError:
                            print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                            continue
                        if opsiA == 1:
                            while True:
                                garis()
                                print(f'{'DATA PELANGGAN':^42}')
                                garis()
                                print('1. TAMPILKAN SEMUA DATA')
                                print('2. TAMPILKAN DATA PELANGGAN YANG TERBLOKIR')
                                print('3. BLOKIR PELANGGAN')
                                print('4. UNBLOKIR PELANGGAN')
                                print('5. UBAH STATUS MEMBER PELANGGAN')
                                print('6. KEMBALI KE MENU SEBELUMNYA')
                                try:
                                    opsiT = int(input('MASUKKAN PILIHAN TUGAS : '))
                                    if opsiT == 1:
                                        op.dataPelanggan()
                                    elif opsiT == 2:
                                        op.dataPelangganTerblokir()
                                    elif opsiT == 3:
                                        op.blokirPelanggan()
                                    elif opsiT == 4:
                                        op.unblokirPelanggan()
                                    elif opsiT == 5:
                                        op.updateStatusMember()
                                    elif opsiT == 6:
                                        break
                                    else:
                                        garis()
                                        print('PILIHAN TIDAK VALID')
                                except ValueError:
                                    print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                                    continue
                        elif opsiA == 2:
                            while True:
                                garis()
                                print(f'{'DATA PEMBELIAN':^42}')
                                garis()
                                print('1. TAMPILKAN DATA RIWAYAT PEMBELIAN')
                                print('2. BUAT LAPORAN PEMBELIAN')
                                print('3. KEMBALI KE MENU SEBELUMNYA')
                                try:
                                    opsiT = int(input('MASUKKAN PILIHAN TUGAS : '))
                                    if opsiT == 1:
                                        op.tampilDataRiwayatPembelian()
                                    elif opsiT == 2:
                                        op.buatLaporan(namaAdmin)
                                    elif opsiT == 3:
                                        break
                                    else:
                                        garis()
                                        print('PILIHAN TIDAK VALID')
                                except ValueError:
                                    print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                                    continue
                        elif opsiA == 3:
                            while True:
                                garis()
                                print(f'{'DATA BUKU':^42}')
                                garis()
                                print('1. TAMPILKAN SEMUA DATA')
                                print('2. INPUT DATA BUKU BARU')
                                print('3. EDIT DATA BUKU')
                                print('4. HAPUS DATA BUKU')
                                print('5. KEMBALI KE MENU SEBELUMNYA')
                                try:
                                    opsiT = int(input('MASUKKAN PILIHAN TUGAS : '))
                                    if opsiT == 1:
                                        op.tampilkanDataBuku()
                                    elif opsiT == 2:
                                        op.inputDataBuku()
                                    elif opsiT == 3:
                                        op.updateDataBuku()
                                    elif opsiT == 4:
                                        op.hapusDataBuku()
                                    elif opsiT == 5:
                                        break
                                    else:
                                        garis()
                                        print('PILIHAN TIDAK VALID')
                                except ValueError:
                                    print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                                    continue
                        elif opsiA == 4:
                            print(f'TERIMAKASIH "{namaAdmin}" TELAH BEKERJA')
                            break
                        else:
                            garis()
                            print('PILIHAN TIDAK VALID')
                elif pilihanloginadmin == 2:
                    break
                else:
                    garis()
                    print('PILIHAN TIDAK VALID')
        elif opsi == 2:
            while True:
                garis()
                print(f'{'SELAMAT DATANG DI TOKO BUKU':^42}')
                print(f'{'SUMBER MAKMUR':^42}')
                garis()
                print('1. LOGIN')
                print('2. REGISTER')
                print('3. KEMBALI KE MENU SEBELUMNYA')
                try:
                    opsiP = int(input('PILIH OPSI : '))
                    if opsiP == 1:
                        op.loginPelanggan()
                    elif opsiP == 2:
                        op.registerPelanggan()
                    elif opsiP == 3:
                        break
                    else:
                        garis()
                        print('PILIHAN TIDAK VALID')
                except ValueError:
                    print('ANDA HARUS MEMASUKKAN ANGKA BUKAN HURUF!')
                    continue