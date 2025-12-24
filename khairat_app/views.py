from django.contrib.auth.models import User, Group
from django.shortcuts import render, redirect, get_object_or_404
from khairat_app.models import Chairman, AJK, Ahli, Tanggungan, Payment, Kematian
from django.contrib import messages
from datetime import datetime
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q, Sum
from django.utils import timezone

# =========================
# AUTH & GENERAL UTILITIES
# =========================

def index(request):
    return render(request, "index.html")

def login_view(request):
    error = None
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        password = request.POST.get('password')

        # Try Chairman
        chairman = Chairman.objects.filter(ChairmanID=user_id, ChairmanPassword=password).first()
        if chairman:
            request.session['user_type'] = 'chairman'
            request.session['ChairmanID'] = chairman.ChairmanID
            return redirect('chairman')

        # Try AJK
        ajk = AJK.objects.filter(AjkID=user_id, AjkPassword=password).first()
        if ajk:
            request.session['user_type'] = 'ajk'
            request.session['AjkID'] = ajk.AjkID
            return redirect('ajk_dashboard')

        # Try Ahli
        ahli = Ahli.objects.filter(nokp_ahli=user_id, password=password).first()
        if ahli:
            request.session['user_type'] = 'ahli'
            request.session['user_id'] = ahli.nokp_ahli
            return redirect('ahli_profile')

        error = "ID atau kata laluan salah."
    return render(request, 'login.html', {'error': error})

def logout(request):
    request.session.flush()
    return redirect('login')

# =========================
# AHLI LOGIC
# =========================

def pendaftaran_ahli(request):
    if request.method == 'POST':
        nokp_ahli = request.POST.get('nokp_ahli')
        nama_penuh_ahli = request.POST.get('nama_penuh_ahli')
        jantina_ahli = request.POST.get('jantina_ahli')
        tarikh_lahir_ahli = request.POST.get('tarikh_lahir_ahli')
        no_telefon_ahli = request.POST.get('no_telefon_ahli')
        umur_ahli = request.POST.get('umur_ahli')
        alamat_ahli = request.POST.get('alamat_ahli')
        status_ahli = request.POST.get('status_ahli')
        password = request.POST.get('password_ahli')
        amount = request.POST.get('amount')
        receipt_number = request.POST.get('receipt_number')

        if Ahli.objects.filter(nokp_ahli=nokp_ahli).exists():
            messages.error(request, "No Kad Pengenalan ini telah didaftarkan.")
            return render(request, 'pendaftaran.html')

        ahli = Ahli.objects.create(
            nokp_ahli=nokp_ahli,
            nama_penuh_ahli=nama_penuh_ahli,
            jantina_ahli=jantina_ahli,
            tarikh_lahir_ahli=tarikh_lahir_ahli,
            no_telefon_ahli=no_telefon_ahli,
            umur_ahli=umur_ahli,
            alamat_ahli=alamat_ahli,
            status_ahli=status_ahli,
            password=password,
            approval_status='pending',
        )
        messages.success(request, "Pendaftaran berjaya! Sila buat bayaran untuk dapatkan kelulusan.")
        return redirect('login')
    return render(request, 'pendaftaran.html')

def ahli_profile(request):
    nokp_ahli = request.session.get('user_id')
    if not nokp_ahli:
        return redirect('login')
    ahli = Ahli.objects.get(nokp_ahli=nokp_ahli)
    if request.method == 'POST':
        ahli.nama_penuh_ahli = request.POST.get('nama_penuh_ahli')
        ahli.jantina_ahli = request.POST.get('jantina_ahli')
        ahli.tarikh_lahir_ahli = request.POST.get('tarikh_lahir_ahli')
        ahli.no_telefon_ahli = request.POST.get('no_telefon_ahli')
        ahli.umur_ahli = request.POST.get('umur_ahli')
        ahli.alamat_ahli = request.POST.get('alamat_ahli')
        ahli.status_ahli = request.POST.get('status_ahli')
        ahli.save()
        messages.success(request, "Maklumat berjaya dikemaskini.")
        return redirect('ahli_profile')
    return render(request, 'ahli_profile.html', {'ahli': ahli})

