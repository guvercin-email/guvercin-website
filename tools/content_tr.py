#!/usr/bin/env python3
"""Turkish content for guvercin.email.

A real translation, not a machine pass: the English pages and these pages say
the same things, but each reads as if it were written in its own language.
Composed from the same helpers as content_en.py. Output goes to /tr/.

House rules: the name is always lowercase "guvercin" (never with ü, never
capitalised); headings and navigation are lowercase; calm, plain, honest.
"""
from common import *  # noqa: F401,F403

LANG = "tr"
DIR = "tr/"
LOCALE = "tr"

S = {
    "skip": "içeriğe geç",
    "home_label": "guvercin ana sayfa",
    "nav_label": "ana menü",
    "nav": [("features.html", "özellikler"), ("download.html", "indir"),
            ("open-source.html", "kaynak"), ("faq.html", "sss"),
            ("contact.html", "iletişim")],
    "github_label": "guvercin GitHub'da",
    "theme_label": "açık ve koyu tema arasında geç",
    "menu_label": "menü",
    "download": "indir",
    "try_nav": "çevrimiçi dene",
    "cta_h2": "gelen kutunu geri almaya hazır mısın?",
    "cta_p": "ücretsiz, kaynağı açık ve uygulama dışarıya hiçbir veri göndermez.",
    "cta_primary": "guvercin'i indir",
    "cta_secondary": "kaynağı oku",
    "cta_try": "istersen önce tarayıcında dene.",
    "cta_small": f"macOS · Windows · Linux — sürüm {VERSION}",
    "ps": "not:",
    "f_product": "ürün", "f_project": "proje", "f_support": "destek",
    "f_features": "özellikler", "f_download": "indir", "f_beta": "yenilikler",
    "f_changelog": "değişiklik günlüğü", "f_try": "çevrimiçi dene",
    "f_github": "github", "f_contribute": "katkıda bulun", "f_roadmap": "yol haritası",
    "f_license": "lisans", "f_faq": "sss", "f_contact": "iletişim",
    "f_bug": "hata bildir", "f_privacy": "gizlilik",
    "f_tagline": "kaynağı açık e-posta, kendi bilgisayarında.",
    "f_copyright": "© 2026 guvercin — kaynağı açık, özenle yapıldı.",
    "lang_label": "dil",
    "lang_site": "bu web sitesi",
    "lang_app": "uygulama bunları da konuşuyor",
    "lang_note": "web sitesi İngilizce ve Türkçe; uygulamanın kendisi 64 dille geliyor.",
}


# ============================================================== index.html ==
JSONLD = ""  # the structured data block lives on the English home page only

STAGE_TABS = [
    ("mail", "posta",
     "guvercin posta görünümü: solda klasör ağacı, ortada ileti listesi, sağda açık ileti",
     "V6 posta görünümü — klasik şerit menü, birleşik gelen kutusu, üç liste yoğunluğu ve okuma bölmesi yan yana."),
    ("calendar", "takvim",
     "yerleşik takvimin renkli etkinlikler içeren ay görünümü",
     "takvim başka bir sekmede değil, postanın yanında — CalDAV, Google Takvim eşitlemesi ve doğal dille hızlı eklemeyle."),
    ("contacts", "kişiler",
     "aranabilir liste ve kişi detay panelinin bulunduğu kişiler görünümü",
     "diskinde duran bir adres defteri; kişi zaman çizelgeleri, vCard içe aktarımı ve Google Kişiler eşitlemesiyle."),
    ("tasks", "görevler",
     "yan yana üç görev listesi, kimi maddeler tamamlanmış",
     "görev listeleri, onları doğuran e-postanın hemen yanında; doğal dille hızlı ekleme ve Google Görevler eşitlemesiyle."),
    ("composer", "yazma",
     "biçimlendirme şeridi, adres alanları ve iki ekli dosyası olan ayrı pencerede yazma ekranı",
     "kendi penceresine açılabilen zengin metin editörü; zamanla gönder, müsait saat ekle ve şifreli taslak kurtarmayla."),
    ("offline", "çevrimdışı",
     "internetin çevrimdışı olduğunu bildiren ağ paneli, arkasında ileti listesi hâlâ okunabilir durumda",
     "bağlantı yok mu? posta, ekler ve yerel arama çalışmaya devam eder; yeniden bağlandığında eşitleme &amp; sağlık doktoru yanında."),
]

