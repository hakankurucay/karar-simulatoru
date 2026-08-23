import streamlit as st

st.set_page_config(
    page_title="CFO & Tax Strategist Simulator",
    page_icon="⚖️",
    layout="wide"
)

# ---------------------------------------------------------
# SESSION STATE (DURUM YÖNETİMİ)
# ---------------------------------------------------------
if "step" not in st.session_state:
    st.session_state.step = 0
if "audit_risk" not in st.session_state:
    st.session_state.audit_risk = 20
if "tax_efficiency" not in st.session_state:
    st.session_state.tax_efficiency = 50
if "cash_flow" not in st.session_state:
    st.session_state.cash_flow = 50
if "log" not in st.session_state:
    st.session_state.log = []

# ---------------------------------------------------------
# SENARYO VERİ TABANI
# ---------------------------------------------------------
scenarios = [
    {
        "title": "Bölüm 1: Almanya Emanet Stok (Consignment) & İhracat",
        "description": (
            "Almanya'daki %100 bağlı ortaklığınız ABC GmbH deposuna 1.000.000 TL maliyetli "
            "mamul sevk edilecektir. Mallar henüz nihai müşteriye satılmamıştır. "
            "Muhasebe ve teslim modelini nasıl kurgulayacaksınız?"
        ),
        "options": [
            {
                "label": "A) Mallar Türkiye gümrüğünden çıkarken GmbH adına kesin ihracat faturası düzenleyip hasılat (601) yazmak.",
                "risk": 15,
                "efficiency": -10,
                "cash": 10,
                "feedback": (
                    "Erken hasılat ve kâr realizesi doğdu. Almanya deposunda satılmayan malın kârı "
                    "üzerinden peşin vergi ödendi; stok risk ayrımı yapılmadığı için transfer fiyatlandırması "
                    "eleştirisine açık kapı bırakıldı."
                )
            },
            {
                "label": "B) Stokları '157 Almanya Emanet Stok' hesabında izlemek; nihai satış gerçekleştikçe ihracat faturası kesmek.",
                "risk": -15,
                "efficiency": 25,
                "cash": 5,
                "feedback": (
                    "Mükemmel tercih. Hasılat, gümrük ve KDV istisnası gerçek teslimle senkronize edildi. "
                    "Çifte hasılat ve erken vergilendirme riski bertaraf edildi."
                )
            },
            {
                "label": "C) İrsaliye ile depoya gönderip faturayı doğrudan nihai müşteriye kesmek, GmbH'ye pay vermemek.",
                "risk": 40,
                "efficiency": 5,
                "cash": -15,
                "feedback": (
                    "Yüksek risk! GmbH'nin pazarlama ve depolama fonksiyonu bedelsiz bırakıldı. "
                    "Almanya'da daimi işyeri ve Türkiye'de örtülü kazanç tarhiyatı riski oluştu."
                )
            }
        ]
    },
    {
        "title": "Bölüm 2: GmbH Yıl Sonu İskontosu (Rebate / Price Adjustment)",
        "description": (
            "ABC GmbH, AB pazarındaki rekabet nedeniyle müşterilere iskonto uyguladığını belirterek "
            "ABC A.Ş.'ye 100.000 TL tutarında 'Rebate' faturası yansıtmıştır. Bu faturayı nasıl işleyeceksiniz?"
        ),
        "options": [
            {
                "label": "A) Faturayı doğrudan '770 Genel Yönetim Gideri / Pazar Danışmanlığı' altına gider kaydetmek.",
                "risk": 35,
                "efficiency": -15,
                "cash": 0,
                "feedback": (
                    "Denetimde hizmetin fiili faydası ve katma değer testi sorgulanır. Somut tevsik yoksa "
                    "gider reddedilir ve %25 Kurumlar Vergisi + Vergi Ziyaı cezası doğar."
                )
            },
            {
                "label": "B) Sözleşmedeki fiyat revizyon maddesine ve müşteri dökümüne bağlayarak 'Satış İndirimi' (Fiyat Düzeltmesi) kaydetmek.",
                "risk": -15,
                "efficiency": 20,
                "cash": 0,
                "feedback": (
                    "Doğru strateji. Önceden belirlenmiş fiyat düzeltme mekanizması ve tevsik edici müşteri "
                    "raporları ile transfer fiyatlandırması örtülü kazanç iddiası engellendi."
                )
            }
        ]
    },
    {
        "title": "Bölüm 3: Gayrimaddi Hak (Royalty) Ödemesi",
        "description": (
            "GmbH, ABC A.Ş.'ye marka/know-how gerekçesiyle %2 royalty faturası kesmek istemektedir. "
            "Ancak markanın Türkiye tescili ABC A.Ş.'ye aittir; AB tescili ise devam etmektedir."
        ),
        "options": [
            {
                "label": "A) Faturayı kabul edip Türkiye-Almanya ÇVÖA kapsamında doğrudan stopajsız/indirimli gider yazmak.",
                "risk": 45,
                "efficiency": -20,
                "cash": -10,
                "feedback": (
                    "Kritik Hata! Türkiye tescili şirketin kendisindeyken bağlı ortaklığa marka bedeli ödenemez. "
                    "Ekonomik sahiplik ve intifa hakkı kanıtlanamadığı için tarhiyat kaçınılmazdır."
                )
            },
            {
                "label": "B) GmbH'nin fiilen sağladığı bir hak tescili ve ekonomik sahipliği netleşene kadar ödemeyi reddetmek/durdurmak.",
                "risk": -20,
                "efficiency": 15,
                "cash": 15,
                "feedback": (
                    "Sağlam defans. Fiili ve hukuki dayanağı olmayan royalty ödemesi engellenerek "
                    "KVK m.11 ve m.13 kapsamında ceza riski sıfırlandı."
                )
            }
        ]
    },
    {
        "title": "Bölüm 4: Devreden KDV İadesi, KDVİRA ve Finansman Stratejisi",
        "description": (
            "İhracat ve indirimli orandan kaynaklanan yüksek tutarlı devreden KDV alacağınız bulunmaktadır. "
            "KDV Genel Uygulama Tebliği ve KDVİRA risk modelleri çerçevesinde nakit akışı ve teminat dengesini nasıl yöneteceksiniz?"
        ),
        "options": [
            {
                "label": "A) İTUS/HİS sertifikası ile İndirimli Teminat vererek nakit iadeyi derhal çekmek, teminatı süresinde YMM Raporu ile çözdürmek.",
                "risk": 5,
                "efficiency": 30,
                "cash": 40,
                "feedback": (
                    "Elit Finans Yönetimi: Şirketin güvenilirlik sertifikaları sayesinde banka kredi limitleri "
                    "bloke edilmeden (%100 yerine çok düşük teminatla) nakit girişi sağlandı; YMM raporuyla teminat çözüldü."
                )
            },
            {
                "label": "B) KDVİRA ve çapraz kontrolleri önceden tamamlayıp doğrudan YMM Raporu ile iade/mahsup talep etmek.",
                "risk": -20,
                "efficiency": 25,
                "cash": 15,
                "feedback": (
                    "Düşük Maliyet & Güvenli Süreç: Teminat mektubu komisyonu ödenmedi. Tedarikçi beyanları ve "
                    "kapasite uyumu önceden doğrulandığı için dosya vergi incelemesine takılmadan sonuçlandı."
                )
            },
            {
                "label": "C) %100 Teminat Mektubu ile parayı çekip teminat çözümünü Vergi İnceleme Raporu'na (VİR) bırakmak.",
                "risk": 45,
                "efficiency": -15,
                "cash": 20,
                "feedback": (
                    "Yüksek Risk: YMM masrafından kaçınıldı ancak dosya vergi müfettişine gitti. İnceleme bitene kadar "
                    "teminat blokeli kaldı; alt tedarikçi zincirindeki kod/SMİYB riskleri nedeniyle tarhiyat ihtimali doğdu."
                )
            },
            {
                "label": "D) İade süreçleriyle uğraşmayıp sonraki dönem KDV indirimine devretmek.",
                "risk": -10,
                "efficiency": -30,
                "cash": -35,
                "feedback": (
                    "Finansman Kaybı: Sıfır risk sağlandı ancak şirketin işletme sermayesi enflasyona karşı korunamadı."
                )
            }
        ]
    }
]