def ahli_tanggungan(request):
    ahli_id = request.session.get('user_id')
    ahli = Ahli.objects.get(nokp_ahli=ahli_id)
    tanggungan_list = Tanggungan.objects.filter(ahli=ahli)
    return render(request, 'ahli_tanggungan.html', {
        'ahli': ahli,
        'tanggungan_list': tanggungan_list
    })

def add_tanggungan(request):
    if request.method == 'POST':
        ahli_id = request.session.get('user_id')
        ahli = Ahli.objects.get(nokp_ahli=ahli_id)
        Tanggungan.objects.create(
            ahli=ahli,
            nokp=request.POST['nokp'],
            nama_penuh=request.POST['nama_penuh'],
            jantina=request.POST['jantina'],
            tarikh_lahir=request.POST['tarikh_lahir'],
            umur=request.POST['umur'],
            hubungan=request.POST['hubungan']
        )
    return redirect('ahli_tanggungan')

def update_tanggungan(request, nokp):
    tanggungan = get_object_or_404(Tanggungan, nokp=nokp)
    if request.method == 'POST':
        tanggungan.nama_penuh = request.POST.get('nama_penuh')
        tanggungan.jantina = request.POST.get('jantina')
        tanggungan.tarikh_lahir = request.POST.get('tarikh_lahir')
        tanggungan.umur = request.POST.get('umur')
        tanggungan.hubungan = request.POST.get('hubungan')
        tanggungan.save()
        messages.success(request, "Maklumat tanggungan berjaya dikemaskini.")
        return redirect('ahli_tanggungan')
    return render(request, 'update_tanggungan.html', {'tanggungan': tanggungan})

def ahli_bayaran(request):
    nokp_ahli = request.session.get('user_id')
    if not nokp_ahli:
        return redirect('login')
    ahli = Ahli.objects.get(nokp_ahli=nokp_ahli)
    payment_list = Payment.objects.filter(ahli=ahli).order_by('-payment_date')
    tahun_sekarang = timezone.now().year

    # Semak jika ahli sudah pernah bayar pendaftaran
    pernah_bayar_pendaftaran = Payment.objects.filter(
        ahli=ahli, payment_type='pendaftaran'
    ).exists()

    # Semak jika ahli sudah bayar untuk tahun ini
    sudah_bayar_tahun_ini = Payment.objects.filter(
        ahli=ahli, payment_type='tahunan', year=tahun_sekarang
    ).exists()

    if request.method == 'POST':
        payment_type = request.POST.get('payment_type')
        amount = request.POST.get('amount')
        payment_method = request.POST.get('payment_method')
        receipt_number = request.POST.get('receipt_number')
        year = tahun_sekarang

        if not pernah_bayar_pendaftaran:
            # Ahli baru: hanya benarkan RM30 (pendaftaran + tahunan)
            if payment_type == 'tahunan' and amount == '30':
                Payment.objects.create(
                    ahli=ahli,
                    amount=10,
                    payment_method=payment_method,
                    receipt_number=receipt_number,
                    year=year,
                    payment_type='pendaftaran'
                )
                Payment.objects.create(
                    ahli=ahli,
                    amount=20,
                    payment_method=payment_method,
                    receipt_number=receipt_number,
                    year=year,
                    payment_type='tahunan'
                )
                messages.success(request, "Bayaran Yuran Pendaftaran & Tahunan berjaya direkodkan.")
                return redirect('ahli_bayaran')
            else:
                messages.error(request, "Ahli baru hanya boleh bayar RM30 (Pendaftaran & Tahunan).")
        else:
            # Ahli lama: hanya benarkan RM20 (tahunan) untuk tahun baru
            if payment_type == 'tahunan' and amount == '20':
                # Pastikan belum bayar untuk tahun ini
                if sudah_bayar_tahun_ini:
                    messages.error(request, "Anda sudah bayar yuran tahunan untuk tahun ini.")
                else:
                    Payment.objects.create(
                        ahli=ahli,
                        amount=20,
                        payment_method=payment_method,
                        receipt_number=receipt_number,
                        year=year,
                        payment_type='tahunan'
                    )
                    messages.success(request, "Bayaran Yuran Tahunan berjaya direkodkan.")
                    return redirect('ahli_bayaran')
            else:
                messages.error(request, "Bayaran hanya dibenarkan untuk Yuran Tahunan (RM20) sahaja.")

    return render(request, 'ahli_bayaran.html', {
        'ahli': ahli,
        'payment_list': payment_list,
        'pernah_bayar_pendaftaran': pernah_bayar_pendaftaran,
        'sudah_bayar_tahun_ini': sudah_bayar_tahun_ini,
    })

