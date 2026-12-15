# -*- coding: utf-8 -*-
"""All user-visible texts of Mericigo 11 live here, in Turkish ("tr") and English ("en").
Use T("key", **values) everywhere instead of hard-coded strings."""

_current = ["tr"]
# Rename.exe (fake virus) puts random app names here; cleared by a reset
OVERRIDES = {}

STRINGS = {
    "tr": {
        # ---- lists
        "_months": ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"],
        "_days": ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"],
        "_days_short": ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"],

        # ---- apps
        "app_explorer": "Dosya Gezgini", "app_browser": "Tarayıcı", "app_settings": "Ayarlar",
        "app_installer": "Kurulum", "app_calculator": "Hesap Makinesi", "app_notepad": "Not Defteri",
        "app_paint": "Paint", "app_clock": "Saat", "app_calendar": "Takvim", "app_music": "Müzik Çalar",
        "app_snake": "Yılan", "app_minesweeper": "Mayın Tarlası", "app_tictactoe": "XOX",
        "app_taskmgr": "Görev Yöneticisi", "app_terminal": "Terminal", "app_weather": "Hava Durumu",
        "desc_calculator": "Dört işlem, karekök, yüzde ve daha fazlası. Klavyeyle de çalışır.",
        "desc_notepad": "Metin yaz, Belgeler'e kaydet ve sonra yeniden aç.",
        "desc_paint": "Fırça, silgi, çizgi, şekiller, kova ve 20 renkle çizim yap.",
        "desc_clock": "Analog saat, kronometre (tur kaydı) ve alarmlı zamanlayıcı.",
        "desc_calendar": "Aylık takvim. Günlere not ekle, yaklaşan etkinlikleri gör.",
        "desc_music": "Çalma listesi ve görselleştiricili (sahte) müzik çalar.",
        "desc_snake": "Klasik yılan oyunu. Elmaları ye, rekoru kır!",
        "desc_minesweeper": "Mayınlara basmadan tüm kareleri aç. Kolay ve orta seviye.",
        "desc_tictactoe": "Bilgisayara karşı ya da iki kişilik XOX.",
        "desc_taskmgr": "Açık pencereleri, CPU ve bellek kullanımını gör, görevleri sonlandır.",
        "desc_terminal": "help, dir, cls, echo, shutdown gibi komutlar içeren komut satırı.",
        "desc_weather": "Şehirler için anlık durum, saatlik grafik ve 7 günlük tahmin.",

        # ---- common buttons
        "btn_next": "İleri", "btn_back": "Geri", "btn_ok": "Tamam", "btn_cancel": "İptal",
        "btn_save": "Kaydet", "btn_yes": "Evet", "btn_no": "Hayır", "btn_install": "Yükle",
        "btn_finish": "Son",

        # ---- boot
        "restarting": "Yeniden başlatılıyor", "shutting_down": "Kapatılıyor",
        "boot_reset_btn": "Sıfırla", "boot_reset_hint": "Sıfırlamak için R'ye bas",
        "rst_title": "Bu bilgisayar sıfırlansın mı?",
        "rst_body": "Tüm uygulamalar, dosyalar ve kullanıcı verileri silinecek.",
        "rst_go": "Sıfırla", "rst_progress": "Bu bilgisayar sıfırlanıyor... {pct} tamamlandı",
        "rst_dont_off": "Bilgisayarınızı kapatmayın",

        # ---- setup
        "setup_lang_title": "Dilinizi seçin", "setup_lang_sub": "Kurulum ve sistemin tamamı bu dilde olacak. Daha sonra Ayarlar'dan değiştirebilirsiniz.",
        "setup_region_title": "Bu doğru ülke veya bölge mi?", "setup_region_sub": "Bölgenizi seçin.",
        "setup_name_title": "Bu bilgisayarı kim kullanacak?", "setup_name_sub": "Bir kullanıcı adı girin.",
        "setup_pw_title": "Hatırlaması kolay bir parola oluşturun", "setup_pw_sub": "Parolayı iki kez girin. Kilit ekranında bu parola istenecek.",
        "setup_avatar_title": "Profil resminizi seçin", "setup_avatar_sub": "Hesabınız için bir renk seçin.",
        "avatar_hint": "Bu renk kilit ekranında ve Başlat menüsünde görünür.",
        "ph_username": "Kullanıcı adı", "ph_password": "Parola", "ph_password2": "Parolayı onaylayın",
        "ph_current_pw": "Geçerli parola", "ph_new_pw": "Yeni parola",
        "pw_match": "Parolalar eşleşiyor", "pw_nomatch": "Parolalar eşleşmiyor",
        "err_name_empty": "Lütfen bir kullanıcı adı girin.", "err_pw_empty": "Lütfen bir parola girin.",
        "err_pw_mismatch": "Parolalar eşleşmiyor. Tekrar deneyin.",
        "load_1": "Merhaba", "load_2": "Her şey hazırlanıyor...", "load_3": "Neredeyse hazır",
        "load_dont_turn_off": "Bilgisayarınızı kapatmayın",
        "region_TR": "Türkiye", "region_US": "Amerika Birleşik Devletleri", "region_GB": "Birleşik Krallık",
        "region_DE": "Almanya", "region_FR": "Fransa", "region_AZ": "Azerbaycan", "region_NL": "Hollanda",
        "region_JP": "Japonya",
        "readme_name": "beni_oku.txt",
        "readme_body": "Mericigo 11'e hoş geldin, {name}!\n\n- Masaüstündeki Tarayıcı'yı aç ve yer imlerindeki download.app'e tıkla.\n- İstediğin uygulamayı indir (1 sn) ya da \"Tümünü İndir\"e bas (30 sn).\n- İndirilenler klasöründeki .exe dosyasına çift tıkla ve kurulumu tamamla.\n- Win+L veya Ctrl+L ile kilitle, F11 veya Alt+Enter ile tam ekran yap.\n\nHer şey sanaldır: gerçek internete bağlanılmaz, gerçek .exe oluşturulmaz.",

        # ---- lock
        "lock_hint": "Oturum açmak için tıklayın veya bir tuşa basın",
        "wrong_password": "Parola yanlış. Yeniden deneyin.", "welcome": "Hoş geldiniz",
        "signin_esc": "Kilit ekranına dönmek için Esc",

        # ---- desktop
        "start_search": "Uygulama ara", "start_pinned": "Sabitlenmiş", "start_results": "Sonuçlar",
        "start_noresults": "Sonuç bulunamadı", "start_tip": "İpucu: Tarayıcı'yı açıp download.app'ten 12 uygulama indirebilirsiniz.",
        "power_lock": "Kilitle", "power_shutdown": "Kapat", "power_restart": "Yeniden başlat",
        "notif_title": "Bildirimler", "notif_clear": "Tümünü temizle", "notif_none": "Yeni bildirim yok",
        "ctx_open": "Aç", "ctx_delete": "Sil", "ctx_uninstall": "Kaldır", "ctx_new_txt": "Yeni metin belgesi",
        "ctx_refresh": "Yenile", "ctx_personalize": "Kişiselleştir", "ctx_settings": "Ayarlar",
        "new_txt_name": "Yeni Metin Belgesi.txt", "wifi_fake": "Mericigo-WiFi'ye bağlı (sanal)",
        "installed_title": "Yükleme tamamlandı", "installed_body": "{name} masaüstüne ve Başlat menüsüne eklendi.",
        "uninstalled_title": "Uygulama kaldırıldı", "uninstalled_body": "{name} kaldırıldı.",
        "not_installed_title": "Uygulama yüklü değil", "not_installed_body": "{name} uygulamasını download.app'ten indirin.",
        "no_app_title": "Uygun uygulama yok", "no_app_txt": "Metin dosyalarını açmak için download.app'ten Not Defteri'ni indirin.",
        "crash_title": "Uygulama yanıt vermiyor", "crash_body": "{name} kapatıldı.",

        # ---- downloads
        "dl_panel_title": "İndirmeler", "dl_open_folder": "Klasörü aç", "dl_completed": "Tamamlandı",
        "dl_status": "%{pct}  •  {sec} sn kaldı", "dl_files": "{done} / {n} dosya",
        "dl_all_label": "Tüm uygulamalar ({n})", "dl_done_title": "İndirme tamamlandı",
        "dl_done_one": "{name} İndirilenler klasörüne kaydedildi.", "dl_done_all": "{n} dosya İndirilenler klasörüne kaydedildi.",
        "dl_sec_left": "{sec} sn kaldı", "dl_queued": "Sırada",

        # ---- browser
        "bm_home": "Ana sayfa", "bm_news": "Haberler", "bm_help": "Yardım",
        "page_home": "Yeni sekme", "page_news": "Mericigo Haber", "page_help": "Mericigo 11 Yardım",
        "page_search": "{q} - Arama", "page_error_tab": "Siteye ulaşılamıyor",
        "home_search_ph": "Merisearch'te ara veya adres yaz", "home_offline_note": "Bu tarayıcı gerçek internete bağlanmaz. Tüm siteler sanaldır.",
        "search_results_for": "\"{q}\" için sonuçlar",
        "search_dl_desc": "12 ücretsiz uygulama: Hesap Makinesi, Not Defteri, Paint, oyunlar ve daha fazlası. Tek tıkla indir.",
        "search_help_desc": "Mericigo 11 kullanım kılavuzu, klavye kısayolları ve ipuçları.",
        "search_news_desc": "Mericigo dünyasından son dakika (sahte) haberleri.",
        "err_title": "Bu siteye ulaşılamıyor", "err_body": "{site} bulunamadı. Mericigo 11 gerçek internete bağlanmaz; yalnızca sanal siteler açılabilir: download.app, news.mericigo, help.mericigo.",
        "dl_tagline": "Mericigo 11 için uygulama mağazası", "dl_all_apps": "Tüm uygulamalar",
        "dl_count": "{n} uygulama  •  Hepsi ücretsiz ve sanal", "dl_meta": "Sürüm {v}  •  Mericigo Studio",
        "dl_btn_download": "İndir", "dl_btn_install": "Yükle", "dl_btn_installed": "Yüklendi",
        "dl_time_one": "~ 1 sn", "dl_all_title": "Hepsini bir kerede indir",
        "dl_all_body": "{n} uygulamanın tamamını tek seferde indir. Yaklaşık 30 saniye sürer; dosyalar indikçe İndirilenler klasörüne düşer.",
        "dl_btn_all": "Tümünü İndir", "dl_footer": "Tüm indirmeler sanaldır. Gerçek internete bağlanılmaz, gerçek .exe dosyası oluşturulmaz.",
        "news_1_t": "İstanbul'da hafta sonu güneşli geçecek", "news_1_b": "Sanal meteoroloji uzmanları, piksel bulutlarının şehirden uzaklaştığını açıkladı.",
        "news_2_t": "Müzik Çalar'ın yeni listesi rekor kırdı", "news_2_b": "\"Bosphorus Breeze\" bu hafta en çok dinlenen sahte şarkı oldu.",
        "news_3_t": "Yılan şampiyonası başlıyor", "news_3_b": "Katılımcılar duvarlara çarpmadan en uzun yılanı yetiştirmeye çalışacak.",
        "news_4_t": "download.app 12 uygulamaya ulaştı", "news_4_b": "Mağaza artık tek tıkla tüm uygulamaların indirilmesini destekliyor.",
        "news_5_t": "Takvim uygulamasıyla planlı yaşam", "news_5_b": "Kullanıcılar günlere not ekleyerek hiçbir doğum gününü kaçırmıyor.",
        "news_6_t": "Paint sanatçıları sergi açtı", "news_6_b": "Kova aracıyla boyanan eserler Mericigo galerisinde.",
        "help_1": "Tarayıcı'daki download.app yer imine tıklayarak uygulama indirebilirsiniz. Tek uygulama 1 saniyede, tümü 30 saniyede iner.",
        "help_2": "İndirilenler klasöründeki .exe dosyasına çift tıklayın; kurulum sihirbazında İleri → Yükle → Son adımlarını izleyin.",
        "help_3": "Win+L veya Ctrl+L bilgisayarı kilitler. (Gerçek Windows, Win+L'yi kendisi yakalayabilir; o zaman Ctrl+L kullanın.)",
        "help_4": "F11 veya Alt+Enter tam ekranı açar/kapatır (Ayarlar → Ekran ve Başlat menüsünde de var). Win tuşu Başlat menüsünü açar, Win+D masaüstünü gösterir.",
        "help_5": "Pencereleri başlık çubuğundan sürükleyin; ekranın üstüne bırakırsanız ekranı kaplar. Sağ alt köşeden boyutlandırabilirsiniz.",
        "help_6": "Masaüstü simgelerini sürükleyip taşıyabilir, çift tıklayarak açabilirsiniz. Sağ tık menüsünden yeni metin belgesi oluşturun.",
        "help_7": "Ayarlar'dan dil, duvar kâğıdı, açık/koyu tema, kullanıcı adı ve parola değiştirilebilir.",
        "help_8": "Ayarlar → Sistem → Bu bilgisayarı sıfırla, her şeyi silip kurulum ekranına döner.",
        "help_9": "Görev Yöneticisi açık pencereleri kapatabilir, Terminal'de help yazarak komutları görebilirsiniz.",

        # ---- installer
        "inst_title": "{name} Kurulumu",
        "inst_welcome": "{name} Kurulum Sihirbazına hoş geldiniz",
        "inst_welcome_body": "Bu sihirbaz {name} uygulamasını Mericigo 11'e yükleyecek. Devam etmek için İleri'ye tıklayın.",
        "inst_ready": "Yüklemeye hazır", "inst_ready_body": "{name} aşağıdaki konuma yüklenecek. Başlatmak için Yükle'ye tıklayın.",
        "inst_location": "Hedef klasör", "inst_space": "Gereken alan: {mb} MB (sanal)",
        "inst_installing": "{name} yükleniyor...", "inst_s1": "Dosyalar çıkarılıyor...", "inst_s2": "Bileşenler kaydediliyor...",
        "inst_s3": "Kısayollar oluşturuluyor...", "inst_s4": "Son dokunuşlar...",
        "inst_done": "Kurulum tamamlandı", "inst_done_body": "{name} başarıyla yüklendi. Masaüstünde ve Başlat menüsünde bulabilirsiniz.",
        "inst_launch": "{name} uygulamasını şimdi başlat",

        # ---- explorer
        "folder_Desktop": "Masaüstü", "folder_Documents": "Belgeler", "folder_Downloads": "İndirilenler",
        "this_pc": "Bu bilgisayar", "quick_access": "Hızlı erişim", "col_name": "Ad", "col_type": "Tür", "col_size": "Boyut",
        "type_exe": "Uygulama kurulumu", "type_txt": "Metin belgesi", "folder_empty": "Bu klasör boş.",
        "items_count": "{n} öğe", "exp_new_txt": "Yeni metin", "exp_open": "Aç", "exp_delete": "Sil",
        "exp_hint_exe": "Kurmak için .exe dosyasına çift tıklayın", "delete_title": "Dosyayı sil",
        "delete_body": "\"{name}\" kalıcı olarak silinsin mi?",

        # ---- settings
        "set_system": "Sistem", "set_personal": "Kişiselleştirme", "set_apps": "Uygulamalar",
        "set_accounts": "Hesaplar", "set_language": "Saat ve dil", "local_account": "Yerel hesap",
        "set_version": "Sürüm 24H2 (sanal)", "set_specs": "Mericigo Sanal İşlemci  •  16 GB RAM  •  256 GB SSD",
        "set_storage": "Depolama", "set_storage_val": "{n} dosya", "set_display": "Ekran", "set_region": "Bölge",
        "set_recovery": "Kurtarma", "set_reset": "Bu bilgisayarı sıfırla",
        "set_reset_sub": "Kullanıcı, dosyalar ve uygulamalar silinir; kurulum ekranına dönülür.",
        "set_reset_btn": "Bilgisayarı sıfırla", "reset_confirm_title": "Bu bilgisayar sıfırlansın mı?",
        "reset_confirm_body": "Tüm dosyalarınız, yüklü uygulamalarınız ve hesabınız silinecek. Bu işlem geri alınamaz.",
        "reset_go": "Sıfırla",
        "set_wallpaper": "Duvar kâğıdı", "set_theme": "Tema", "theme_light": "Açık", "theme_dark": "Koyu",
        "set_apps_sub": "Yüklü uygulamalar", "set_app_system": "Sistem uygulaması", "set_app_downloaded": "download.app'ten yüklendi",
        "set_uninstall": "Kaldır", "set_apps_tip": "Daha fazla uygulama için Tarayıcı'yı açın ve download.app'i ziyaret edin.",
        "set_change_name": "Kullanıcı adını değiştir", "set_change_pw": "Parolayı değiştir",
        "set_name_saved": "Kullanıcı adı kaydedildi.", "set_pw_saved": "Parola değiştirildi.",
        "set_pw_wrong_current": "Geçerli parola yanlış.",
        "set_display_lang": "Görüntüleme dili", "set_lang_sub": "Değişiklik hemen uygulanır.",
        "set_time": "Tarih ve saat",

        "fs_hint": "Tam ekrandan çıkmak için F11 veya Alt+Enter tuşuna basın",
        "power_fullscreen": "Tam ekran", "power_exit_fullscreen": "Tam ekrandan çık",
        "set_fullscreen": "Tam ekran", "set_fullscreen_sub": "Mericigo 11 tüm monitörü kaplar (16:9, gerekirse siyah kenarlarla).",
        "set_start_fs": "Tam ekranda başlat", "set_start_fs_sub": "Bir sonraki açılışta uygulanır.",
        "set_fs_keys": "Kısayollar: F11 veya Alt+Enter. Esc tam ekrandan çıkmaz; uygulamalar kullanır.",
        "set_monitor": "Monitör", "set_mode": "Görüntü modu", "mode_windowed": "Pencere", "mode_fullscreen": "Tam ekran",
        "dmg_title": "Mericigo başlatılamadı - data.dll hasarlı",
        "dmg_body": "Kayıtlı verileri içeren data.dll dosyası okunamıyor ya da bozulmuş.",
        "dmg_note": "\"Bu bilgisayarı sıfırla\" data.dll dosyasını siler ve kurulumu yeniden başlatır. Kayıtlı tüm veriler kaybolur.",
        "dmg_reset": "Bu bilgisayarı sıfırla", "dmg_shutdown": "Kapat",
        "set_resolution": "Sistem çözünürlüğü", "sw_on": "Açık", "sw_off": "Kapalı",
        # ---- virus.store (fake viruses)
        'desc_v:tunnel': 'Ekran kendi içine kopyalanıp dönerek sonsuz bir tünele dönüşür. Sonunda Mericigo çöker.',
        'desc_v:melt': 'Ekran sütunları eriyip aşağı akar. Sonunda Mericigo çöker.',
        'desc_v:invert': 'Renkler ters döner ve yanıp söner. Sonunda Mericigo çöker.',
        'desc_v:glitch': 'Ekranın parçaları kopyalanır, kayar ve renkleri bozulur. Sonunda çöker.',
        'desc_v:icons': 'Fareyi takip eden hata ve uyarı simgeleri her yeri kaplar. Sonunda çöker.',
        'desc_v:shake': 'Pencereler ve ekran sallanır, fare titrer. Sonunda Mericigo çöker.',
        'desc_v:popup': 'Bitmeyen sahte hata pencereleri. Birini kapat, iki tane gelsin!',
        'desc_v:rename': 'Tüm uygulamaların ve masaüstü simgelerinin adını rastgele karakterlere çevirir.',
        'desc_v:locker': 'Sahte "Dosyalarınız kilitlendi" ekranı. Şaka: 4 haneli herhangi bir kod açar.',
        'desc_v:prank': 'Şaka virüs. Sadece komik bir mesaj gösterir.',
        'desc_v:cat': 'Şaka virüs. Ekranda bir kedi yürür ve miyavlar.',
        'page_virus': 'virus.store',
        'vs_tagline': 'Mericigo 11 için sahte virüsler - %100 zararsız, sadece simülasyon',
        'vs_count': '{n} sahte virüs  •  Hepsi pencere içinde kalır',
        'vs_danger': 'Tehlike',
        'vs_warn_title': 'Işığa duyarlılık uyarısı',
        'vs_warn_body': 'Bazı efektler yanıp sönen ışıklar içerir. Işığa duyarlıysanız Ayarlar → Kişiselleştirme → "Yanıp sönmeyi azalt" seçeneğini açın.',
        'vs_footer': "Bu virüsler SAHTEDİR. Etkiler yalnızca Mericigo penceresinin içinde olur; gerçek Windows'a ve gerçek dosyalara dokunulmaz. Pencereyi kapatmak her şeyi bitirir.",
        'vs_reduce_on': 'Yanıp sönmeyi azalt: AÇIK',
        'bm_virus': 'virus.store',
        'inst_virus_done': '{name} hazır. Çalıştırmak için Son\'a tıklayın. (Sahte virüs: etkiler yalnızca bu pencerede.)',
        'inst_virus_note': 'Yayımcı: Bilinmiyor (virus.store)  •  Bu sahte bir virüstür.',
        'cat_meow': 'Miyav! Ben sadece bir kediyim.',
        'crash_title': 'Mericigo başlatılamadı - {code}',
        'crash_body': 'Bilgisayarınız bir sorunla karşılaştı. Bazı hata bilgilerini topluyoruz, ardından sizin için yeniden başlatacağız.',
        'crash_percent': '%{pct} tamamlandı',
        'crash_more': 'Bu sorun ve olası çözümler hakkında bilgi almak için help.mericigo adresini ziyaret edin.',
        'crash_fix': "Düzeltmek için: açılış logosunda R'ye basın ve bu bilgisayarı sıfırlayın.",
        'crash_stop_code': 'Durdurma kodu: {code}',
        'lk_title': 'DOSYALARINIZ KİLİTLENDİ',
        'lk_body': 'Tüm belgeleriniz, fotoğraflarınız ve oyunlarınız kilitlendi! (Aslında hiçbir şey kilitlenmedi - bu bir şaka.) Kilidi açmak için kodu girin.',
        'lk_timer': 'Kalan süre',
        'lk_enter': "4 haneli kodu girin ve Enter'a basın",
        'lk_need4': 'Kod 4 haneli olmalı.',
        'lk_joke': 'Şaka: 4 haneli herhangi bir kod veya Esc ardından R kilidi açar.',
        'lk_unlocked_title': 'Kilit açıldı',
        'lk_unlocked_body': 'Endişelenmeyin, hiçbir dosya kilitlenmemişti.',
        'pop_title': 'Hata',
        'pop_msg_1': 'Beklenmeyen bir hata oluştu. Kod: 0xDEADBEEF',
        'pop_msg_2': 'Mericigo.exe yanıt vermiyor... ya da veriyor?',
        'pop_msg_3': 'Bu pencereyi kapatmak iki tane daha açacak.',
        'pop_msg_4': 'Hata: Hata mesajı bulunamadı.',
        'pop_msg_5': 'Bellek yetersiz: çok fazla hata penceresi.',
        'pop_msg_6': 'Bir hata oluştu ama nedenini biz de bilmiyoruz.',
        'joke_title': 'Şaka yaptık!',
        'joke_body': 'Bu virüs hiçbir şey yapmaz. Sadece merhaba demek istedi. İyi günler!',
        'joke_ok': 'Ha ha',
        'set_reduce_flash': 'Yanıp sönmeyi azalt',
        'set_reduce_flash_sub': 'Yanıp sönen efektler yerine yumuşak renk geçişleri kullanılır.',
        'app_v:tunnel': 'Tunnel',
        'app_v:melt': 'Melt',
        'app_v:invert': 'Invert',
        'app_v:glitch': 'Glitch',
        'app_v:icons': 'Icons',
        'app_v:shake': 'Shake',
        'app_v:popup': 'Popup',
        'app_v:rename': 'Rename',
        'app_v:locker': 'Locker',
        'app_v:prank': 'Prank',
        'app_v:cat': 'Cat',
        # ---- calculator
        "calc_error": "Geçersiz giriş",

        # ---- notepad
        "np_untitled": "Adsız", "np_new": "Yeni", "np_open": "Aç", "np_save": "Kaydet", "np_saveas": "Farklı kaydet",
        "np_saved": "{name} kaydedildi", "np_default_name": "not.txt", "np_folder": "Klasör",
        "np_filename": "Dosya adı", "np_nofiles": "Hiç metin dosyası yok.", "np_status": "Sat {ln}, Süt {col}",
        "np_chars": "karakter", "np_placeholder": "Yazmaya başlayın...",
        "np_unsaved": "{name} dosyasındaki değişiklikler kaydedilsin mi?", "np_dont_save": "Kaydetme",

        # ---- paint
        "pt_brush": "Fırça", "pt_eraser": "Silgi", "pt_line": "Çizgi", "pt_rect": "Dikdörtgen",
        "pt_ellipse": "Elips", "pt_fill": "Kova", "pt_undo": "Geri al", "pt_clear": "Temizle", "pt_size": "Boyut",

        # ---- clock
        "ck_clock": "Saat", "ck_stopwatch": "Kronometre", "ck_timer": "Zamanlayıcı", "ck_start": "Başlat",
        "ck_stop": "Durdur", "ck_pause": "Duraklat", "ck_reset": "Sıfırla", "ck_lap": "Tur", "ck_lap_n": "Tur {n}",
        "ck_min": "{n} dk", "ck_timer_done": "Süre doldu!",

        # ---- calendar
        "cal_today": "Bugün", "cal_note": "Not", "cal_note_ph": "Bu güne not ekle...", "cal_upcoming": "Yaklaşanlar",
        "cal_none": "Yaklaşan not yok.",

        # ---- music
        "mu_playlist": "Çalma listesi", "mu_now": "ŞİMDİ ÇALIYOR", "mu_paused": "DURAKLATILDI", "mu_shuffle": "Karışık",
        "mu_fake_note": "Sahte müzik çalar: ses çıkmaz, sadece görselleştirme.",

        # ---- snake
        "sn_score": "Puan: {n}", "sn_best": "Rekor: {n}", "sn_start": "Yılan", "sn_over": "Oyun bitti!",
        "sn_paused": "Duraklatıldı", "sn_hint": "Başlamak için Boşluk  •  Yön tuşları / WASD",

        # ---- minesweeper
        "ms_easy": "Kolay", "ms_medium": "Orta", "ms_mines": "Mayın: {n}", "ms_time": "Süre: {n}",
        "ms_won": "Kazandınız!", "ms_lost": "Mayına bastınız!",

        # ---- tictactoe
        "ttt_vs_ai": "Bilgisayara karşı", "ttt_2p": "İki oyuncu", "ttt_new": "Yeni oyun", "ttt_you": "Siz",
        "ttt_cpu": "Bilgisayar", "ttt_p1": "Oyuncu 1", "ttt_p2": "Oyuncu 2", "ttt_draws": "Berabere",
        "ttt_draw": "Berabere!", "ttt_you_win": "Kazandınız!", "ttt_cpu_wins": "Bilgisayar kazandı",
        "ttt_wins": "{p} kazandı!", "ttt_your_turn": "Sıra sizde (X)", "ttt_thinking": "Bilgisayar düşünüyor...",
        "ttt_turn": "Sıra: {p}",

        # ---- task manager
        "tm_cpu": "CPU", "tm_mem": "Bellek", "tm_mem_short": "Bellek", "tm_processes": "İşlemler",
        "tm_end": "Görevi sonlandır", "tm_status": "Durum", "tm_running": "Çalışıyor", "tm_minimized": "Simge durumunda",
        "tm_count": "{n} açık pencere",

        # ---- terminal
        "term_version": "Sürüm 11.0.24H2", "term_rights": "Tüm hakları saklıdır.",
        "term_help_hint": "Komutları görmek için help yazın.",
        "term_h_help": "Bu listeyi gösterir", "term_h_dir": "Klasördeki dosyaları listeler",
        "term_h_cls": "Ekranı temizler", "term_h_echo": "Yazılan metni gösterir",
        "term_h_cd": "Klasör değiştirir (Desktop, Documents, Downloads)", "term_h_type": "Metin dosyasını gösterir",
        "term_h_start": "Uygulama açar (ör. start paint)", "term_h_date": "Tarihi gösterir", "term_h_time": "Saati gösterir",
        "term_h_ver": "Sürümü gösterir", "term_h_whoami": "Kullanıcı adını gösterir",
        "term_h_shutdown": "Kapatır (/s), yeniden başlatır (/r), kilitler (/l)", "term_h_exit": "Terminali kapatır",
        "term_dir_of": "{path} dizini", "term_files": "Dosya", "term_echo_on": "ECHO açık.",
        "term_cd_root": "Bu sanal sistemde yalnızca Desktop, Documents ve Downloads kullanılabilir.",
        "term_no_path": "Sistem belirtilen yolu bulamıyor.", "term_no_file": "Sistem belirtilen dosyayı bulamıyor.",
        "term_binary": "Bu bir uygulama kurulum dosyası; çift tıklayarak kurun.",
        "term_not_installed": "{name} yüklü değil. download.app'ten indirin.",
        "term_unknown_app": "Böyle bir uygulama yok.", "term_restarting": "Bilgisayar yeniden başlatılıyor...",
        "term_shutting": "Bilgisayar kapatılıyor...", "term_shutdown_usage": "Kullanım: shutdown /s | /r | /l",
        "term_unknown": "'{cmd}' iç ya da dış komut, çalıştırılabilir program veya toplu iş dosyası olarak tanınmıyor.",

        # ---- weather
        "we_cities": "Şehirler", "we_sunny": "Güneşli", "we_partly": "Parçalı bulutlu", "we_cloudy": "Bulutlu",
        "we_rain": "Yağmur", "we_storm": "Fırtına", "we_snow": "Kar", "we_feels": "Hissedilen", "we_humidity": "Nem",
        "we_wind": "Rüzgâr", "we_hourly": "Saatlik", "we_today": "Bugün", "we_fake": "Sahte veriler",
    },

    "en": {
        "_months": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
        "_days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "_days_short": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],

        "app_explorer": "File Explorer", "app_browser": "Browser", "app_settings": "Settings",
        "app_installer": "Setup", "app_calculator": "Calculator", "app_notepad": "Notepad",
        "app_paint": "Paint", "app_clock": "Clock", "app_calendar": "Calendar", "app_music": "Music Player",
        "app_snake": "Snake", "app_minesweeper": "Minesweeper", "app_tictactoe": "Tic-Tac-Toe",
        "app_taskmgr": "Task Manager", "app_terminal": "Terminal", "app_weather": "Weather",
        "desc_calculator": "Basic math, square root, percent and more. Works with the keyboard too.",
        "desc_notepad": "Write text, save it to Documents and open it again later.",
        "desc_paint": "Draw with brush, eraser, lines, shapes, fill bucket and 20 colors.",
        "desc_clock": "Analog clock, stopwatch with laps and a timer with alarm.",
        "desc_calendar": "Monthly calendar. Add notes to days and see what's coming up.",
        "desc_music": "A (fake) music player with a playlist and visualizer.",
        "desc_snake": "The classic snake game. Eat the apples, beat your high score!",
        "desc_minesweeper": "Open every square without hitting a mine. Easy and medium levels.",
        "desc_tictactoe": "Tic-Tac-Toe against the computer or a friend.",
        "desc_taskmgr": "See open windows, CPU and memory usage, and end tasks.",
        "desc_terminal": "A command line with help, dir, cls, echo, shutdown and more.",
        "desc_weather": "Current conditions, hourly chart and 7-day forecast for cities.",

        "btn_next": "Next", "btn_back": "Back", "btn_ok": "OK", "btn_cancel": "Cancel",
        "btn_save": "Save", "btn_yes": "Yes", "btn_no": "No", "btn_install": "Install",
        "btn_finish": "Finish",

        "restarting": "Restarting", "shutting_down": "Shutting down",
        "boot_reset_btn": "Reset", "boot_reset_hint": "Press R to reset",
        "rst_title": "Reset this PC?",
        "rst_body": "All apps, files and user data will be deleted.",
        "rst_go": "Reset", "rst_progress": "Resetting this PC... {pct} complete",
        "rst_dont_off": "Don't turn off your PC",

        "setup_lang_title": "Choose your language", "setup_lang_sub": "Setup and the whole system will use this language. You can change it later in Settings.",
        "setup_region_title": "Is this the right country or region?", "setup_region_sub": "Choose your region.",
        "setup_name_title": "Who's going to use this PC?", "setup_name_sub": "Enter a user name.",
        "setup_pw_title": "Create a password you'll remember", "setup_pw_sub": "Enter the password twice. The lock screen will ask for it.",
        "setup_avatar_title": "Choose your profile picture", "setup_avatar_sub": "Pick a color for your account.",
        "avatar_hint": "This color appears on the lock screen and in the Start menu.",
        "ph_username": "User name", "ph_password": "Password", "ph_password2": "Confirm password",
        "ph_current_pw": "Current password", "ph_new_pw": "New password",
        "pw_match": "Passwords match", "pw_nomatch": "Passwords don't match",
        "err_name_empty": "Please enter a user name.", "err_pw_empty": "Please enter a password.",
        "err_pw_mismatch": "The passwords don't match. Try again.",
        "load_1": "Hi", "load_2": "Getting things ready...", "load_3": "Almost there",
        "load_dont_turn_off": "Don't turn off your PC",
        "region_TR": "Türkiye", "region_US": "United States", "region_GB": "United Kingdom",
        "region_DE": "Germany", "region_FR": "France", "region_AZ": "Azerbaijan", "region_NL": "Netherlands",
        "region_JP": "Japan",
        "readme_name": "readme.txt",
        "readme_body": "Welcome to Mericigo 11, {name}!\n\n- Open the Browser on the desktop and click download.app in the bookmarks bar.\n- Download any app (1 s) or press \"Download All\" (30 s).\n- Double-click the .exe in the Downloads folder and finish the setup wizard.\n- Lock with Win+L or Ctrl+L, toggle fullscreen with F11 or Alt+Enter.\n\nEverything is virtual: no real internet, no real .exe files.",

        "lock_hint": "Click or press a key to sign in",
        "wrong_password": "The password is incorrect. Try again.", "welcome": "Welcome",
        "signin_esc": "Press Esc to go back to the lock screen",

        "start_search": "Search for apps", "start_pinned": "Pinned", "start_results": "Results",
        "start_noresults": "No results", "start_tip": "Tip: open the Browser and get 12 apps from download.app.",
        "power_lock": "Lock", "power_shutdown": "Shut down", "power_restart": "Restart",
        "notif_title": "Notifications", "notif_clear": "Clear all", "notif_none": "No new notifications",
        "ctx_open": "Open", "ctx_delete": "Delete", "ctx_uninstall": "Uninstall", "ctx_new_txt": "New text document",
        "ctx_refresh": "Refresh", "ctx_personalize": "Personalize", "ctx_settings": "Settings",
        "new_txt_name": "New Text Document.txt", "wifi_fake": "Connected to Mericigo-WiFi (virtual)",
        "installed_title": "Installation complete", "installed_body": "{name} was added to the desktop and Start menu.",
        "uninstalled_title": "App uninstalled", "uninstalled_body": "{name} was removed.",
        "not_installed_title": "App not installed", "not_installed_body": "Get {name} from download.app.",
        "no_app_title": "No app to open this", "no_app_txt": "Download Notepad from download.app to open text files.",
        "crash_title": "App not responding", "crash_body": "{name} was closed.",

        "dl_panel_title": "Downloads", "dl_open_folder": "Open folder", "dl_completed": "Completed",
        "dl_status": "{pct}%  •  {sec} s left", "dl_files": "{done} / {n} files",
        "dl_all_label": "All apps ({n})", "dl_done_title": "Download complete",
        "dl_done_one": "{name} was saved to Downloads.", "dl_done_all": "{n} files were saved to Downloads.",
        "dl_sec_left": "{sec} s left", "dl_queued": "Queued",

        "bm_home": "Home", "bm_news": "News", "bm_help": "Help",
        "page_home": "New tab", "page_news": "Mericigo News", "page_help": "Mericigo 11 Help",
        "page_search": "{q} - Search", "page_error_tab": "Site can't be reached",
        "home_search_ph": "Search Merisearch or type an address", "home_offline_note": "This browser never connects to the real internet. All sites are virtual.",
        "search_results_for": "Results for \"{q}\"",
        "search_dl_desc": "12 free apps: Calculator, Notepad, Paint, games and more. One-click download.",
        "search_help_desc": "Mericigo 11 user guide, keyboard shortcuts and tips.",
        "search_news_desc": "Breaking (fake) news from the Mericigo world.",
        "err_title": "This site can't be reached", "err_body": "{site} could not be found. Mericigo 11 does not connect to the real internet; only virtual sites open: download.app, news.mericigo, help.mericigo.",
        "dl_tagline": "The app store for Mericigo 11", "dl_all_apps": "All apps",
        "dl_count": "{n} apps  •  All free and virtual", "dl_meta": "Version {v}  •  Mericigo Studio",
        "dl_btn_download": "Download", "dl_btn_install": "Install", "dl_btn_installed": "Installed",
        "dl_time_one": "~ 1 s", "dl_all_title": "Get everything at once",
        "dl_all_body": "Download all {n} apps in one go. It takes about 30 seconds; files land in Downloads as they finish.",
        "dl_btn_all": "Download All", "dl_footer": "All downloads are virtual. Nothing touches the real internet and no real .exe files are created.",
        "news_1_t": "Sunny weekend ahead for Istanbul", "news_1_b": "Virtual meteorologists say the pixel clouds are moving away from the city.",
        "news_2_t": "Music Player's new playlist breaks records", "news_2_b": "\"Bosphorus Breeze\" was this week's most-played fake song.",
        "news_3_t": "Snake championship begins", "news_3_b": "Players will try to grow the longest snake without hitting a wall.",
        "news_4_t": "download.app reaches 12 apps", "news_4_b": "The store now supports downloading every app with one click.",
        "news_5_t": "Plan your life with Calendar", "news_5_b": "Users add notes to days and never miss a birthday again.",
        "news_6_t": "Paint artists open an exhibition", "news_6_b": "Works filled with the bucket tool are on show in the Mericigo gallery.",
        "help_1": "Click the download.app bookmark in the Browser to get apps. One app takes 1 second, all of them 30 seconds.",
        "help_2": "Double-click the .exe in the Downloads folder and follow Next → Install → Finish in the setup wizard.",
        "help_3": "Win+L or Ctrl+L locks the PC. (Real Windows may catch Win+L itself; then use Ctrl+L.)",
        "help_4": "F11 or Alt+Enter toggles fullscreen (also in Settings → Display and the Start menu). The Win key opens Start, Win+D shows the desktop.",
        "help_5": "Drag windows by the title bar; drop at the top edge to maximize. Resize from the bottom-right corner.",
        "help_6": "Drag desktop icons to move them, double-click to open. Right-click to create a new text document.",
        "help_7": "Settings lets you change the language, wallpaper, light/dark theme, user name and password.",
        "help_8": "Settings → System → Reset this PC erases everything and returns to setup.",
        "help_9": "Task Manager can close open windows. Type help in Terminal to see the commands.",

        "inst_title": "{name} Setup",
        "inst_welcome": "Welcome to the {name} Setup Wizard",
        "inst_welcome_body": "This wizard will install {name} on Mericigo 11. Click Next to continue.",
        "inst_ready": "Ready to install", "inst_ready_body": "{name} will be installed to the folder below. Click Install to start.",
        "inst_location": "Destination folder", "inst_space": "Space required: {mb} MB (virtual)",
        "inst_installing": "Installing {name}...", "inst_s1": "Extracting files...", "inst_s2": "Registering components...",
        "inst_s3": "Creating shortcuts...", "inst_s4": "Finishing up...",
        "inst_done": "Setup complete", "inst_done_body": "{name} was installed successfully. You'll find it on the desktop and in the Start menu.",
        "inst_launch": "Launch {name} now",

        "folder_Desktop": "Desktop", "folder_Documents": "Documents", "folder_Downloads": "Downloads",
        "this_pc": "This PC", "quick_access": "Quick access", "col_name": "Name", "col_type": "Type", "col_size": "Size",
        "type_exe": "App setup", "type_txt": "Text document", "folder_empty": "This folder is empty.",
        "items_count": "{n} items", "exp_new_txt": "New text", "exp_open": "Open", "exp_delete": "Delete",
        "exp_hint_exe": "Double-click an .exe to install it", "delete_title": "Delete file",
        "delete_body": "Permanently delete \"{name}\"?",

        "set_system": "System", "set_personal": "Personalization", "set_apps": "Apps",
        "set_accounts": "Accounts", "set_language": "Time & language", "local_account": "Local account",
        "set_version": "Version 24H2 (virtual)", "set_specs": "Mericigo Virtual CPU  •  16 GB RAM  •  256 GB SSD",
        "set_storage": "Storage", "set_storage_val": "{n} files", "set_display": "Display", "set_region": "Region",
        "set_recovery": "Recovery", "set_reset": "Reset this PC",
        "set_reset_sub": "Removes the user, files and apps, then returns to setup.",
        "set_reset_btn": "Reset PC", "reset_confirm_title": "Reset this PC?",
        "reset_confirm_body": "All your files, installed apps and your account will be deleted. This can't be undone.",
        "reset_go": "Reset",
        "set_wallpaper": "Wallpaper", "set_theme": "Theme", "theme_light": "Light", "theme_dark": "Dark",
        "set_apps_sub": "Installed apps", "set_app_system": "System app", "set_app_downloaded": "Installed from download.app",
        "set_uninstall": "Uninstall", "set_apps_tip": "Open the Browser and visit download.app for more apps.",
        "set_change_name": "Change user name", "set_change_pw": "Change password",
        "set_name_saved": "User name saved.", "set_pw_saved": "Password changed.",
        "set_pw_wrong_current": "The current password is incorrect.",
        "set_display_lang": "Display language", "set_lang_sub": "The change applies immediately.",
        "set_time": "Date & time",

        "fs_hint": "Press F11 or Alt+Enter to exit fullscreen",
        "power_fullscreen": "Fullscreen", "power_exit_fullscreen": "Exit fullscreen",
        "set_fullscreen": "Fullscreen", "set_fullscreen_sub": "Mericigo 11 fills the whole monitor (16:9, black bars if needed).",
        "set_start_fs": "Start in fullscreen", "set_start_fs_sub": "Applied the next time Mericigo 11 starts.",
        "set_fs_keys": "Shortcuts: F11 or Alt+Enter. Esc does not leave fullscreen; apps use it.",
        "set_monitor": "Monitor", "set_mode": "Display mode", "mode_windowed": "Windowed", "mode_fullscreen": "Fullscreen",
        "dmg_title": "Mericigo could not start - data.dll is damaged",
        "dmg_body": "The data.dll file that holds your saved data can't be read or is corrupted.",
        "dmg_note": "\"Reset this PC\" deletes data.dll and starts setup again. All saved data will be lost.",
        "dmg_reset": "Reset this PC", "dmg_shutdown": "Shut down",
        "set_resolution": "System resolution", "sw_on": "On", "sw_off": "Off",
        'desc_v:tunnel': 'The screen is copied into itself, spinning into an endless tunnel. Then Mericigo crashes.',
        'desc_v:melt': 'Screen columns melt and slide down. Then Mericigo crashes.',
        'desc_v:invert': 'Colors invert and flash. Then Mericigo crashes.',
        'desc_v:glitch': 'Parts of the screen get copied, shifted and color-distorted. Then it crashes.',
        'desc_v:icons': 'Error and warning icons follow the mouse everywhere. Then it crashes.',
        'desc_v:shake': 'Windows and the screen shake, the mouse jitters. Then Mericigo crashes.',
        'desc_v:popup': 'Endless fake error windows. Close one and two more appear!',
        'desc_v:rename': 'Renames every app and desktop icon to random characters.',
        'desc_v:locker': 'A fake "Your files are locked" screen. Joke: any 4-digit code unlocks it.',
        'desc_v:prank': 'A joke virus. It only shows a funny message.',
        'desc_v:cat': 'A joke virus. A cat walks across the screen and meows.',
        'page_virus': 'virus.store',
        'vs_tagline': 'Fake viruses for Mericigo 11 - 100% harmless, simulation only',
        'vs_count': '{n} fake viruses  •  All stay inside the window',
        'vs_danger': 'Danger',
        'vs_warn_title': 'Photosensitivity warning',
        'vs_warn_body': 'Some effects contain flashing lights. If you are sensitive to light, turn on Settings → Personalization → "Reduce flashing".',
        'vs_footer': 'These viruses are FAKE. Effects happen only inside the Mericigo window; the real Windows and real files are never touched. Closing the window ends everything.',
        'vs_reduce_on': 'Reduce flashing: ON',
        'bm_virus': 'virus.store',
        'inst_virus_done': '{name} is ready. Click Finish to run it. (Fake virus: effects stay inside this window.)',
        'inst_virus_note': 'Publisher: Unknown (virus.store)  •  This is a fake virus.',
        'cat_meow': "Meow! I'm just a cat.",
        'crash_title': 'Mericigo could not start - {code}',
        'crash_body': "Your PC ran into a problem. We're collecting some error info, and then we'll restart for you.",
        'crash_percent': '{pct}% complete',
        'crash_more': 'For more information about this issue and possible fixes, visit help.mericigo',
        'crash_fix': 'To fix it: press R on the boot logo and reset this PC.',
        'crash_stop_code': 'Stop code: {code}',
        'lk_title': 'YOUR FILES ARE LOCKED',
        'lk_body': "All your documents, photos and games have been locked! (Not really - nothing was locked, it's a joke.) Enter the code to unlock.",
        'lk_timer': 'Time left',
        'lk_enter': 'Enter the 4-digit code and press Enter',
        'lk_need4': 'The code must have 4 digits.',
        'lk_joke': 'Joke: any 4-digit code, or Esc then R, unlocks it.',
        'lk_unlocked_title': 'Unlocked',
        'lk_unlocked_body': "Don't worry, no files were ever locked.",
        'pop_title': 'Error',
        'pop_msg_1': 'An unexpected error occurred. Code: 0xDEADBEEF',
        'pop_msg_2': 'Mericigo.exe is not responding... or is it?',
        'pop_msg_3': 'Closing this window will open two more.',
        'pop_msg_4': 'Error: error message not found.',
        'pop_msg_5': 'Out of memory: too many error windows.',
        'pop_msg_6': "Something went wrong and we don't know why either.",
        'joke_title': 'Gotcha!',
        'joke_body': 'This virus does nothing at all. It just wanted to say hello. Have a nice day!',
        'joke_ok': 'Ha ha',
        'set_reduce_flash': 'Reduce flashing',
        'set_reduce_flash_sub': 'Flashing effects use smooth color shifts instead.',
        'app_v:tunnel': 'Tunnel',
        'app_v:melt': 'Melt',
        'app_v:invert': 'Invert',
        'app_v:glitch': 'Glitch',
        'app_v:icons': 'Icons',
        'app_v:shake': 'Shake',
        'app_v:popup': 'Popup',
        'app_v:rename': 'Rename',
        'app_v:locker': 'Locker',
        'app_v:prank': 'Prank',
        'app_v:cat': 'Cat',
        "calc_error": "Invalid input",

        "np_untitled": "Untitled", "np_new": "New", "np_open": "Open", "np_save": "Save", "np_saveas": "Save as",
        "np_saved": "{name} saved", "np_default_name": "note.txt", "np_folder": "Folder",
        "np_filename": "File name", "np_nofiles": "No text files yet.", "np_status": "Ln {ln}, Col {col}",
        "np_chars": "characters", "np_placeholder": "Start typing...",
        "np_unsaved": "Do you want to save changes to {name}?", "np_dont_save": "Don't save",

        "pt_brush": "Brush", "pt_eraser": "Eraser", "pt_line": "Line", "pt_rect": "Rectangle",
        "pt_ellipse": "Ellipse", "pt_fill": "Fill", "pt_undo": "Undo", "pt_clear": "Clear", "pt_size": "Size",

        "ck_clock": "Clock", "ck_stopwatch": "Stopwatch", "ck_timer": "Timer", "ck_start": "Start",
        "ck_stop": "Stop", "ck_pause": "Pause", "ck_reset": "Reset", "ck_lap": "Lap", "ck_lap_n": "Lap {n}",
        "ck_min": "{n} min", "ck_timer_done": "Time's up!",

        "cal_today": "Today", "cal_note": "Note", "cal_note_ph": "Add a note for this day...", "cal_upcoming": "Upcoming",
        "cal_none": "No upcoming notes.",

        "mu_playlist": "Playlist", "mu_now": "NOW PLAYING", "mu_paused": "PAUSED", "mu_shuffle": "Shuffle",
        "mu_fake_note": "Fake music player: no sound, visualizer only.",

        "sn_score": "Score: {n}", "sn_best": "Best: {n}", "sn_start": "Snake", "sn_over": "Game over!",
        "sn_paused": "Paused", "sn_hint": "Space to start  •  Arrow keys / WASD",

        "ms_easy": "Easy", "ms_medium": "Medium", "ms_mines": "Mines: {n}", "ms_time": "Time: {n}",
        "ms_won": "You win!", "ms_lost": "You hit a mine!",

        "ttt_vs_ai": "Vs computer", "ttt_2p": "Two players", "ttt_new": "New game", "ttt_you": "You",
        "ttt_cpu": "Computer", "ttt_p1": "Player 1", "ttt_p2": "Player 2", "ttt_draws": "Draws",
        "ttt_draw": "It's a draw!", "ttt_you_win": "You win!", "ttt_cpu_wins": "Computer wins",
        "ttt_wins": "{p} wins!", "ttt_your_turn": "Your turn (X)", "ttt_thinking": "Computer is thinking...",
        "ttt_turn": "Turn: {p}",

        "tm_cpu": "CPU", "tm_mem": "Memory", "tm_mem_short": "Memory", "tm_processes": "Processes",
        "tm_end": "End task", "tm_status": "Status", "tm_running": "Running", "tm_minimized": "Minimized",
        "tm_count": "{n} open windows",

        "term_version": "Version 11.0.24H2", "term_rights": "All rights reserved.",
        "term_help_hint": "Type help to see the commands.",
        "term_h_help": "Shows this list", "term_h_dir": "Lists files in the folder",
        "term_h_cls": "Clears the screen", "term_h_echo": "Displays a message",
        "term_h_cd": "Changes folder (Desktop, Documents, Downloads)", "term_h_type": "Shows a text file",
        "term_h_start": "Opens an app (e.g. start paint)", "term_h_date": "Shows the date", "term_h_time": "Shows the time",
        "term_h_ver": "Shows the version", "term_h_whoami": "Shows the user name",
        "term_h_shutdown": "Shuts down (/s), restarts (/r), locks (/l)", "term_h_exit": "Closes the terminal",
        "term_dir_of": "Directory of {path}", "term_files": "File(s)", "term_echo_on": "ECHO is on.",
        "term_cd_root": "Only Desktop, Documents and Downloads exist in this virtual system.",
        "term_no_path": "The system cannot find the path specified.", "term_no_file": "The system cannot find the file specified.",
        "term_binary": "This is an app setup file; double-click it to install.",
        "term_not_installed": "{name} is not installed. Get it from download.app.",
        "term_unknown_app": "There is no such app.", "term_restarting": "Restarting the PC...",
        "term_shutting": "Shutting down the PC...", "term_shutdown_usage": "Usage: shutdown /s | /r | /l",
        "term_unknown": "'{cmd}' is not recognized as an internal or external command, operable program or batch file.",

        "we_cities": "Cities", "we_sunny": "Sunny", "we_partly": "Partly cloudy", "we_cloudy": "Cloudy",
        "we_rain": "Rain", "we_storm": "Storm", "we_snow": "Snow", "we_feels": "Feels like", "we_humidity": "Humidity",
        "we_wind": "Wind", "we_hourly": "Hourly", "we_today": "Today", "we_fake": "Fake data",
    },
}


