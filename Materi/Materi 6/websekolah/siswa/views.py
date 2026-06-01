
from django.shortcuts import render
from django.db import connection
from django.http import HttpResponse
from django.utils.html import escape

def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def siswa_list(request):
    # eksekusi query sql -> narik data siswa
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id, nama, umur, tgl_lahir, status_hadir, nilai_akhir
            FROM siswa
            ORDER BY id DESC
        """)
        # di masukan ke variabel
        data_siswa = dictfetchall(cursor)

    # sample  inputan pencarian
    search_text = 'Wonosobo'

    # render file html disertai data tertentu
    return render(request, 'list.html', {
        'keyword': search_text,
        'data': data_siswa
    })

def siswa_detail(request, id):
    with connection.cursor() as cursor:
       cursor.execute("""
           SELECT id, nama, umur, tgl_lahir, status_hadir, nilai_akhir
           FROM siswa
           ORDER BY id DESC
       """)
       # di masukan ke variabel
       data_siswa = dictfetchall(cursor)

    
    return render(request, 'detail.html', {
        'id_siswa': id,
    })


def siswa_create(request):
    html = """
    <html>
        <head><title>Tambah Siswa</title></head>
        <body>
            <h1>Form Tambah Siswa</h1>
            <p>Ini halaman form tambah siswa.</p>
        </body>
    </html>
    """
    return HttpResponse(html)


def siswa_update(request, id):
    html = f"""
    <html>
        <head><title>Edit Siswa</title></head>
        <body>
            <h1>Edit Siswa</h1>
            <p>Edit data siswa dengan ID: {id}</p>
        </body>
    </html>
    """
    return HttpResponse(html)


def siswa_delete(request, id):
    html = f"""
    <html>
        <head><title>Hapus Siswa</title></head>
        <body>
            <h1>Hapus Siswa</h1>
            <p>Yakin ingin menghapus siswa dengan ID: {id}?</p>
        </body>
    </html>
    """
    return HttpResponse(html)