INDEX = f"""<main id="main">

<section class="hero">
  <div class="wrap">
    <div class="hero__top">
      <div>
        <div class="hero__kicker">{folio("v" + VERSION, "bir masaüstü e-posta uygulaması")}</div>
        <h1>gelen kutun, {hl("masaüstünde")}</h1>
        <p class="lede">guvercin; macOS, Windows ve Linux için ücretsiz, kaynağı açık bir e-posta
          uygulaması — takvim, kişiler ve görevler de içinde. postan bizim değil, senin
          makinende durur.</p>
        {actions(
            btn("download.html", "ücretsiz indir", "primary", "lg", attrs='data-os-button="long"'),
            btn(TRY, "tarayıcında dene", "ink", "lg", external=True))}
        <ul class="hero__facts">
          <li>hesap yok</li><li>takip yok</li><li>abonelik yok</li>
          <li>{ext(REPO, "kaynağı oku")}</li>
        </ul>
      </div>
      <div class="hero__aside">{postmark("guvercin.email", "v" + VERSION, RELEASE_YEAR)}</div>
    </div>
    <div class="hero__stage">
      {stage(STAGE_TABS, "guvercin " + VERSION + " ekranları", "şekil")}
    </div>
  </div>
</section>

{band(sheet(folio("01", "içinde ne var"), f'''
    <h2 class="band__head">e-postanın dokunduğu her şey için tek pencere</h2>
    {contents([
        ("bütün hesapların tek yerde",
         "istediğin kadar IMAP ve SMTP hesabı için baştan tasarlanan birleşik gelen kutusu — "
         "Ctrl/Cmd+1–9 ile anında geç, tek tıkla Google veya Microsoft ile giriş yap ya da taşıma "
         "sihirbazıyla eski postalarını getir.", "features.html#mail"),
        ("postadan fazlası",
         "bir takvim, kişi zaman çizelgeli bir adres defteri ve görev listeleri — doğal dille hızlı "
         "ekleme ve yazarken müsait saat eklemeyle.",
         "features.html#calendar"),
        ("tasarımı gereği özel",
         "SQLCipher ile şifreli yerel depolama ve taslak kurtarma, çevrimdışı takip engelleme ve "
         "bağlantı temizleme, S/MIME ve OpenPGP, şifreli .guvercin-backup yedekleri. hiçbir şey "
         "bize yüklenmez.", "features.html#privacy"),
        ("senin kalır",
         "kaynağı açık, 64 dilde ve hep ücretsiz. abonelik yok, ücretli sürüm yok, yükseltilecek "
         "bir şey yok.",
         "license.html"),
    ])}'''))}

{band(f'''<div class="split">
  <div>
    {folio("02", "çevrimdışı")}
    <h2 class="mt-s">masaüstü uygulaması gibi davranan e-posta</h2>
    <p>sıfırdan çizilmiş 51 ikonlu V6 arayüzü, klasik şerit menü, üç liste yoğunluğu, klasörler
      arası konuşma dizileri, IMAP IDLE anlık eşitleme, zamanla gönder ve deneme önizlemeli canlı
      e-posta kuralları.</p>
    <p>arama yerel veritabanında çalışır; yani sinyalin olmadığı bir trende de çalışır — eşitleme
      &amp; sağlık doktoru, S/MIME ve OpenPGP, tam şifreli yedekler ve isteğe bağlı, yalnızca
      yerelde çalışan Ollama yapay zekâsıyla birlikte.</p>
    <p>{btn("features.html", "yaptığı her şeyi gör", "quiet")}</p>
  </div>
  <div class="reveal">{window("offline", "posta görünümünün üzerinde açılan ağ paneli internetin çevrimdışı olduğunu bildiriyor, ileti listesi yerel kopyadan okunmaya devam ediyor", "guvercin — çevrimdışı")}</div>
</div>''', tone="deep")}

{band(sheet(folio("03", "gizlilik"), f'''
    <p class="pull">postanı biz okuyamayız, başkası da okuyamaz.</p>
    <div class="prose mt-m">
      <p>bir guvercin bulutu yok. uygulama bilgisayarından doğrudan kendi sağlayıcına bağlanır ve
        tuttuğu her şey — iletiler, taslaklar, ekler, etkinlikler, kişiler, görevler — diskindeki
        SQLCipher ile şifreli bir veritabanında durur. izleme pikselleri çevrimdışı engellenir,
        bağlantılardaki takip parametreleri temizlenir; telemetri yok, çökme raporu yok, reklam yok
        ve açılacak bir hesap da yok.</p>
      <p>satacak bir şeyimiz yok, çünkü hiçbir şey almıyoruz.</p>
      <p>{btn("privacy.html", "gizlilik politikasını oku", "quiet")}</p>
    </div>'''), tone="cream")}

{band(sheet(folio("04", "ilk sorular"), f'''
    <h2 class="band__head">ilk sorulan sorular</h2>
    {faq([
        ("guvercin gerçekten ücretsiz mi?",
         ["evet. ücretsiz ve kaynağı açık; abonelik yok, ücretli sürüm yok, yükseltilecek bir şey "
          "yok. yapamayacağın tek şey onu satmak."]),
        ("hangi e-posta sağlayıcıları çalışıyor?",
         ["IMAP ve SMTP konuşan her sağlayıcı — Gmail, Outlook ve Hotmail, Yandex, iCloud, "
          "Fastmail, üniversiten, kendi sunucun. Google ve Microsoft hesapları tek tıkla giriş "
          "yapabilir."]),
        ("postam nerede saklanıyor?",
         ["kendi bilgisayarındaki şifreli, yerel bir veritabanında. hiçbir şey sunucularımıza "
          "ulaşmaz, çünkü sunucu diye bir şey yok."]),
    ])}
    <p class="mt-m">{btn("faq.html", "bütün sorular", "quiet")}</p>'''))}

</main>
"""

# =========================================================== download.html ==
LEDGER_HEAD = ("sistem", "gerekenler", "paket", "")
LEDGER_ROWS = [
    ("macos", "macOS", "macOS 11 veya üzeri · Apple Silicon ve Intel", DMG,
     f"{ASSET_BASE}/{DMG}", ".dmg indir"),
    ("windows", "Windows", "Windows 10 veya 11 · 64-bit", EXE,
     f"{ASSET_BASE}/{EXE}", ".exe indir"),
    ("linux", "Linux · Debian / Ubuntu", "WebKitGTK 4.1 · libsecret", DEB,
     f"{ASSET_BASE}/{DEB}", ".deb indir"),
    ("linux", "Linux · Fedora / RHEL", "WebKitGTK 4.1 · libsecret", RPM,
     f"{ASSET_BASE}/{RPM}", ".rpm indir"),
    ("linux", "Linux · her dağıtım", "çalıştırılabilir yap, sonra aç", APPIMAGE,
     f"{ASSET_BASE}/{APPIMAGE}", "AppImage indir"),
]