# =========================
# AJK LOGIC
# =========================

def ajk_dashboard(request):
    ajk_id = request.session.get('AjkID')
    ajk = AJK.objects.get(AjkID=ajk_id)
    ahli_list = Ahli.objects.all()
    ahli_status = []
    for ahli in ahli_list:
        active_status = "Aktif" if ahli.approval_status == "approved" and not ahli.is_deceased else "Tidak Aktif"
        ahli_status.append({'ahli': ahli, 'active_status': active_status})

    total_ahli = Ahli.objects.count()
    total_tanggungan = Tanggungan.objects.count()
    jumlah_kutipan = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
    total_kematian = Kematian.objects.count()
    ajk_id = request.session.get('AjkID')
    ajk = AJK.objects.get(AjkID=ajk_id) if ajk_id else None
    ahli_baru = Ahli.objects.filter(approval_status='pending').order_by('-nokp_ahli')[:5]

    return render(request, 'ajk_dashboard.html', {
        'total_ahli': total_ahli,
        'total_tanggungan': total_tanggungan,
        'jumlah_kutipan': jumlah_kutipan,
        'total_kematian': total_kematian,
        'ajk': ajk,
        'ahli_baru': ahli_baru,
        'ahli_status': ahli_status,
    })

def senarai_ahli(request):
    ajk_id = request.session.get('AjkID')
    if not ajk_id:
        return redirect('senarai_ahli')
    ajk = AJK.objects.get(AjkID=ajk_id)
    query = request.GET.get('q', '')
    filter_status = request.GET.get('filter_status', '')
    filter_approval = request.GET.get('filter_approval', '')
    filter_meninggal = request.GET.get('filter_meninggal', '')
    sort_by = request.GET.get('sort_by', '')

    ahli_list = Ahli.objects.all()
    if query:
        ahli_list = ahli_list.filter(
            Q(nokp_ahli__icontains=query) |
            Q(nama_penuh_ahli__icontains=query) |
            Q(jantina_ahli__icontains=query) |
            Q(tarikh_lahir_ahli__icontains=query) |
            Q(no_telefon_ahli__icontains=query) |
            Q(umur_ahli__icontains=query) |
            Q(alamat_ahli__icontains=query) |
            Q(status_ahli__icontains=query) |
            Q(approval_status__icontains=query)
        )
    if filter_status:
        ahli_list = ahli_list.filter(status_ahli=filter_status)
    if filter_approval:
        ahli_list = ahli_list.filter(approval_status=filter_approval)
    if filter_meninggal == "ya":
        ahli_list = ahli_list.filter(is_deceased=True)
    elif filter_meninggal == "tidak":
        ahli_list = ahli_list.filter(is_deceased=False)
    if sort_by:
        ahli_list = ahli_list.order_by(sort_by)

    ahli_status = []
    for ahli in ahli_list:
        active_status = "Aktif" if ahli.approval_status == "approved" and not ahli.is_deceased else "Tidak Aktif"
        ahli_status.append({'ahli': ahli, 'active_status': active_status})

    total_ahli = len(ahli_status)
    total_ahli_inactive = sum(1 for item in ahli_status if item['active_status'] == "Tidak Aktif")
    ajk_id = request.session.get('AjkID')
    ajk = AJK.objects.get(AjkID=ajk_id) if ajk_id else None

    return render(request, 'ajk_senarai_ahli.html', {
        'ahli_status': ahli_status,
        'query': query,
        'filter_status': filter_status,
        'filter_approval': filter_approval,
        'filter_meninggal': filter_meninggal,
        'sort_by': sort_by,
        'total_ahli': total_ahli,
        'total_ahli_inactive': total_ahli_inactive,
        'ajk': ajk,
    })

