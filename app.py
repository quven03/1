import streamlit as st
from datetime import datetime
import urllib.parse

# Sayfa Yapılandırması (Telefon uyumlu mobil görünüm)
st.set_page_config(
    page_title="Bugün Nerede Çalıştım?",
    page_icon="📝",
    layout="centered"
)

# Uygulama Başlığı
st.markdown("""
<div style='background-color: #2e3d52; padding: 15px; border-radius: 12px; text-align: center; color: white; font-family: sans-serif; margin-bottom: 20px;'>
    <h2 style='margin: 0; color: #00e676;'>📝 Bugün Nerede Çalıştım?</h2>
    <p style='margin: 5px 0 0 0; font-size: 13px; color: #b0bec5;'>Günlük İş, Gaz Parası ve Yevmiye Defteri</p>
</div>
""", unsafe_allow_html=True)

# Kalıcı hafıza (Session State) başlatma
if 'ham_veriler' not in st.session_state:
    st.session_state.ham_veriler = []
if 'notlar' not in st.session_state:
    st.session_state.notlar = []
if 'raw_notlar' not in st.session_state:
    st.session_state.raw_notlar = []

# Giriş Formu ve Kontroller
with st.container():
    is_veren = st.text_input("👤 İşveren / Yer:", value="Yamanlar Kooperatifi")
    is_adi = st.text_input("📌 İşin Adı:", value="Saman Yükleme")

    col1, col2 = st.columns(2)
    with col1:
        hesap_tipi = st.selectbox("⚙️ Hesap Tipi:", ["📦 Adet Hesabı", "⚖️ Ton Hesabı"])
    with col2:
        odeme_durumu = st.selectbox("💳 Ödeme Durumu:", ["⏳ Veresiye (Sonra)", "💰 Nakit (Elde Alındı)"])

    col3, col4 = st.columns(2)
    with col3:
        etiket_miktar = "📦 Toplam Adet:" if hesap_tipi == "📦 Adet Hesabı" else "⚖️ Toplam (Ton):"
        miktar = st.number_input(etiket_miktar, min_value=0.0, value=300.0, step=10.0)
    with col4:
        etiket_fiyat = "💵 Adet Fiyatı (TL):" if hesap_tipi == "📦 Adet Hesabı" else "💵 Ton Fiyatı (TL):"
        fiyat = st.number_input(etiket_fiyat, min_value=0.0, value=10.0, step=1.0)

    col5, col6 = st.columns(2)
    with col5:
        gaz = st.number_input("⛽ Gaz Parası (TL):", min_value=0.0, value=300.0, step=50.0)
    with col6:
        kisi_sayisi = st.number_input("👥 Kişi Sayısı:", min_value=1, value=3, step=1)

    calisan_isimleri = st.text_input("✍️ Çalışanlar:", value="Ahmet, Mehmet, Ali")

# Hesaplamalar
brut_kazanc = miktar * fiyat
net_kazanc = brut_kazanc - gaz
kisi_basi = net_kazanc / kisi_sayisi if net_kazanc > 0 else 0.0

# Anlık Sonuç Ekranı
st.markdown(f"""
<div style='background-color: #1a1a24; padding: 15px; border-radius: 8px; color: white; font-family: monospace; border-left: 5px solid #00e676; margin: 15px 0;'>
    <div style='font-size: 13px; color: #aaa;'>Brüt Kazanç: {brut_kazanc:,.2f} TL</div>
    <div style='font-size: 13px; color: #ffb74d;'>Yol Masrafı (Gaz): -{gaz:,.2f} TL</div>
    <div style='font-size: 18px; font-weight: bold; color: #00e676; margin-top: 5px;'>Kişi Başı Pay (Net): {kisi_basi:,.2f} TL</div>
</div>
""", unsafe_allow_html=True)

# İşlemler Butonları
col_ekle, col_geri = st.columns(2)
with col_ekle:
    if st.button("💾 Hesapla ve Deftere Ekle", type="primary", use_container_width=True):
        su_an = datetime.now().strftime("%H:%M")
        tip = "Adet Hesabı" if hesap_tipi == "📦 Adet Hesabı" else "Ton Hesabı"
        birim_adi = "Adet" if hesap_tipi == "📦 Adet Hesabı" else "Ton"
        is_nakit = odeme_durumu == "💰 Nakit (Elde Alındı)"

        odeme_html = "<span style='color: #2e7d32; font-weight: bold;'>[NAKİT]</span>" if is_nakit else "<span style='color: #c62828; font-weight: bold;'>[VERESİYE]</span>"
        odeme_temiz = "[NAKİT]" if is_nakit else "[VERESİYE]"

        isveren_html = f"<b>{is_veren}</b> - " if is_veren else ""
        isveren_temiz = f"{is_veren} - " if is_veren else ""
        calisan_bilgisi = f" | 👥 Çalışanlar: {calisan_isimleri}" if calisan_isimleri else ""

        yeni_not = f"[{su_an}] {odeme_html} {isveren_html}<b>{is_adi}</b> ({tip}) kazanç = <b>{kisi_basi:,.2f} TL</b> (Miktar: {miktar} {birim_adi}, Fiyat: {fiyat} TL, Gaz: {gaz} TL, {kisi_sayisi} Kişi){calisan_bilgisi}"
        temiz_metin = f"[{su_an}] {odeme_temiz} {isveren_temiz}{is_adi} ({tip}) kişi başı net pay = {kisi_basi:,.2f} TL (Miktar: {miktar} {birim_adi}, Fiyat: {fiyat} TL, Gaz: {gaz} TL, {kisi_sayisi} Kişi){' | Çalışanlar: ' + calisan_isimleri if calisan_isimleri else ''}"

        ham_veri = {
            'is_veren': is_veren,
            'is_adi': is_adi,
            'hesap_tipi': 'ton' if hesap_tipi == "⚖️ Ton Hesabı" else 'adet',
            'odeme_durumu': 'nak' if is_nakit else 'ver',
            'miktar': miktar,
            'fiyat': fiyat,
            'gaz_parasi': gaz,
            'kisi_sayisi': kisi_sayisi,
            'calisan_isimleri': calisan_isimleri,
            'kisi_basi_net': kisi_basi
        }

        st.session_state.notlar.append(yeni_not)
        st.session_state.raw_notlar.append(temiz_metin)
        st.session_state.ham_veriler.append(ham_veri)
        st.success("Kayıt başarıyla deftere eklendi!")

with col_geri:
    if st.button("✏️ Son Kaydı Geri Al / Düzenle", use_container_width=True):
        if st.session_state.notlar:
            st.session_state.notlar.pop()
            st.session_state.raw_notlar.pop()
            st.session_state.ham_veriler.pop()
            st.warning("Son kayıt geri alındı. Yukarıdaki kutulardan düzenleyip tekrar ekleyebilirsiniz.")
        else:
            st.info("Geri alınacak kayıt bulunamadı.")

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

    # Temiz Metin Hazırlama ve WhatsApp Butonları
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
    st.experimental_rerun()