DOWNLOAD = f"""<main id="main">

{intro("indir", f"{hl('guvercin')}'i indir",
       "ücretsiz ve kaynağı açık. hesap yok, takip yok, şart yok.",
       actions(
           btn(LATEST_RELEASE, "guvercin'i indir", "primary", "lg", external=True,
               attrs='data-release-link data-os-button="long"'),
           btn("#packages", "bütün paketler", "quiet"),
           note=f"sürüm {VERSION} · kurmaya hazır değil misin? {ext(TRY, 'guvercin’i çevrimiçi dene')}."),
       aside=postmark("v" + VERSION, "ücretsiz", RELEASE_YEAR))}

{band(sheet(folio("01", "paketler"), f'''
    <h2 class="band__head">{VERSION} için bütün paketler</h2>
    {ledger(LEDGER_HEAD, LEDGER_ROWS)}
    <p class="small mt-s">her dosya herkese açık GitHub sürümünden geliyor. indirdiğini
      {ext(f"{ASSET_BASE}/{SHA256SUMS}", SHA256SUMS)} ile doğrulayabilirsin. yükleyici henüz kod
      imzalı olmadığı için Windows bir SmartScreen uyarısı gösterebilir — ek bilgi → yine de
      çalıştır’ı seç.</p>'''), id="packages")}

{band(sheet(folio("02", "yenilikler"), f'''
    <article class="release">
      <p class="meta release__date">v{VERSION} · {RELEASE_YEAR}</p>
      <h2>{VERSION} sürümünde neler yeni?</h2>
      <p>sıfırdan çizilmiş 51 ikonlu yenilenen V6 arayüzü ve geri gelen klasik şerit menünün yanında
        baştan tasarlanan <strong>birleşik gelen kutusu</strong>, <strong>üç liste yoğunluğu</strong>,
        <strong>zamanla gönder</strong>, yazarken <strong>müsait saat ekle</strong>,
        <strong>kişi zaman çizelgesi</strong>, takvim ve görevler için doğal dille hızlı ekleme,
        rehberli <strong>e-posta taşıma sihirbazı</strong> (Thunderbird, Apple Mail, Gmail Takeout,
        Outlook / Proton) ve <strong>eşitleme &amp; sağlık doktoru</strong>.</p>
      <p>kaputun altında: çift gönderim kilidi, çevrimdışı izleme pikseli engelleme ve takip
        bağlantısı temizleme, SQLCipher ile şifreli önbellek ve taslak kurtarma, S/MIME ve OpenPGP
        desteği, pencere başına en az yetki, daha küçük paketlerle daha hızlı açılış, Ollama ile
        geliştirilmiş yerel yapay zekâ (8K bağlam, iptal, yerel hibrit arama), Türkçe-Q ve
        uluslararası klavye kısayolları ve 64 dilde tam çeviri eşitliği.</p>
      <p>guvercin’i zaten kullanıyor musun? ayarlar → güncellemeler’den güncelle ya da yeni paketi
        eskisinin üzerine kur.</p>
      <p>{ext(LATEST_RELEASE, "yayın notları")} · {ext(f"{ASSET_BASE}/{SHA256SUMS}", SHA256SUMS)}</p>
    </article>'''), tone="deep", id="whats-new")}

{band(sheet(folio("03", "kurulum"), f'''
    <h2 class="band__head">kurulum</h2>
    <div class="cols">
      <div>
        <h3>macOS</h3>
        {steps([".dmg dosyasını aç", "guvercin'i Applications klasörüne sürükle",
                "macOS ilk açılışı engellerse "
                + ext("https://support.apple.com/tr-tr/102445", "Apple’ın kılavuzundaki")
                + " Sistem Ayarları → Gizlilik ve Güvenlik → Yine de Aç adımlarını izle."])}
      </div>
      <div>
        <h3>Windows</h3>
        {steps([".exe yükleyicisini çalıştır", "SmartScreen çıkarsa ek bilgi → yine de çalıştır’ı seç",
                "guvercin'i Başlat menüsünden aç."])}
      </div>
      <div>
        <h3>Linux</h3>
        {steps([f"<code>sudo apt install ./{DEB}</code> ya da <code>sudo dnf install ./{RPM}</code> ile kur — ya da AppImage dosyasını çalıştırılabilir yapıp aç.",
                "Secret Service’in çalıştığından ve anahtarlığının açık olduğundan emin ol."])}
      </div>
    </div>
    <h3 class="mt-l">bilgisayarının ihtiyacı olanlar</h3>
    {defs([("macOS", "macOS 11 Big Sur veya üzeri; Apple Silicon ya da Intel."),
           ("Windows", "Windows 10 veya 11, 64-bit."),
           ("Linux", "WebKitGTK 4.1 ve libsecret bulunan güncel bir 64-bit dağıtım."),
           ("hepsi", "yaklaşık 200 MB disk, artı eşitlenen postan için yer; 4 GB RAM; ilk eşitleme için bağlantı.")])}'''))}

{band(f'''<div class="split split--flip">
  <div class="reveal">{window("signin", "Google ile devam et düğmesi ve otomatik bulunan IMAP/SMTP ayarlarıyla hesap ekleme penceresi", "guvercin — hesap ekle")}</div>
  <div>
    {folio("04", "ilk açılış")}
    <h2 class="mt-s">üç adımda hesabını ekle</h2>
    {steps(["“Google ile devam et” ya da Microsoft’u seç, veya e-posta adresini yaz",
            "tarayıcında onayla ya da IMAP ve SMTP bilgilerini gir — guvercin bunları senin için bulmayı dener",
            "ilk eşitlemeyi bekle — ya da taşıma sihirbazıyla Thunderbird, Apple Mail, Gmail Takeout, Outlook veya Proton’dan aktar."])}
    <p>istediğin kadar hesap ekleyebilirsin; her biri kendi şifreli yerel veritabanını tutar ve hepsi birleşik gelen kutusunda buluşur.</p>
  </div>
</div>''', tone="deep")}

{band(sheet(folio("05", "kaynaktan"), f'''
    <h2 id="build-commands">kendin derle</h2>
    <p class="lede">kaynak herkese açık; indirdiğin uygulama, derleyebileceğin uygulamanın aynısı.</p>
    {code_block(f"git clone {REPO}.git" + chr(10) + "cd guvercin-desktop" + chr(10) + "npm install" + chr(10) + "npm run app:build", "build-commands", "kopyala")}
    <p class="small">platformun için Rust ve Tauri ön gereksinimleri gerekecek —
      {ext(README, "depodaki README")} hepsini sayıyor. {ext(RELEASES, "bütün değişiklik günlüğü")}.</p>
    <p>bir sorun mu var? <a href="mailto:support@guvercin.email">support@guvercin.email</a> adresine yaz — hepsini okuyoruz.</p>''', cls="prose-sheet"))}

</main>
"""

# =========================================================== features.html ==
def chapter(n, anchor, label, title, shot_name, alt, paragraphs, bullets=None, extra=""):
    ps_ = "".join(f"<p>{p}</p>" for p in paragraphs)
    bl = ruled(bullets) if bullets else ""
    return f"""<article class="chapter" id="{anchor}">
  <div class="chapter__head">
    <div>{folio(f"{n:02d}", label)}<h2 class="mt-s">{title}</h2></div>
    <div class="chapter__text">{ps_}</div>
  </div>
  <div class="reveal">{window(shot_name, alt, "guvercin — " + label)}</div>
  {bl}{extra}
</article>
"""