def senarai_tanggungan(request):
    query = request.GET.get('q', '')
    sort_by = request.GET.get('sort_by', '')
    tanggungan_list = Tanggungan.objects.select_related('ahli').all()
    filter_meninggal = request.GET.get('filter_meninggal', '')
    if query:
        tanggungan_list = tanggungan_list.filter(
            Q(nokp__icontains=query) |
            Q(nama_penuh__icontains=query) |
            Q(jantina__icontains=query) |
            Q(tarikh_lahir__icontains=query) |
            Q(umur__icontains=query) |
            Q(hubungan__icontains=query) |
            Q(ahli__nokp_ahli__icontains=query) |
            Q(ahli__nama_penuh_ahli__icontains=query)
        )
    if filter_meninggal == "ya":
        tanggungan_list = tanggungan_list.filter(is_deceased_tng=True)
    elif filter_meninggal == "tidak":
        tanggungan_list = tanggungan_list.filter(is_deceased_tng=False)
    if sort_by:
        tanggungan_list = tanggungan_list.order_by(sort_by)
    total_tanggungan = tanggungan_list.count()
    ajk_id = request.session.get('AjkID')
    ajk = AJK.objects.get(AjkID=ajk_id) if ajk_id else None
    return render(request, 'ajk_senarai_tanggungan.html', {
        'tanggungan_list': tanggungan_list,
        'total_tanggungan': total_tanggungan,
        'query': query,
        'sort_by': sort_by,
        'filter_meninggal': filter_meninggal,
        'ajk': ajk,
    })

def ajk_pengurusan_pembayaran(request):
    query = request.GET.get('q', '')
    sort_by = request.GET.get('sort_by', '')
    payment_list = Payment.objects.select_related('ahli').all()
    if query:
        payment_list = payment_list.filter(
            Q(ahli__nama_penuh_ahli__icontains=query) |
            Q(ahli__nokp_ahli__icontains=query) |
            Q(payment_date__icontains=query) |
            Q(amount__icontains=query) |
            Q(payment_method__icontains=query) |
            Q(receipt_number__icontains=query)
        )
    if sort_by:
        payment_list = payment_list.order_by(sort_by)
    total_collected = payment_list.aggregate(total=Sum('amount'))['total'] or 0
    ahli_count = Ahli.objects.filter(approval_status='approved', is_deceased=False).count()
    expected_total = ahli_count * 20
    outstanding = max(expected_total - total_collected, 0)
    ajk_id = request.session.get('AjkID')
    ajk = AJK.objects.get(AjkID=ajk_id) if ajk_id else None
    return render(request, 'ajk_pengurusan_pembayaran.html', {
        'payment_list': payment_list,
        'ajk': ajk,
        'query': query,
        'sort_by': sort_by,
        'total_collected': total_collected,
        'outstanding': outstanding,
    })

