import streamlit as st
from datetime import datetime
import urllib.parse

# Sayfa Yapılandırması (Telefon uyumlu mobil görünüm)
st.set_page_config(
    page_title="Bugün Nerede Çalıştım?",
    page_icon="📝",
    layout="centered"
)

# Türkçe gün isimleri haritası
GUNLER = {
    "Monday": "Pazartesi",
    "Tuesday": "Salı",
    "Wednesday": "Çarşamba",
    "Thursday": "Perşembe",
    "Friday": "Cuma",
    "Saturday": "Cumartesi",
    "Sunday": "Pazar"
}

# Uygulama Başlığı
st.markdown("""
<div style='background-color: #2e3d52; padding: 15px; border-radius: 12px; text-align: center; color: white; font-family: sans-serif; margin-bottom: 10px;'>
    <h2 style='margin: 0; color: #00e676;'>📝 Bugün Nerede Çalıştım?</h2>
    <p style='margin: 5px 0 0 0; font-size: 13px; color: #b0bec5;'>Adım Adım Kolay Giriş Defteri</p>
</div>
""", unsafe_allow_html=True)

# Kalıcı hafıza (Session State) başlatma
if 'ham_veriler' not in st.session_state:
    st.session_state.ham_veriler = []
if 'notlar' not in st.session_state:
    st.session_state.notlar = []
if 'raw_notlar' not in st.session_state:
    st.session_state.raw_notlar = []

# Adım takibi için state tanımlama
if 'step' not in st.session_state:
    st.session_state.step = 1

# Form Girdilerini Kalıcı Kılmak İçin State Hafızası
if 'is_veren' not in st.session_state:
    st.session_state.is_veren = "Yamanlar Kooperatifi"
if 'is_adi' not in st.session_state:
    st.session_state.is_adi = "Saman Yükleme"
if 'hesap_tipi' not in st.session_state:
    st.session_state.hesap_tipi = "📦 Adet Hesabı"
if 'odeme_durumu' not in st.session_state:
    st.session_state.odeme_durumu = "⏳ Veresiye (Sonra)"
if 'miktar' not in st.session_state:
    st.session_state.miktar = 300.0
if 'fiyat' not in st.session_state:
    st.session_state.fiyat = 10.0
if 'gaz' not in st.session_state:
    st.session_state.gaz = 300.0
if 'kisi_sayisi' not in st.session_state:
    st.session_state.kisi_sayisi = 3
if 'calisan_isimleri' not in st.session_state:
    st.session_state.calisan_isimleri = "Ahmet, Mehmet, Ali"

# Üst İlerleme Durum Çubuğu
progress_percent = (st.session_state.step - 1) / 2.0
st.progress(progress_percent)
st.write(f"**Adım {st.session_state.step} / 3**")

# ADIM 1: İşveren ve İş İsmi
if st.session_state.step == 1:
    st.markdown("#### 👤 Adım 1: Kiminle, Ne İşi Yapıldı?")
    st.session_state.is_veren = st.text_input("👤 İşveren / Yer:", value=st.session_state.is_veren)
    st.session_state.is_adi = st.text_input("📌 İşin Adı:", value=st.session_state.is_adi)
    
    st.markdown(" ")
    if st.button("İleri ➡️", use_container_width=True):
        st.session_state.step = 2
        st.rerun()