CHAPTERS = [
    ("mail", "posta", "uslu duran bir gelen kutusu", "mail",
     "klasör ağacı, ileti listesi ve okuma bölmesinin yan yana durduğu e-posta görünümü",
     ["sıfırdan çizilmiş 51 ikonlu V6 arayüzü, klasik şerit menü, baştan tasarlanan birleşik gelen "
      "kutusu ve üç liste yoğunluğu. istediğin kadar IMAP ve SMTP hesabını yan yana tut; her biri "
      "kendi yerel veritabanıyla çalışır, hepsi için bildirim alırsın ve Ctrl/Cmd+1–9 ile geçersin.",
      "tam IMAP klasör yönetimi, otomatik alıntı katlamalı sohbet görünümü, ayarlanabilir okuma "
      "bölmesi, hesap başına tema ve yazı boyutu. arama — yapılandırılmış gelişmiş arama dahil — "
      "çevrimdışıyken de çalışır."],
     ["deneme önizlemeli canlı e-posta kuralları, yerel spam ve gönderen engelleme",
      "Thunderbird, Apple Mail, Gmail Takeout, Outlook ve Proton için rehberli taşıma sihirbazı",
      ".eml ve MBOX dosyalarını doğrudan aç; iletileri .eml ya da ham RFC822 olarak dışa aktar",
      "ekler merkezi, “yanıt beklenenler” takibi ve ileti yazdırma"]),
    ("sign-in", "giriş", "Google ve Microsoft için tek tık, diğer herkes için düz IMAP", "signin",
     "elle e-posta ve parola girişinin üstünde Google ile giriş sunan hesap ekleme penceresi",
     ["rehberli kurulum ilk hesabında sana eşlik eder. Google ve Microsoft / Outlook girişleri "
      "sistem tarayıcında bir OAuth2 (XOAUTH2) PKCE akışı çalıştırır; yani parolan guvercin'e "
      "hiç yazılmaz.",
      "diğer her şey için guvercin adresinden yola çıkıp sağlayıcının sunucularını yoklar; sunucu, "
      "port ve şifrelemeyi elle değiştirebilirsin: Gmail, Outlook ve Hotmail, Yandex, iCloud, "
      "Fastmail ya da kendi sunucun."], None),
    ("composer", "yazma", "düzgün yaz", "composer",
     "biçimlendirme şeridi, adres alanları ve iki ekli dosyası olan ayrı pencerede yazma ekranı",
     ["satır içi hızlı yanıtla konunun içinde yanıtla ya da biçimlendirme şeritli zengin metin "
      "editörünü, sürükle bırak ekleri ve ayrı pencereyi kullan. zamanla gönder ile iletinin ne "
      "zaman çıkacağını seç, yazarken takviminden müsait saat ekle.",
      "taslaklar şifreli taslak kurtarmayla yerelde saklanır, çift gönderim kilidi yanlışlıkla iki "
      "kez göndermeyi önler, bekleyenler giden kutusunda sırasını bekler. Windows ve Linux'ta "
      "herhangi bir dosyaya sağ tıklayıp “guvercin ile gönder”i seç; macOS'te dosyayı pencereye "
      "sürükle."], None),
    ("calendar", "takvim", "haftan, aynı pencerede", "calendar",
     "yerleşik takvimin renkli etkinlikler içeren ay görünümü",
     ["hesap başına birden fazla takvim, kendi sunucuna CalDAV eşitlemesi, Google Takvim "
      "eşitlemesi ve .ics içe/dışa aktarımı. doğal dille hızlı eklemeyle aklındakini doğrudan yaz, "
      "müsait saat ekle ile açık aralıkları yazdığın e-postaya bırak.",
      "başka bir sekmede değil, postanın yanında durur; bütün mesele de bu."], None),
    ("contacts", "kişiler", "gerçekten senin olan bir adres defteri", "contacts",
     "aranabilir liste ve kişi detay panelinin bulunduğu kişiler görünümü",
     ["kişi listeleri ve gruplar, her kişiyle yazışma geçmişini gösteren kişi zaman çizelgeleri, "
      "vCard içe/dışa aktarımı ve Google Kişiler eşitlemesi.",
      "gönderen avatarları ileti açılırken çözülür, adresler sen yazarken tamamlanır."], None),
    ("tasks", "görevler", "postanın yanında yapılacaklar", "tasks",
     "yan yana üç görev listesi, kimi maddeler tamamlanmış",
     ["birden fazla görev listesi, doğal dille hızlı ekleme, bitenleri tek dokunuşla temizleme ve "
      "Google Görevler eşitlemesi — o e-postayla ilgili yapman gereken şey, e-postanın yanında "
      "durur."], None),
    ("offline", "çevrimdışı", "uçakta da çalışan bir e-posta uygulaması", "offline",
     "internetin çevrimdışı olduğunu bildiren ağ paneli, arkasında ileti listesi hâlâ okunabilir durumda",
     ["posta kutuları yerel bir veritabanına eşitlenir; posta, ekler, satır içi görseller ve yerel "
      "hibrit arama bağlantı olmadan da çalışır. giden posta giden kutusunda güvenle bekler, "
      "döndüğünde tekrar oynatılır.",
      "yerleşik eşitleme &amp; sağlık doktoru eşitleme sorunlarını inceleyip onarır; isteğe bağlı "
      "yerel yapay zekâ yalnızca bilgisayarındaki Ollama ile konuşur (8K bağlam, iptal edilebilir) "
      "— hiçbir bulut API'sine gitmez."], None),
    ("appearance", "görünüm", "kendine göre ayarla", "appearance",
     "açık, koyu ve sistemi izle tema kartlarının altında yazı tipi seçicisini gösteren görünüm ayarları",
     ["51 yeni ikonlu V6 görünümü, klasik şerit menü, üç liste yoğunluğu, açık veya koyu tema, "
      "sistemi izle modu ve dosyadan içe aktarabildiğin özel temalar. 64 arayüz dili tam çeviri "
      "eşitliğiyle birlikte gelir.",
      "guvercin Hanken Grotesk ile gelir; okuma yazı tipini ve boyutunu hesap başına "
      "değiştirebilirsin."],
     None),
    ("keyboard", "klavye", "her kısayol senin, değiştirebilirsin", "keyboard",
     "tuş görselleri ve anahtarlarıyla e-posta ve gezinme kısayollarını listeleyen kısayol ayarları",
     ["tek tuşluk işlemler (J/K ile gez, E ile arşivle, S ile yıldızla), G ardından I/S/D/T ile "
      "gelen kutusu, gönderilenler, taslaklar ve çöp kutusuna atla, Ctrl/Cmd+1–9 ile hesap "
      "değiştir; Türkçe-Q ve uluslararası klavye düzenleri tam desteklenir.",
      "kısayollar posta, gezinme ve sekmeler, görünüm ve yerleşim, yazma ve uygulama diye "
      "gruplanır — her biri yeniden atanabilir ya da kapatılabilir."], None),
    ("privacy", "gizlilik", "hiçbir şey görmeyelim diye tasarlandı", "privacy",
     "saklanan verinin SQLCipher ve XChaCha20 üzerinden AES-256 ile şifrelendiğini gösteren, açık konumdaki şifreleme ayarı",
     ["her veritabanı SQLCipher ile şifrelidir; önbellekteki dosyalar ve kurtarılan taslaklar "
      "XChaCha20-Poly1305 ile mühürlenir. bu kapatılamaz; anahtar işletim sisteminin "
      "anahtarlığında durur. S/MIME ve OpenPGP imzalama ve şifreleme yerleşiktir; bütün profilini "
      "şifreli .guvercin-backup olarak dışa aktarabilirsin.",
      "uzak görseller sen istemeden yüklenmez, izleme pikselleri çevrimdışı engellenir ve "
      "bağlantılardaki takip parametreleri temizlenir. pencereler en az yetkiyle çalışır; "
      "uygulamanın hiçbir yerinde telemetri, çökme raporu ya da reklam yok."], None),
]

KEYCAPS = [
    ("sonraki / önceki", ["J", "K"]), ("arşivle", ["E"]), ("yıldızla", ["S"]),
    ("gelen / gönderilen", ["G", "I / S"]), ("taslak / çöp", ["G", "D / T"]),
    ("hesap değiştir", ["Ctrl/Cmd", "1–9"]), ("yeni ileti", ["Ctrl", "N"]),
    ("yanıtla", ["Ctrl", "R"]), ("ara", ["Ctrl", "F"]), ("eşitle", ["F5"]),
    ("gönder", ["Ctrl", "Enter"]), ("ayarlar", ["Ctrl", ","]),
]