def ajk_pengurusan_kematian(request):
    if request.method == 'POST':
        try:
            no_kp = request.POST.get('no_kp')
            ahli_ref = None
            try:
                ahli_ref = Ahli.objects.get(nokp_ahli=no_kp)
                nama_penuh = ahli_ref.nama_penuh_ahli
                ahli_status = True
            except Ahli.DoesNotExist:
                nama_penuh = request.POST.get('nama_penuh', '')
                ahli_status = False

            tarikh_kematian = request.POST.get('tarikh_kematian')
            jumlah_bayaran = request.POST.get('jumlah_bayaran', 0)
            nota = request.POST.get('nota', '')
            status_kematian = 'Belum Selesai'

            Kematian.objects.create(
                ahli_ref=ahli_ref,
                no_kp=no_kp,
                nama_penuh=nama_penuh,
                tarikh_kematian=tarikh_kematian if tarikh_kematian else None,
                ahli=ahli_status,
                jumlah_bayaran=jumlah_bayaran,
                nota=nota,
                status_kematian=status_kematian
            )
        except Exception as e:
            print("ERROR:", e)
        return redirect('ajk_pengurusan_kematian')

    ajk = None
    ajk_id = request.session.get('AjkID')
    if ajk_id:
        try:
            ajk = AJK.objects.get(AjkID=ajk_id)
        except AJK.DoesNotExist:
            ajk = None

    status = request.GET.get('status')
    kematian_list = Kematian.objects.all()
    if status == 'Selesai':
        kematian_list = kematian_list.filter(status_kematian='Selesai')
    elif status == 'Belum Selesai':
        kematian_list = kematian_list.filter(status_kematian='Belum Selesai')

    total_selesai = kematian_list.filter(status_kematian="Selesai").count()
    total_belum = kematian_list.filter(status_kematian="Belum Selesai").count()
    return render(request, 'ajk_Pkematian.html', {
        'kematian_list': kematian_list,
        'AjkID': ajk_id,
        'total_selesai': total_selesai,
        'total_belum': total_belum,
    })

@csrf_exempt
def kematian_selesai(request):
    if request.method == 'POST':
        kematian_id = request.POST.get('kematian_id')
        kematian = Kematian.objects.get(id=kematian_id)
        kematian.status_kematian = "Selesai"
        kematian.save()
    user_type = request.session.get('user_type', '')
    if user_type == 'chairman':
        return redirect('c_Pkematian')
    else:
        return redirect('ajk_pengurusan_kematian')

def mark_ahli_deceased(request, nokp_ahli):
    ahli = Ahli.objects.get(nokp_ahli=nokp_ahli)
    ahli.is_deceased = True
    ahli.save()
    if not Kematian.objects.filter(no_kp=ahli.nokp_ahli).exists():
        Kematian.objects.create(
            ahli_ref=ahli,
            no_kp=ahli.nokp_ahli,
            nama_penuh=ahli.nama_penuh_ahli,
            tarikh_kematian=timezone.now().date(),
            ahli=True,
            jumlah_bayaran=0,
            nota='',
            status_kematian='Belum Selesai'
        )
    user_type = request.session.get('user_type', '')
    if user_type == 'chairman':
        return redirect('c_senarai_ahli')
    else:
        return redirect('senarai_ahli')

def mark_tanggungan_deceased(request, nokp):
    tanggungan = get_object_or_404(Tanggungan, nokp=nokp)
    if request.method == "POST":
        tanggungan.is_deceased_tng = True
        tanggungan.save()
        if not Kematian.objects.filter(no_kp=tanggungan.nokp).exists():
            Kematian.objects.create(
                ahli_ref=None,
                no_kp=tanggungan.nokp,
                nama_penuh=tanggungan.nama_penuh,
                tarikh_kematian=timezone.now().date(),
                ahli=False,
                jumlah_bayaran=0,
                nota='',
                status_kematian='Belum Selesai'
            )
        messages.success(request, "Tanggungan telah ditandakan sebagai meninggal dunia.")
    return redirect('c_senarai_tanggungan')