# ADIM 2: Hesap Tipi ve Miktarlar
elif st.session_state.step == 2:
    st.markdown("#### ⚖️ Adım 2: Hesap Detayları ve Ücret")
    
    st.session_state.hesap_tipi = st.selectbox(
        "⚙️ Hesap Tipi:", 
        ["📦 Adet Hesabı", "⚖️ Ton Hesabı"],
        index=0 if st.session_state.hesap_tipi == "📦 Adet Hesabı" else 1
    )
    st.session_state.odeme_durumu = st.selectbox(
        "💳 Ödeme Durumu:", 
        ["⏳ Veresiye (Sonra)", "💰 Nakit (Elde Alındı)"],
        index=0 if st.session_state.odeme_durumu == "⏳ Veresiye (Sonra)" else 1
    )

    etiket_miktar = "📦 Toplam Adet:" if st.session_state.hesap_tipi == "📦 Adet Hesabı" else "⚖️ Toplam (Ton):"
    st.session_state.miktar = st.number_input(etiket_miktar, min_value=0.0, value=st.session_state.miktar, step=10.0)
    
    etiket_fiyat = "💵 Adet Fiyatı (TL):" if st.session_state.hesap_tipi == "📦 Adet Hesabı" else "💵 Ton Fiyatı (TL):"
    st.session_state.fiyat = st.number_input(etiket_fiyat, min_value=0.0, value=st.session_state.fiyat, step=1.0)

    st.markdown(" ")
    col_b1, col_b2 = st.columns(2)
    with col_b1:
        if st.button("⬅️ Geri", use_container_width=True):
            st.session_state.step = 1
            st.rerun()
    with col_b2:
        if st.button("İleri ➡️", use_container_width=True):
            st.session_state.step = 3
            st.rerun()