LANG_SAMPLE = ('<p class="langs mt-m">Türkçe · English · Deutsch · Français · Español · Português · '
               'Русский · Українська · Polski · Nederlands · Svenska · Norsk · العربية · فارسی · '
               'हिन्दी · বাংলা · ไทย · 日本語 · 한국어 · 中文 · …ve 44 dil daha</p>')

FEATURES_INDEX = ('<nav aria-label="bu sayfadaki bölümler"><ol class="index" data-feature-index>'
                  + "".join(f'<li><a href="#{c[0]}"><span>{c[1]}</span></a></li>' for c in CHAPTERS)
                  + "</ol></nav>")

FEATURES_BODY = "".join(
    chapter(i, c[0], c[1], c[2], c[3], c[4], c[5], c[6],
            extra=LANG_SAMPLE if c[0] == "appearance" else "")
    for i, c in enumerate(CHAPTERS, 1)
)

FEATURES = f"""<main id="main">

{intro("özellikler", f"{hl('guvercin')}'in yaptığı her şey",
       "bir posta uygulaması, bir takvim, bir adres defteri ve bir görev listesi — tek bir yerel pencerede, kendi makinende. aşağıdaki her görüntü gerçek " + VERSION + " uygulamasından.")}

{band(sheet(FEATURES_INDEX, FEATURES_BODY, cls="sheet--sticky"))}

{band(sheet(folio("", "varsayılanlar"), f'''
    <h2 class="band__head">hiçbir şeyi değiştirmezsen kısayollar</h2>
    {keycaps(KEYCAPS)}'''), tone="deep")}

</main>
"""

# ======================================================== open-source.html ==
ROADMAP = [
    ("birleşik gelen kutusu ve hesaplar arası arama", "yayınlandı", "shipped"),
    ("OpenPGP (WKD, anahtar yöneticisi, GPG) ve S/MIME", "yayınlandı", "shipped"),
    ("Microsoft / Outlook OAuth2", "yayınlandı", "shipped"),
    ("imzalı Tauri otomatik güncelleyici", "yayınlandı", "shipped"),
    ("imzalı ve noter onaylı paketler", "üzerinde çalışılıyor", "doing"),
    ("bir mobil yardımcı uygulama", "planlanıyor", "planned"),
]

OPEN_SOURCE = f"""<main id="main">

{intro("kaynak", f"{hl('kaynağı açık')}, çünkü bu senin postan",
       "e-posta, çoğu insanın sahip olduğu en kişisel arşivdir — parola sıfırlamaları, sözleşmeler, fiyatta anlaştığın konuşma, artık aramızda olmayan insanlardan mektuplar. böyle bir arşivi okuyan yazılımın kendisi de okunabilir olmalı.")}

{band(f'''<div class="repo-label">
  <div>
    <p class="repo-label__name">guvercin-email/guvercin-desktop</p>
    <p class="mb-0">Tauri, Rust ve React ile yazılmış bir masaüstü e-posta uygulaması. posta, takvim,
      kişiler ve görevler SQLite ile yerelde saklanır. her satır herkese açık; herkes bu sitenin
      söylediğini yapıp yapmadığını — ve başka bir şey yapmadığını — kontrol edebilir.</p>
  </div>
  {actions(btn(REPO, "depoyu aç", "primary", external=True),
           btn(ISSUES, "konulara göz at", "ink", external=True))}
</div>''', cls="band--tight")}

{band(sheet(folio("01", "teknoloji"), f'''
    <h2 class="band__head">dört parça, hepsi bilerek sıkıcı</h2>
    {defs([("Tauri", "yerel kabuk. uygulama başına paketlenmiş bir tarayıcı yerine tek küçük bir pencere."),
           ("Rust", "posta motoru — IMAP, SMTP ve eşitleme. başkalarının iletilerini ayrıştırırken bellek güvenliği önemlidir."),
           ("React", "arayüz. tanıdık bir katman; bir düzeltme için önce yeni bir arayüz kiti öğrenmek gerekmez."),
           ("SQLite", "SQLCipher ile şifreli yerel depolama. postan senin sahibi olduğun bir diskte, senin olan bir dosyada durur.")])}'''),
  tone="deep")}

{band(sheet(folio("02", "katkı"), f'''
    <h2 class="band__head">nasıl yardım edebilirsin</h2>
    <p class="lede">küçük, bağımsız bir projeyiz; bunların her biri gerçekten işe yarıyor.</p>
    {contents([
        ("kod yaz", "indirme sayfasındaki parçacıkla kaynaktan derle, iyi bir başlangıç konusu seç "
         "ve bir pull request aç. " + ext(CONTRIB, "katkı notları") + "."),
        ("çevir", "uygulama 64 dille geliyor; hepsi depo üzerinden katkıyla geldi. yeni bir dil, "
         + ext(LOCALES, "locales klasörüne") + " eklenen tek bir JSON dosyası demek."),
        ("bildir ve dene", "işletim sistemin, uygulama sürümün ve tekrar üretme adımlarıyla bir konu "
         "aç. " + ext(ISSUES, "konu aç") + "."),
    ])}'''), id="contribute")}

{band(sheet(folio("03", "yol haritası"), f'''
    <h2 class="band__head">yol haritası</h2>
    <p class="small">fikir verir, söz vermez — sırası kesin olmadan, bundan sonra yapmak istediklerimiz.</p>
    {status_list(ROADMAP)}
    <p>başka bir şey mi istiyorsun? {ext(ISSUES, "bir konu aç")} — yol haritası insanların istediklerini izliyor.</p>'''),
  tone="deep", id="roadmap")}

{band(sheet(folio("04", "güvenlik"), f'''
    <div class="callout">
      <h2>güvenlik bildirimi</h2>
      <p>bir açık mı buldun? ayrıntıları ve nasıl tekrar üretileceğini
        <a href="mailto:support@guvercin.email">support@guvercin.email</a> adresine yaz; herkese
        açık bir konu açmadan önce lütfen bize düzeltmeyi yayınlama şansı ver.</p>
      <p>ödül programımız yok — küçük bir projeyiz — ama istersen sürüm notlarında adın geçer.</p>
    </div>
    <div class="summary mt-m">
      <h3>üç satırda lisans</h3>
      <p>evde ya da işte, istediğin kadar, ücretsiz kullan.</p>
      <p>oku, değiştir, çatalla ve değişikliklerini aynı koşullarla paylaş.</p>
      <p>satma, ya da değerinin büyük kısmı ondan gelen ücretli bir ürün veya hizmet kurma.</p>
      <p><a href="license.html">tam lisansı oku</a></p>
    </div>'''))}

</main>
"""