# ---------------------------------------------------------
# ARAYÜZ: BAŞLIK VE GÖSTERGELER (KPIs)
# ---------------------------------------------------------
st.title("⚖️ ABC A.Ş. — CFO & Vergi Müdürü Karar Simülatörü")
st.caption("Otomotiv Yan Sanayii Uluslararası Vergi & Maliyet Yönetimi Simülasyonu")
st.markdown("---")

st.sidebar.header("📊 Finansal & Hukuki Göstergeler")
st.sidebar.metric("İnceleme & Ceza Riski", f"%{st.session_state.audit_risk}", delta=-st.session_state.audit_risk, delta_color="inverse")
st.sidebar.metric("Vergi Optimizasyonu", f"%{st.session_state.tax_efficiency}", delta=st.session_state.tax_efficiency)
st.sidebar.metric("Likidite & Nakit Akışı", f"{st.session_state.cash_flow} Puan", delta=st.session_state.cash_flow)

# ---------------------------------------------------------
# OYUN AKIŞ MOTORU
# ---------------------------------------------------------
current_step = st.session_state.step

if current_step < len(scenarios):
    scenario = scenarios[current_step]
    
    st.subheader(scenario["title"])
    st.write(scenario["description"])
    st.write("")

    option_labels = [opt["label"] for opt in scenario["options"]]
    choice = st.radio("Kararınızı Seçiniz:", option_labels, key=f"radio_{current_step}")

    if st.button("Kararı Uygula ve İlerle ➔"):
        selected_option = next(opt for opt in scenario["options"] if opt["label"] == choice)
        
        st.session_state.audit_risk = max(0, min(100, st.session_state.audit_risk + selected_option["risk"]))
        st.session_state.tax_efficiency = max(0, min(100, st.session_state.tax_efficiency + selected_option["efficiency"]))
        st.session_state.cash_flow = max(0, min(100, st.session_state.cash_flow + selected_option["cash"]))
        
        st.session_state.log.append({
            "step": scenario["title"],
            "choice": choice,
            "feedback": selected_option["feedback"]
        })
        
        st.session_state.step += 1
        st.rerun()