def kematian_save(request):
    if request.method == "POST":
        kematian_id = request.POST.get("kematian_id")
        no_kp = request.POST.get("no_kp")
        nama_penuh = request.POST.get("nama_penuh")
        tarikh_kematian = request.POST.get("tarikh_kematian")
        ahli = request.POST.get("ahli") == "Ya"
        jumlah_bayaran = request.POST.get("jumlah_bayaran")
        nota = request.POST.get("nota")
        status_kematian = request.POST.get("status_kematian")

        if kematian_id:
            kematian = Kematian.objects.get(id=kematian_id)
            kematian.no_kp = no_kp
            kematian.nama_penuh = nama_penuh
            kematian.tarikh_kematian = tarikh_kematian
            kematian.ahli = ahli
            kematian.jumlah_bayaran = jumlah_bayaran
            kematian.nota = nota
            kematian.status_kematian = status_kematian
            kematian.save()
        else:
            Kematian.objects.create(
                no_kp=no_kp,
                nama_penuh=nama_penuh,
                tarikh_kematian=tarikh_kematian,
                ahli=ahli,
                jumlah_bayaran=jumlah_bayaran,
                nota=nota,
                status_kematian=status_kematian
            )
        user_type = request.session.get('user_type', '')
        if user_type == 'chairman':
            return redirect('c_Pkematian')
        else:
            return redirect('ajk_pengurusan_kematian')

def ajk_approval_list(request):
    pending_ahli = Ahli.objects.filter(status_ahli='pending')
    return render(request, 'ajk_approval_list.html', {'pending_ahli': pending_ahli})

def approve_ahli(request, nokp_ahli):
    user_type = request.session.get('user_type', '')
    ajk_id = request.session.get('AjkID')
    ahli = get_object_or_404(Ahli, nokp_ahli=nokp_ahli)
    ahli.approval_status = 'approved'
    ahli.save()
    messages.success(request, "Ahli telah diluluskan.")
    if user_type == 'chairman':
        return redirect('c_senarai_ahli')
    elif ajk_id:
        return redirect('senarai_ahli')
    else:
        messages.error(request, "Sesi anda telah tamat. Sila log masuk semula.")
        return redirect('login')

def reject_ahli(request, nokp_ahli):
    user_type = request.session.get('user_type', '')
    ahli = Ahli.objects.get(nokp_ahli=nokp_ahli)
    ahli.approval_status = "rejected"
    ahli.save()
    if user_type == 'chairman':
        return redirect('c_senarai_ahli')
    else:
        return redirect('senarai_ahli')

def delete_ahli(request, nokp_ahli):
    ahli = get_object_or_404(Ahli, nokp_ahli=nokp_ahli)
    if request.method == 'POST':
        ahli.delete()
        messages.success(request, "Ahli telah dipadam.")
    return redirect('c_senarai_ahli')

def delete_tanggungan(request, nokp):
    tanggungan = get_object_or_404(Tanggungan, nokp=nokp)
    if request.method == 'POST':
        tanggungan.delete()
        messages.success(request, "Tanggungan telah dipadam.")
    return redirect('c_senarai_tanggungan')

def ajk_profile(request, AjkID):
    ajk = AJK.objects.get(AjkID=AjkID)
    if request.method == 'POST':
        ajk.AjkName = request.POST.get('AjkName')
        ajk.AjkEmail = request.POST.get('AjkEmail')
        ajk.AjkPassword = request.POST.get('AjkPassword')
        ajk.save()
        messages.success(request, "Profil AJK berjaya dikemaskini.")
        return redirect('ajk_profile', AjkID=ajk.Ajkid)
    return render(request, 'ajk_profile.html', {'ajk': ajk})

# =========================
# CHAIRMAN LOGIC
# =========================

def chairman(request):
    chairman_id = request.session.get('ChairmanID')
    if not chairman_id:
        return redirect('login')
    chairman = Chairman.objects.get(ChairmanID=chairman_id)
    total_ajk = AJK.objects.count()
    total_ahli = Ahli.objects.count()
    total_tanggungan = Tanggungan.objects.count()
    total_kematian = Kematian.objects.count()
    total_pembayaran = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
    return render(request, 'chairman.html', {
        'chairman': chairman,
        'total_ajk': total_ajk,
        'total_ahli': total_ahli,
        'total_tanggungan': total_tanggungan,
        'total_kematian': total_kematian,
        'total_pembayaran': total_pembayaran,
    })