def set_lang(code):
    _current[0] = code if code in STRINGS else "tr"


def current():
    return _current[0]


def T(key, **kw):
    s = OVERRIDES.get(key) or STRINGS[_current[0]].get(key)
    if s is None:
        s = STRINGS["en"].get(key, key)
    if kw and isinstance(s, str):
        try:
            s = s.format(**kw)
        except (KeyError, IndexError, ValueError):
            pass
    return s


def pct(n):
    """Percent sign goes first in Turkish (%45), last in English (45%)."""
    return f"%{n}" if current() == "tr" else f"{n}%"


def month_name(m):
    return T("_months")[m - 1]


def days_short():
    return T("_days_short")


def fmt_time(t, big=False, seconds=False):
    """24-hour clock for Turkish, 12-hour for English."""
    h, m, s = t.tm_hour, t.tm_min, t.tm_sec
    if current() == "tr":
        out = f"{h:02d}:{m:02d}"
        if seconds:
            out += f":{s:02d}"
        return out
    h12 = h % 12 or 12
    out = f"{h12}:{m:02d}"
    if seconds:
        out += f":{s:02d}"
    if not big:
        out += " PM" if h >= 12 else " AM"
    return out


def fmt_date_short(t):
    if current() == "tr":
        return f"{t.tm_mday:02d}.{t.tm_mon:02d}.{t.tm_year}"
    return f"{t.tm_mon}/{t.tm_mday}/{t.tm_year}"


def fmt_date_long(t):
    day = T("_days")[t.tm_wday]
    if current() == "tr":
        return f"{t.tm_mday} {month_name(t.tm_mon)} {day}"
    return f"{day}, {month_name(t.tm_mon)} {t.tm_mday}"