else:
    st.success("🎉 Simülasyon Tamamlandı! 2026 Hesap Dönemi Kapandı.")
    st.markdown("---")
    
    if st.session_state.audit_risk > 50:
        badge = "🚨 Yüksek Riskli CFO (Vergi İncelemesi Kaçınılmaz)"
    elif st.session_state.tax_efficiency > 70 and st.session_state.audit_risk <= 25:
        badge = "🏆 Usta Vergi Stratejisti (Mükemmel Denge & Tevsik)"
    else:
        badge = "🛡️ İhtiyatlı Mali Müşavir (Düşük Risk, Dengeli Kâr)"

    st.header(badge)
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Nihai Ceza / Tarhiyat Riski", f"%{st.session_state.audit_risk}")
    c2.metric("Nihai Vergi Optimizasyonu", f"%{st.session_state.tax_efficiency}")
    c3.metric("Nihai Nakit Gücü", f"{st.session_state.cash_flow} Puan")

    st.subheader("📋 Karar Geçmişiniz ve Denetim Notları")
    for item in st.session_state.log:
        with st.expander(f"📌 {item['step']}"):
            st.markdown(f"**Tercih:** {item['choice']}")
            st.info(f"**Denetim & Mevzuat Analizi:** {item['feedback']}")

    if st.button("🔄 Simülasyonu Yeniden Başlat"):
        st.session_state.step = 0
        st.session_state.audit_risk = 20
        st.session_state.tax_efficiency = 50
        st.session_state.cash_flow = 50
        st.session_state.log = []
        st.rerun()