def c_senarai_ahli(request):
    query = request.GET.get('q', '')
    filter_status = request.GET.get('filter_status', '')
    filter_approval = request.GET.get('filter_approval', '')
    filter_meninggal = request.GET.get('filter_meninggal', '')
    sort_by = request.GET.get('sort_by', '')

    ahli_list = Ahli.objects.all()
    if query:
        ahli_list = ahli_list.filter(
            Q(nokp_ahli__icontains=query) |
            Q(nama_penuh_ahli__icontains=query) |
            Q(jantina_ahli__icontains=query) |
            Q(tarikh_lahir_ahli__icontains=query) |
            Q(no_telefon_ahli__icontains=query) |
            Q(umur_ahli__icontains=query) |
            Q(alamat_ahli__icontains=query) |
            Q(status_ahli__icontains=query) |
            Q(approval_status__icontains=query)
        )
    if filter_status:
        ahli_list = ahli_list.filter(status_ahli=filter_status)
    if filter_approval:
        ahli_list = ahli_list.filter(approval_status=filter_approval)
    if filter_meninggal == "ya":
        ahli_list = ahli_list.filter(is_deceased=True)
    elif filter_meninggal == "tidak":
        ahli_list = ahli_list.filter(is_deceased=False)
    if sort_by:
        ahli_list = ahli_list.order_by(sort_by)

    ahli_status = []
    for ahli in ahli_list:
        active_status = "Aktif" if ahli.approval_status == "approved" and not ahli.is_deceased else "Tidak Aktif"
        ahli_status.append({'ahli': ahli, 'active_status': active_status})

    total_ahli = len(ahli_status)
    total_ahli_inactive = sum(1 for item in ahli_status if item['active_status'] == "Tidak Aktif")
    user_type = request.session.get('user_type', '')
    ajk = None
    if user_type == 'ajk':
        ajk_id = request.session.get('AjkID')
        if ajk_id:
            try:
                ajk = AJK.objects.get(AjkID=ajk_id)
            except AJK.DoesNotExist:
                ajk = None
    # chairman tak perlu ajk

    return render(request, 'c_senarai_ahli.html', {
        'ahli_status': ahli_status,
        'query': query,
        'filter_status': filter_status,
        'filter_approval': filter_approval,
        'filter_meninggal': filter_meninggal,
        'sort_by': sort_by,
        'total_ahli': total_ahli,
        'total_ahli_inactive': total_ahli_inactive,
        'ajk': ajk,  # biar None kalau chairman
    })

def c_senarai_tanggungan(request):
    query = request.GET.get('q', '')
    sort_by = request.GET.get('sort_by', '')
    filter_meninggal = request.GET.get('filter_meninggal', '')
    tanggungan_list = Tanggungan.objects.select_related('ahli').all()
    if query:
        tanggungan_list = tanggungan_list.filter(
            Q(nokp__icontains=query) |
            Q(nama_penuh__icontains=query) |
            Q(jantina__icontains=query) |
            Q(tarikh_lahir__icontains=query) |
            Q(umur__icontains=query) |
            Q(hubungan__icontains=query) |
            Q(ahli__nama_penuh_ahli__icontains=query) |
            Q(ahli__nokp_ahli__icontains=query)
        )
    if filter_meninggal == "ya":
        tanggungan_list = tanggungan_list.filter(is_deceased_tng=True)
    elif filter_meninggal == "tidak":
        tanggungan_list = tanggungan_list.filter(is_deceased_tng=False)
    if sort_by:
        tanggungan_list = tanggungan_list.order_by(sort_by)
    total_tanggungan = tanggungan_list.count()
    return render(request, 'c_senarai_tng.html', {
        'tanggungan_list': tanggungan_list,
        'total_tanggungan': total_tanggungan,
        'query': query,
        'sort_by': sort_by,
        'filter_meninggal': filter_meninggal,
    })