# ================================================================ faq.html ==
FAQ_GROUPS = [
    ("temeller", [
        ("guvercin gerçekten ücretsiz mi?",
         ["evet. ücretsiz ve kaynağı açık; abonelik yok, ücretli sürüm yok, yükseltilecek bir şey "
          "yok. yeniden satamazsın, ama istediğin kadar kullanabilirsin."]),
        ("hangi e-posta sağlayıcıları çalışıyor?",
         ["IMAP ve SMTP konuşan her sağlayıcı — Gmail, Outlook ve Hotmail, Yandex, iCloud, Fastmail, "
          "üniversiten, kendi sunucun. Google ve Microsoft hesapları tek tıkla giriş yapabilir."]),
        ("guvercin bana bir e-posta adresi veriyor mu?",
         ["hayır. zaten sahip olduğun posta kutuları için bir istemci, bir posta sağlayıcısı değil."]),
        ("“guvercin” ne demek?",
         ["Türkçede posta taşıyan kuşun adı. marka da buradan geliyor."]),
        ("geliştirme ne aşamada?",
         [f"sürüm {VERSION} erken bir sürüm. yapan insanlar her gün kullanıyor, ama pürüzler bekle ve "
          "lütfen bildir."]),
    ]),
    ("gizlilik ve güvenlik", [
        ("postam nerede saklanıyor?",
         ["kendi bilgisayarındaki SQLCipher ile şifreli, yerel bir veritabanında. hiçbir şey "
          "sunucularımıza ulaşmaz, çünkü sunucu diye bir şey yok."]),
        ("analitik topluyor musunuz?",
         ["masaüstü uygulaması kullanım veya çökme verisi toplamaz. bu site, yalnızca onay "
          "penceresinde izin verirsen sayfa görüntülemelerini saymak için Google Analytics 4 "
          "kullanır."]),
        ("parolam güvende mi?",
         ["kimlik bilgileri ve OAuth jetonları SQLCipher ile şifreli yerel veritabanında tutulur, "
          "hiçbir zaman düz metin olarak değil; anahtar işletim sisteminin anahtarlığında durur. "
          "Google ya da Microsoft girişinde uygulama parolanı hiç görmez."]),
        ("gönderenler e-postalarını açtığımı anlayabilir mi?",
         ["hayır — uzak görseller sen yüklemeyi seçene kadar tutulur, izleme pikselleri çevrimdışı "
          "engellenir ve bağlantılardaki takip parametreleri sen açmadan temizlenir."]),
        ("yerel yapay zekâ postamı buluta gönderiyor mu?",
         ["hayır. yapay zekâ özellikleri isteğe bağlıdır ve yalnızca kendi bilgisayarındaki yerel "
          "Ollama örneğiyle konuşur. hiç açmazsan hiçbir şey çalışmaz."]),
        ("uygulamayı kaldırırsam verilerime ne olur?",
         ["ayarlarda düzgün bir kaldırma akışı var; yerel verinin silinmesini mi, ileride yeniden "
          "kurulum için saklanmasını mı istediğini sorar."]),
    ]),
    ("kurulum ve kullanım", [
        ("çevrimdışı çalışıyor mu?",
         ["evet. eşitlenmiş posta, ekler ve arama bağlantı olmadan çalışır; yaptığın her şey yeniden "
          "bağlandığında tekrar oynatılır."]),
        ("postamı başka bir uygulamadan taşıyabilir miyim?",
         ["evet. yerleşik taşıma sihirbazı Thunderbird, Apple Mail, Gmail Takeout, Outlook ve "
          "Proton'dan aktarımda adım adım rehberlik eder; istersen MBOX ve .eml dosyalarını da "
          "doğrudan içe aktarabilirsin."]),
        ("macOS geliştiricinin doğrulanamadığını söylüyor.",
         ["ilk açma denemesinden sonra Sistem Ayarları → Gizlilik ve Güvenlik → Yine de Aç yolunu "
          "izle."]),
        ("Windows bir SmartScreen uyarısı gösteriyor.",
         ["ek bilgi, sonra yine de çalıştır’ı seç. yükleyici henüz kod imzalı değil."]),
        ("Linux'ta kullanabilir miyim?",
         ["evet, .deb, .rpm ya da AppImage paketiyle. WebKitGTK ve libsecret gerekiyor; çoğu "
          "masaüstünde zaten var."]),
        ("önceki sürümden nasıl yükseltirim?",
         ["guvercin’den çık ve yeni paketi eskisinin üzerine kur (ya da AppImage dosyasını değiştir). "
          "istersen öncesinde şifreli bir .guvercin-backup profil yedeği alabilirsin."]),
        ("guvercin'i işte kullanabilir miyim?",
         ["evet, kurum içi kullanım için. yapamayacağın tek şey onu satmak ya da üzerine ücretli bir "
          "hizmet kurmak."]),
        ("guvercin'i varsayılan posta uygulamam nasıl yaparım?",
         ["ilk açılışta bunu öneriyor, sonrasında ayarlardan değiştirebilirsin — ondan sonra mailto: "
          "bağlantıları bir yazma penceresi açar."]),
        ("klavye kısayollarını değiştirebilir miyim?",
         ["hepsini, tek tek, ayarlardan."]),
        ("mobil uygulama var mı?",
         ["bugün yok. yol haritasında bir yardımcı uygulama var, fazlası değil."]),
        ("nasıl hata bildiririm ya da özellik isterim?",
         [f'{ext(ISSUES, "GitHub")} üzerinde bir konu aç, ya da işletim sistemini, uygulama sürümünü '
          've bozulmadan önce ne yaptığını yazarak '
          '<a href="mailto:support@guvercin.email">support@guvercin.email</a> adresine yaz.']),
    ]),
]

FAQ_BODY = "".join(
    f'<div class="qa-group">{sheet(folio(f"{i:02d}", t), faq(items))}</div>'
    for i, (t, items) in enumerate(FAQ_GROUPS, 1)
)

FAQ = f"""<main id="main">

{intro("sss", f"sorular ve {hl('yanıtlar')}",
       "insanların kurmadan önce ve kurduktan sonra sorduğu şeyler. sorun burada yoksa bize yaz — o adresi bir insan okuyor.")}

{band(FAQ_BODY)}

{band(sheet(folio("", "hâlâ takıldın mı"), f'''
    <h2 class="band__head">hâlâ yardım mı lazım?</h2>
    <div class="envelopes">
      {envelope("kime", "support@guvercin.email", "konu", "guvercin ile ilgili yardım",
                "işletim sistemin ve uygulama sürümünle yaz. hepsini okuyoruz.")}
      {envelope("kime", ISSUES, "konu", "bir hata",
                "tekrar üretme adımlarıyla bir konu aç; doğrudan düzeltebilecek insanlara gider.")}
    </div>'''), tone="deep")}

</main>
"""