# ADIM 3: Gaz Parası, Kişi Sayısı ve Kayıt
elif st.session_state.step == 3:
    st.markdown("#### 👥 Adım 3: Masraf ve Çalışan Paylaşımı")
    
    st.session_state.gaz = st.number_input("⛽ Gaz Parası (TL):", min_value=0.0, value=st.session_state.gaz, step=50.0)
    st.session_state.kisi_sayisi = st.number_input("👥 Kişi Sayısı:", min_value=1, value=st.session_state.kisi_sayisi, step=1)
    st.session_state.calisan_isimleri = st.text_input("✍️ Çalışanlar:", value=st.session_state.calisan_isimleri)

    # Hesaplama Çıktısı Önizleme
    brut_kazanc = st.session_state.miktar * st.session_state.fiyat
    net_kazanc = brut_kazanc - st.session_state.gaz
    kisi_basi = net_kazanc / st.session_state.kisi_sayisi if net_kazanc > 0 else 0.0

    st.markdown(f"""
    <div style='background-color: #1a1a24; padding: 12px; border-radius: 8px; color: white; font-family: monospace; border-left: 5px solid #00e676; margin: 10px 0;'>
        <div style='font-size: 11px; color: #aaa;'>Brüt Kazanç: {brut_kazanc:,.2f} TL</div>
        <div style='font-size: 11px; color: #ffb74d;'>Yol Masrafı (Gaz): -{st.session_state.gaz:,.2f} TL</div>
        <div style='font-size: 16px; font-weight: bold; color: #00e676; margin-top: 3px;'>Kişi Başı Net Pay: {kisi_basi:,.2f} TL</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(" ")
    col_b3, col_b4 = st.columns(2)
    with col_b3:
        if st.button("⬅️ Geri", use_container_width=True):
            st.session_state.step = 2
            st.rerun()
    with col_b4:
        if st.button("💾 Deftere Ekle", type="primary", use_container_width=True):
            # Detaylı Tarih, Saat ve Türkçe Gün İsmi
            simdi = datetime.now()
            tarih_saat = simdi.strftime("%d.%m.%Y %H:%M")
            ingilizce_gun = simdi.strftime("%A")
            turkce_gun = GUNLER.get(ingilizce_gun, ingilizce_gun)
            zaman_damgasi = f"{tarih_saat} {turkce_gun}"

            tip = "Adet Hesabı" if st.session_state.hesap_tipi == "📦 Adet Hesabı" else "Ton Hesabı"
            birim_adi = "Adet" if st.session_state.hesap_tipi == "📦 Adet Hesabı" else "Ton"
            is_nakit = st.session_state.odeme_durumu == "💰 Nakit (Elde Alındı)"

            odeme_html = "<span style='color: #2e7d32; font-weight: bold;'>[NAKİT]</span>" if is_nakit else "<span style='color: #c62828; font-weight: bold;'>[VERESİYE]</span>"
            odeme_temiz = "[NAKİT]" if is_nakit else "[VERESİYE]"

            isveren_html = f"<b>{st.session_state.is_veren}</b> - " if st.session_state.is_veren else ""
            isveren_temiz = f"{st.session_state.is_veren} - " if st.session_state.is_veren else ""
            calisan_bilgisi = f" | 👥 Çalışanlar: {st.session_state.calisan_isimleri}" if st.session_state.calisan_isimleri else ""

            yeni_not = f"[{zaman_damgasi}] {odeme_html} {isveren_html}<b>{st.session_state.is_adi}</b> ({tip}) kazanç = <b>{kisi_basi:,.2f} TL</b> (Miktar: {st.session_state.miktar} {birim_adi}, Fiyat: {st.session_state.fiyat} TL, Gaz: {st.session_state.gaz} TL, {st.session_state.kisi_sayisi} Kişi){calisan_bilgisi}"
            temiz_metin = f"[{zaman_damgasi}] {odeme_temiz} {isveren_temiz}{st.session_state.is_adi} ({tip}) net pay = {kisi_basi:,.2f} TL (Miktar: {st.session_state.miktar} {birim_adi}, Fiyat: {st.session_state.fiyat} TL, Gaz: {st.session_state.gaz} TL, {st.session_state.kisi_sayisi} Kişi){' | Çalışanlar: ' + st.session_state.calisan_isimleri if st.session_state.calisan_isimleri else ''}"

            ham_veri = {
                'is_veren': st.session_state.is_veren,
                'is_adi': st.session_state.is_adi,
                'hesap_tipi': 'ton' if st.session_state.hesap_tipi == "⚖️ Ton Hesabı" else 'adet',
                'odeme_durumu': 'nak' if is_nakit else 'ver',
                'miktar': st.session_state.miktar,
                'fiyat': st.session_state.fiyat,
                'gaz_parasi': st.session_state.gaz,
                'kisi_sayisi': st.session_state.kisi_sayisi,
                'calisan_isimleri': st.session_state.calisan_isimleri,
                'kisi_basi_net': kisi_basi
            }

            st.session_state.notlar.append(yeni_not)
            st.session_state.raw_notlar.append(temiz_metin)
            st.session_state.ham_veriler.append(ham_veri)
            
            # Kayıt sonrası Adım 1'e sıfırlıyoruz
            st.session_state.step = 1
            st.success("Kayıt başarıyla deftere eklendi!")
            st.rerun()

# Kayıtlı Notlar Defteri Arayüzü
st.markdown("### 🗒️ Kayıtlı Notlarım")
if not st.session_state.notlar:
    st.info("Henüz eklenmiş bir iş kaydı bulunmuyor.")
else:
    for i, not_metni in enumerate(reversed(st.session_state.notlar), 1):
        st.markdown(f"{i}. {not_metni}", unsafe_allow_html=True)

    # Toplam Ciro Özet Alanı
    toplam_nakit = sum(v['kisi_basi_net'] for v in st.session_state.ham_veriler if v['odeme_durumu'] == 'nak')
    toplam_veresiye = sum(v['kisi_basi_net'] for v in st.session_state.ham_veriler if v['odeme_durumu'] == 'ver')
    toplam_genel = toplam_nakit + toplam_veresiye

    st.markdown(f"""
    <div style='margin-top: 15px; padding: 12px; background-color: #f1f8e9; border: 1px solid #c5e1a5; border-radius: 8px; font-family: sans-serif; font-size: 14px;'>
        <div style='color: #2e7d32; font-weight: bold; margin-bottom: 3px;'>💰 Alınan Nakit Pay: {toplam_nakit:,.2f} TL</div>
        <div style='color: #c62828; font-weight: bold; margin-bottom: 5px;'>⏳ Alınacak Veresiye Pay: {toplam_veresiye:,.2f} TL</div>
        <div style='border-top: 1px solid #d0e7b5; padding-top: 5px; font-size: 15px; font-weight: bold; color: #1b5e20;'>💵 Toplam Hak Ediş: {toplam_genel:,.2f} TL</div>
    </div>
    """, unsafe_allow_html=True)

    # WhatsApp Paylaşım Butonu
    paylasim_metni = "📝 BUGÜN NEREDE ÇALIŞTIK? RAPORU\n================================\n"
    for i, kayit in enumerate(st.session_state.raw_notlar, 1):
        paylasim_metni += f"{i}) {kayit}\n"
    paylasim_metni += f"==============================\n💰 Toplam Alınan Nakit: {toplam_nakit:,.2f} TL\n⏳ Toplam Veresiye Alacak: {toplam_veresiye:,.2f} TL\n💵 Toplam Genel Hak Ediş: {toplam_genel:,.2f} TL\n==============================\nBol bereketli kazançlar! 💵"

    encoded_paylasim = urllib.parse.quote(paylasim_metni)
    whatsapp_link = f"https://api.whatsapp.com/send?text={encoded_paylasim}"

    st.markdown(f"""
    <div style='display: flex; gap: 10px; margin-top: 15px;'>
        <a href="{whatsapp_link}" target="_blank" style="text-decoration: none; width: 100%;">
            <button style="background-color: #25D366; color: white; border: none; padding: 12px; border-radius: 6px; font-weight: bold; width: 100%; cursor: pointer;">
                💬 WhatsApp ile Paylaş
            </button>
        </a>
    </div>
    """, unsafe_allow_html=True)

# Ay Sonu Raporu Bölümü
st.markdown("--- ")
if st.button("📊 Ay Sonu Raporu Üret", use_container_width=True):
    if st.session_state.ham_veriler:
        isveren_bazli = {}
        toplam_aylik_nakit = 0
        toplam_aylik_veresiye = 0

        for veri in st.session_state.ham_veriler:
            isveren = veri['is_veren'] if veri['is_veren'].strip() else "Tanımsız İşveren"
            k_net = veri['kisi_basi_net']
            durum = veri['odeme_durumu']

            if durum == 'nak':
                toplam_aylik_nakit += k_net
            else:
                toplam_aylik_veresiye += k_net

            if isveren not in isveren_bazli:
                isveren_bazli[isveren] = {'nakit': 0, 'veresiye': 0}

            if durum == 'nak':
                isveren_bazli[isveren]['nakit'] += k_net
            else:
                isveren_bazli[isveren]['veresiye'] += k_net

        st.markdown("#### 📊 Ay Sonu Mutabakat Raporu")
        for isv, tutarlar in isveren_bazli.items():
            st.markdown(f"""
            <div style='padding: 8px 10px; border-radius: 5px; background-color: #f0f4f8; margin-bottom: 5px;'>
                👤 <b>{isv}</b><br>
                <span style='color: #2e7d32; font-size:12px;'>💰 Alınan Nakit: {tutarlar['nakit']:,.2f} TL</span> |
                <span style='color: #c62828; font-size:12px;'>⏳ Alınacak Veresiye: {tutarlar['veresiye']:,.2f} TL</span>
            </div>
            """, unsafe_allow_html=True)

        toplam_genel_aylik = toplam_aylik_nakit + toplam_aylik_veresiye
        st.markdown(f"""
        <div style='margin-top: 10px; padding: 12px; background-color: #e1f5fe; border-radius: 6px; color: #01579b; font-weight: bold;'>
            🟢 TOPLAM ALINAN NAKİT: {toplam_aylik_nakit:,.2f} TL<br>
            🔴 TOPLAM ALACAK VERESİYE: {toplam_aylik_veresiye:,.2f} TL<br>
            🔵 GENEL AYLIK HAK EDİŞ: {toplam_genel_aylik:,.2f} TL
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Defterinizde henüz kayıt olmadığı için ay sonu raporu oluşturulamadı.")

if st.button("🗑️ Tüm Defteri Temizle"):
    st.session_state.ham_veriler = []
    st.session_state.notlar = []
    st.session_state.raw_notlar = []
    st.session_state.step = 1
    st.rerun()