def c_bayaran(request):
    user_type = request.session.get('user_type', '')
    ajk = None
    if user_type == 'ajk':
        ajk_id = request.session.get('AjkID')
        if ajk_id:
            try:
                ajk = AJK.objects.get(AjkID=ajk_id)
            except AJK.DoesNotExist:
                ajk = None

    query = request.GET.get('q', '')
    sort_by = request.GET.get('sort_by', '')
    payment_list = Payment.objects.select_related('ahli').all()
    if query:
        payment_list = payment_list.filter(
            Q(ahli__nama_penuh_ahli__icontains=query) |
            Q(ahli__nokp_ahli__icontains=query) |
            Q(payment_date__icontains=query) |
            Q(amount__icontains=query) |
            Q(payment_method__icontains=query) |
            Q(receipt_number__icontains=query)
        )
    if sort_by:
        payment_list = payment_list.order_by(sort_by)
    total_collected = payment_list.aggregate(total=Sum('amount'))['total'] or 0
    ahli_count = Ahli.objects.filter(approval_status='approved', is_deceased=False).count()
    expected_total = ahli_count * 20
    outstanding = max(expected_total - total_collected, 0)

    return render(request, 'c_bayaran.html', {
        'payment_list': payment_list,
        'ajk': ajk,
        'query': query,
        'sort_by': sort_by,
        'total_collected': total_collected,
        'outstanding': outstanding,
    })

def c_Pkematian(request):
    status = request.GET.get('status')
    kematian_list = Kematian.objects.all()
    if status == 'Selesai':
        kematian_list = kematian_list.filter(status_kematian='Selesai')
    elif status == 'Belum Selesai':
        kematian_list = kematian_list.filter(status_kematian='Belum Selesai')
    total_selesai = kematian_list.filter(status_kematian="Selesai").count()
    total_belum = kematian_list.filter(status_kematian="Belum Selesai").count()
    return render(request, 'c_Pkematian.html', {
        'kematian_list': kematian_list,
        'total_selesai': total_selesai,
        'total_belum': total_belum,
    })

def kematian_delete(request, kematian_id):
    kematian = get_object_or_404(Kematian, id=kematian_id)
    if request.method == "POST":
        kematian.delete()
        messages.success(request, "Rekod kematian telah dipadam.")
    return redirect('c_Pkematian')

def manage_ajk(request):
    if request.method == 'POST':
        AjkID = request.POST.get('AjkID', '')
        AjkName = request.POST.get('AjkName', '')
        AjkEmail = request.POST.get('AjkEmail', '')
        AjkPassword = request.POST.get('AjkPassword', '')
        if AjkID and AjkName and AjkEmail and AjkPassword:
            AJK.objects.create(
                AjkID=AjkID,
                AjkName=AjkName,
                AjkEmail=AjkEmail,
                AjkPassword=AjkPassword
            )
            return redirect('manage_ajk')
    ajk_list = AJK.objects.all()
    return render(request, "manage_ajk.html", {'AJK': ajk_list})

def delete_ajk(request, AjkID):
    ajk = get_object_or_404(AJK, AjkID=AjkID)
    ajk.delete()
    return redirect('manage_ajk')

def chairman_profile(request):
    chairman = Chairman.objects.first()
    if request.method == 'POST':
        chairman.ChairmanName = request.POST.get('ChairmanName')
        chairman.ChairmanEmail = request.POST.get('ChairmanEmail')
        chairman.ChairmanPassword = request.POST.get('ChairmanPassword')
        chairman.save()
        messages.success(request, "Profil berjaya dikemaskini.")
        return redirect('chairman_profile')
    return render(request, 'chairman_profile.html', {'chairman': chairman})