# ============================================================ contact.html ==
CONTACT = f"""<main id="main">

{intro("iletişim", f"bize {hl('ulaş')}",
       "küçük, bağımsız bir proje; gerçek e-postayla ulaşabilirsin. birkaç dakika değil, birkaç gün içinde yanıt bekle.")}

{band(sheet(folio("01", "adresler"), f'''
    <h2 class="visually-hidden">bize ulaşma yolları</h2>
    <div class="envelopes">
      {envelope("kime", "hello@guvercin.email", "konu", "genel ve iş birlikleri",
                "proje hakkında sorular, basın, iş birlikleri.")}
      {envelope("kime", "support@guvercin.email", "konu", "destek ve hata bildirimi",
                "kurulum sorunu, bağlanmayan bir hesap, çöken bir şey. işletim sistemini ve uygulama sürümünü yazarsan daha hızlı yanıt alırsın.",
                "güvenlik sorunları da buraya — düzeltme çıkana kadar lütfen herkese açık bir konu açma.")}
      {envelope("kime", ISSUES, "konu", "geliştiriciler",
                "özellik istekleri, yamalar ve herkese açık konuşulması daha iyi olan her şey.",
                ext(DISCUSSIONS, "GitHub Discussions") + " da açık.")}
    </div>'''), cls="band--tight")}

{band(sheet(folio("02", "yazmadan önce"), f'''
    <div class="prose">
      {ruled([
          '<a href="faq.html">sss</a> sayfasına bak — kurulum sorularının çoğu orada yanıtlanıyor.',
          ext(ISSUES, "açık konulara") + " bak, belki biri zaten bildirmiştir.",
          "işletim sistemini ve guvercin sürümünü yaz; ayarlar → hakkında bölümünde bulabilirsin.",
      ])}
      <p class="small">bu sayfada iletişim formu yok, çünkü onu alacak bir sunucu yok. gönderdiğin
        hiçbir şey bir gelen kutusundan başka yere gitmiyor.</p>
    </div>'''), tone="deep")}

</main>
"""

# ============================================================ privacy.html ==
PRIVACY_TOC = [
    ("app", "uygulama"), ("third-parties", "üçüncü taraflar"),
    ("analytics", "analitik ve telemetri"), ("website", "web sitesi"),
    ("email", "e-posta"), ("children", "çocuklar"), ("rights", "hakların"),
    ("changes", "değişiklikler"),
]

PRIVACY = f"""<main id="main">

{intro("gizlilik", f"{hl('gizlilik')} politikası",
       "kısacası: guvercin'in sunucusu yok, dolayısıyla toplayabileceğimiz bir şey de yok. bu sayfa bunu ayrıntılı anlatıyor.",
       '<p class="meta">son güncelleme 11 Aralık 2026</p>')}

{band(sheet(
    '<nav aria-label="bu sayfada"><ul class="toc">'
    + "".join(f'<li><a href="#{a}">{l}</a></li>' for a, l in PRIVACY_TOC) + "</ul></nav>",
    '''<div class="prose legal">
    <p>guvercin kaynağı açık bir masaüstü e-posta uygulamasıdır. bu politika hem guvercin.email
      web sitesini hem de masaüstü uygulamasını kapsar.</p>

    <h2 id="app">uygulama</h2>
    <p>guvercin tamamen kendi bilgisayarında çalışır. iletilerin, taslakların, eklerin, takvim
      etkinliklerin, kişilerin ve görevlerin cihazındaki SQLCipher ile şifreli yerel bir
      veritabanında saklanır; önbellekteki dosyalar ve kurtarılan taslaklar XChaCha20-Poly1305 ile
      mühürlenir. hesap kimlik bilgilerin ve OAuth jetonların da hiçbir zaman düz metin olarak
      değil, bu şifreli veritabanının içinde tutulur; veritabanı anahtarı işletim sisteminin
      anahtarlığında durur. hiçbir sunucu, hesap ya da bulut depolama işletmiyoruz — verilerin bize
      hiçbir zaman yüklenmez, çünkü gidebileceği bir yer yok.</p>

    <h2 id="third-parties">üçüncü taraflar</h2>
    <p>bir hesap eklediğinde uygulama, bilgisayarından doğrudan kendi e-posta, takvim veya kişi
      sağlayıcına bağlanır (örneğin Gmail, Outlook, Yandex ya da kendi IMAP/SMTP veya CalDAV
      sunucun). bu bağlantılar ilgili sağlayıcının gizlilik politikasına tabidir. iletilerin
      içindeki uzak görseller sen yüklemeyi seçene kadar hiç çekilmez; izleme pikselleri çevrimdışı
      engellenir ve bağlantılardaki takip parametreleri yerelde temizlenir. isteğe bağlı yapay zekâ
      özellikleri yalnızca kendi bilgisayarındaki yerel Ollama örneğine bağlanır. gönderen
      avatarları üçüncü taraf servislerden istenebilir ve ayarlardan kapatılabilir. bir e-postadaki
      bağlantıyı açmak onu kendi tarayıcında açar.</p>

    <h2 id="analytics">analitik ve telemetri</h2>
    <p>uygulama hiçbir analitik, kullanım istatistiği veya çökme telemetrisi toplamaz ve içinde
      reklam ya da takip kodu bulunmaz. güncelleme sunabilmek için günde bir kez GitHub'dan en yeni
      sürümü listeleyen küçük bir dosya ister; bu istek sen ya da postan hakkında hiçbir bilgi
      taşımaz ve ayarlar → genel altından kapatılabilir.</p>

    <h2 id="website">web sitesi</h2>
    <p>guvercin.email statik bir sitedir. yalnızca onay penceresinde “izin ver” seçersen Google
      Analytics 4, IP anonimleştirmesi açık olarak sayfa görüntülemelerini ve tahmini tekil
      ziyaretçi sayısını ölçer; Google bu durumda kullanım ve cihaz verilerini kendi gizlilik
      koşullarına göre işleyebilir. “hayır, teşekkürler” dersen ya da pencereyi yanıtlamazsan
      Google’dan hiçbir şey yüklenmez. tercihin tarayıcında saklanır; <button type="button"
      class="btn btn--ghost" data-consent-reset>analitik tercihini değiştir</button>. tema ve dil
      tercihin de tarayıcında saklanır. barındırma sağlayıcımız güvenlik ve güvenilirlik için
      standart sunucu günlükleri (IP adresi, tarayıcı türü, istenen sayfa) tutabilir. indirmeler
      GitHub üzerinden sunulur; bir sürüm indirdiğinde GitHub'ın kendi gizlilik politikası
      geçerlidir.</p>

    <h2 id="email">e-posta</h2>
    <p><a href="mailto:hello@guvercin.email">hello@guvercin.email</a> veya
      <a href="mailto:support@guvercin.email">support@guvercin.email</a> adresine yazarsan,
      iletini ve adresini yalnızca sana yanıt vermek ve konunun kaydını tutmak için gereken süre
      boyunca saklarız; hiçbir zaman pazarlama için kullanmayız.</p>

    <h2 id="children">çocuklar</h2>
    <p>guvercin 13 yaşın altındaki çocuklara yönelik değildir.</p>

    <h2 id="rights">hakların</h2>
    <p>hakkında hiçbir kişisel veri tutmadığımız için dışa aktaracağımız veya sileceğimiz bir şey
      yok — verilerin zaten kendi elinde, kendi diskinde. bize yazdıysan ve o yazışmanın
      silinmesini istiyorsan, söyle, sileriz.</p>

    <h2 id="changes">değişiklikler</h2>
    <p>bu politika değişirse yukarıdaki tarih güncellenir ve değişiklik web sitesinin herkese açık
      depo geçmişinde görünür olur.</p>

    <p>sorular: <a href="mailto:hello@guvercin.email">hello@guvercin.email</a></p>
    </div>''', cls="sheet--sticky"))}

</main>
"""

# ============================================================ license.html ==
LICENSE = f"""<main id="main">

{intro("lisans", hl("lisans"),
       "kullanması serbest, okuması serbest, değiştirmesi serbest — satması değil.")}

{band(sheet(folio("", "kısaca"), f'''<div class="prose legal">
    <div class="summary">
      <p><strong>guvercin, Commons Clause koşuluyla birlikte Apache License 2.0 altında
        lisanslanmıştır.</strong></p>
      <p><strong>yapabileceklerin:</strong> evde ya da işte ücretsiz kullanmak; kaynağı okumak,
        incelemek ve değiştirmek; çatallamak ve değişikliklerini paylaşmak; aynı koşullarla yeniden
        dağıtmak.</p>
      <p><strong>yapamayacakların:</strong> yazılımı satmak, yeniden satmak, karşılığında abonelik
        ücreti almak ya da değerinin büyük kısmı ondan gelen ücretli bir ürün veya hizmet sunmak.</p>
    </div>

    <h2>sözcükler hakkında dürüst bir not</h2>
    <p>Commons Clause, Apache 2.0'ın üzerine eklenmiş ek bir koşuldur. bu yüzden guvercin, OSI
      onaylı açık kaynak değil, kaynağı erişilebilir bir yazılımdır. bu sitede “kaynağı açık”
      dememizin sebebi bu: kaynak herkese açık ve kendin derleyebilirsin, ama OSI anlamında açık
      kaynak değil.</p>

    <h2>telif</h2>
    <p>copyright (c) 2026 Hidayet Erdem / guvercin / Herdem.</p>

    <h2>üçüncü taraf bildirimleri</h2>
    <p>uygulama, Hanken Grotesk yazı tipini SIL Open Font License altında dağıtır. bağımlılıkların
      geri kalanının lisansları depoda listelenmiştir.</p>

    {actions(btn(LICENSE_FILE, "tam lisans metnini oku", "ink", external=True))}
    </div>'''))}

</main>
"""

# ================================================================ 404.html ==
NOTFOUND = f"""<main id="main">
<section class="lost">
  <div class="wrap">
    <div class="lost__grid">
      {stamp("göndericiye iade", "lg")}
      <div>
        {folio("404", "adres bulunamadı")}
        <h1 class="mt-s">bu sayfa {hl("uçup gitmiş")}</h1>
        <p class="lede">kuş o adresi bulamadı. olur böyle şeyler.</p>
        {actions(btn("index.html", "ana sayfaya dön", "primary", "lg"),
                 btn("download.html", "guvercin'i indir", "ink", "lg"))}
      </div>
    </div>
  </div>
</section>
</main>
"""


PAGES = [
    ("index.html",
     "guvercin — macOS, Windows ve Linux için ücretsiz e-posta uygulaması",
     "macOS, Windows ve Linux için ücretsiz, kaynağı açık e-posta uygulaması. posta, takvim, kişiler ve görevler tek uygulamada, kendi bilgisayarında kalır.",
     "index.html", INDEX, JSONLD, True),
    ("download.html",
     "guvercin'i indir — macOS, Windows ve Linux",
     "guvercin'i macOS, Windows veya Linux için ücretsiz indir. .dmg, .exe, .deb ve .rpm paketleri, "
     "kurulum adımları, sistem gereksinimleri ve kaynaktan derleme.",
     "download.html", DOWNLOAD, "", True),
    ("features.html",
     "özellikler — guvercin",
     "posta, takvim, kişiler, görevler, çevrimdışı eşitleme, 64 dil ve değiştirilebilir kısayollar, "
     "tek bir yerel pencerede. guvercin ne yapar, gör ve ücretsiz indir.",
     "features.html", FEATURES, "", True),
    ("open-source.html",
     "kaynak kodu — guvercin",
     "guvercin'in kaynağı herkese açık: Tauri, Rust, React ve SQLite. depoyu, yol haritasını ve "
     "nasıl katkıda bulunabileceğini gör, sonra ücretsiz indir.",
     "open-source.html", OPEN_SOURCE, "", True),
    ("faq.html",
     "sss ve destek — guvercin",
     "guvercin hakkında yanıtlar: ücreti, hangi sağlayıcıların çalıştığı, postanın nerede saklandığı, "
     "macOS, Windows ve Linux kurulumu ve nasıl yardım alacağın.",
     "faq.html", FAQ, "", True),
    ("contact.html",
     "iletişim — guvercin",
     "guvercin projesine e-postayla ulaş: genel sorular, destek ve hata bildirimi, ya da herkese "
     "açık konuşulacak her şey için GitHub. form yok, takip yok.",
     "contact.html", CONTACT, "", True),
    ("privacy.html",
     "gizlilik politikası — guvercin",
     "guvercin'in sunucusu, hesabı ve telemetrisi yok; dolayısıyla toplayacağımız bir şey de yok. "
     "uygulamanın ve bu sitenin verini nasıl ele aldığını oku.",
     "privacy.html", PRIVACY, "", False),
    ("license.html",
     "lisans — guvercin",
     "guvercin, Commons Clause koşuluyla Apache License 2.0 altındadır: evde ya da işte ücretsiz "
     "kullanılır, okunur ve değiştirilir, ama satılamaz.",
     "license.html", LICENSE, "", False),
    ("404.html",
     "sayfa bulunamadı — guvercin",
     "guvercin.email üzerinde böyle bir sayfa yok. ana sayfaya dön, ya da macOS, Windows ve Linux "
     "için ücretsiz ve kaynağı açık guvercin e-posta uygulamasını indir.",
     "404.html", NOTFOUND, '<meta name="robots" content="noindex">\n', False),
]
