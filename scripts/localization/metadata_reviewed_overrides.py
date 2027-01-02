#!/usr/bin/env python3
"""Reviewed App Store metadata fragments that must not use statistical MT."""

from __future__ import annotations


UNLOCK = "bontecou.Voxboard.unlock"
FAMILY = "bontecou.Voxboard.family"
FAMILY_UPGRADE = "bontecou.Voxboard.familyUpgrade"


def products(
    unlock_name: str,
    unlock_description: str,
    family_name: str,
    family_description: str,
    upgrade_name: str,
    upgrade_description: str,
) -> dict[str, dict[str, str]]:
    return {
        UNLOCK: {"displayName": unlock_name, "description": unlock_description},
        FAMILY: {"displayName": family_name, "description": family_description},
        FAMILY_UPGRADE: {"displayName": upgrade_name, "description": upgrade_description},
    }


IAP_REVIEWED = {
    "ar-SA": products(
        "Vox.md فردي غير محدود", "التقاط ونسخ صوتي بلا حدود",
        "Vox.md عائلي غير محدود", "وصول غير محدود مع المشاركة العائلية",
        "Vox.md ترقية عائلية", "أضف المشاركة العائلية إلى خطتك",
    ),
    "de-DE": products(
        "Vox.md Privat unbegrenzt", "Unbegrenzte Erfassung und Transkription",
        "Vox.md Familie unbegrenzt", "Unbegrenzt mit Familienfreigabe",
        "Vox.md Familien-Upgrade", "Familienfreigabe hinzufügen",
    ),
    "es-ES": products(
        "Vox.md Individual Ilimitado", "Captura y transcripción ilimitadas",
        "Vox.md Familia Ilimitada", "Acceso ilimitado con En familia",
        "Vox.md Mejora familiar", "Añade En familia a tu plan",
    ),
    "es-MX": products(
        "Vox.md Individual Ilimitado", "Captura y transcripción ilimitadas",
        "Vox.md Familia Ilimitada", "Acceso ilimitado con En familia",
        "Vox.md Mejora familiar", "Añade En familia a tu plan",
    ),
    "fr-FR": products(
        "Vox.md Individuel illimité", "Capture et transcription illimitées",
        "Vox.md Famille illimitée", "Accès illimité avec Partage familial",
        "Vox.md Mise à niveau famille", "Ajouter le Partage familial",
    ),
    "fr-CA": products(
        "Vox.md Individuel illimité", "Capture et transcription illimitées",
        "Vox.md Famille illimitée", "Accès illimité avec Partage familial",
        "Vox.md Mise à niveau famille", "Ajouter le Partage familial",
    ),
    "hi": products(
        "Vox.md व्यक्तिगत अनलिमिटेड", "अनलिमिटेड कैप्चर और ट्रांसक्रिप्शन",
        "Vox.md परिवार अनलिमिटेड", "फ़ैमिली शेयरिंग के साथ अनलिमिटेड एक्सेस",
        "Vox.md परिवार अपग्रेड", "अपने प्लान में फ़ैमिली शेयरिंग जोड़ें",
    ),
    "id": products(
        "Vox.md Individu Tanpa Batas", "Tangkapan dan transkripsi tanpa batas",
        "Vox.md Keluarga Tanpa Batas", "Akses tanpa batas dengan Keluarga Berbagi",
        "Vox.md Upgrade Keluarga", "Tambahkan Keluarga Berbagi ke paket",
    ),
    "it": products(
        "Vox.md Individuale illimitato", "Acquisizione e trascrizione illimitate",
        "Vox.md Famiglia illimitata", "Accesso illimitato con In famiglia",
        "Vox.md Upgrade famiglia", "Aggiungi In famiglia al tuo piano",
    ),
    "ja": products(
        "Vox.md 個人向け無制限", "キャプチャと文字起こしが無制限",
        "Vox.md ファミリー無制限", "ファミリー共有付きの無制限アクセス",
        "Vox.md ファミリーアップグレード", "プランにファミリー共有を追加",
    ),
    "ko": products(
        "Vox.md 개인 무제한", "캡처 및 전사 무제한",
        "Vox.md 가족 무제한", "가족 공유가 포함된 무제한 이용",
        "Vox.md 가족 업그레이드", "요금제에 가족 공유 추가",
    ),
    "nl-NL": products(
        "Vox.md Individueel onbeperkt", "Onbeperkt vastleggen en transcriberen",
        "Vox.md Gezin onbeperkt", "Onbeperkt met Delen met gezin",
        "Vox.md Gezinsupgrade", "Voeg Delen met gezin toe",
    ),
    "pl": products(
        "Vox.md Indywidualny bez limitu", "Przechwytywanie i transkrypcja bez limitu",
        "Vox.md Rodzinny bez limitu", "Bez limitu z Chmurą rodzinną",
        "Vox.md Ulepszenie rodzinne", "Dodaj Chmurę rodzinną do planu",
    ),
    "pt-BR": products(
        "Vox.md Individual Ilimitado", "Captura e transcrição ilimitadas",
        "Vox.md Família Ilimitada", "Acesso ilimitado com a família",
        "Vox.md Upgrade Família", "Adicione Compartilhamento Familiar",
    ),
    "ru": products(
        "Vox.md Личный безлимит", "Захват и транскрипция без ограничений",
        "Vox.md Семейный безлимит", "Безлимитный доступ для семьи",
        "Vox.md Семейное обновление", "Добавить Семейный доступ",
    ),
    "th": products(
        "Vox.md บุคคลไม่จำกัด", "จับภาพและถอดเสียงไม่จำกัด",
        "Vox.md ครอบครัวไม่จำกัด", "ใช้งานไม่จำกัดพร้อมการแชร์ในครอบครัว",
        "Vox.md อัปเกรดครอบครัว", "เพิ่มการแชร์ในครอบครัวในแผน",
    ),
    "tr": products(
        "Vox.md Bireysel Sınırsız", "Sınırsız yakalama ve transkripsiyon",
        "Vox.md Aile Sınırsız", "Aile Paylaşımı ile sınırsız erişim",
        "Vox.md Aile Yükseltmesi", "Planına Aile Paylaşımı ekle",
    ),
    "uk": products(
        "Vox.md Особистий безліміт", "Захоплення й транскрипція без обмежень",
        "Vox.md Сімейний безліміт", "Безлімітний доступ для сім’ї",
        "Vox.md Сімейне оновлення", "Додати Сімейний доступ до плану",
    ),
    "vi": products(
        "Vox.md Cá nhân vô hạn", "Ghi nhanh và chép lời không giới hạn",
        "Vox.md Gia đình vô hạn", "Truy cập vô hạn với Chia sẻ gia đình",
        "Vox.md Nâng cấp gia đình", "Thêm Chia sẻ gia đình vào gói",
    ),
    "zh-Hans": products(
        "Vox.md 个人无限版", "无限采集与转录",
        "Vox.md 家庭无限版", "无限访问，支持家人共享",
        "Vox.md 家庭升级", "为方案添加家人共享",
    ),
    "zh-Hant": products(
        "Vox.md 個人無限版", "無限擷取與轉錄",
        "Vox.md 家庭無限版", "無限存取，支援家人共享",
        "Vox.md 家庭升級", "將家人共享加入方案",
    ),
}


def store_copy(promotional: str, release_notes: str) -> dict[str, str]:
    return {
        "promotional_text.txt": promotional.strip(),
        "release_notes.txt": release_notes.strip(),
    }


# Descriptions are not kept here: fastlane/metadata holds the approved text, and
# prepare_asc_metadata.py copies it unchanged.
METADATA_REVIEWED = {
    "ar-SA": store_copy(
        "التقط النصوص والروابط والملفات والصور والمسح والرسومات والصوت إلى Markdown. يبقى النسخ الصوتي على الجهاز.",
        """
جديد: تسميات للمتحدثين على الجهاز في التسجيلات الطويلة.

تحسين: عناصر تحكم أكثر موثوقية للأنشطة المباشرة وحماية أفضل للتسجيلات الطويلة.

إصلاح: تتوافق أدوات الالتقاط السريع والتسجيل السريع الآن مع المظهر الفاتح والداكن.
""",
    ),
    "de-DE": store_copy(
        "Erfasse Text, Links, Dateien, Bilder, Scans, Skizzen und Sprache als Markdown. Die Transkription bleibt auf dem Gerät.",
        """
Neu: Sprecherkennzeichnungen auf dem Gerät für lange Aufnahmen.

Verbessert: Zuverlässigere Live-Aktivitätssteuerung und sicherere lange Aufnahmen.

Behoben: Widgets für Schnellerfassung und Schnellaufnahme passen nun zum hellen und dunklen Erscheinungsbild.
""",
    ),
    "es-ES": store_copy(
        "Captura texto, enlaces, archivos, imágenes, escaneos, dibujos y voz en Markdown. La transcripción permanece en el dispositivo.",
        """
Nuevo: Etiquetas de hablantes en el dispositivo para grabaciones largas.

Mejorado: Controles de Actividades en directo más fiables y grabaciones largas más seguras.

Corregido: Los widgets de Captura rápida y Grabación rápida ahora se adaptan a la apariencia clara y oscura.
""",
    ),
    "fr-FR": store_copy(
        "Capturez texte, liens, fichiers, images, scans, croquis et voix en Markdown. La transcription reste sur l’appareil.",
        """
Nouveau : étiquettes de locuteurs sur l’appareil pour les longs enregistrements.

Amélioration : commandes d’Activités en direct plus fiables et longs enregistrements mieux protégés.

Correction : les widgets Capture rapide et Enregistrement rapide suivent désormais l’apparence claire ou sombre.
""",
    ),
    "hi": store_copy(
        "टेक्स्ट, लिंक, फ़ाइलें, इमेज, स्कैन, स्केच और आवाज़ को Markdown में कैप्चर करें। ट्रांसक्रिप्शन डिवाइस पर रहता है।",
        """
नया: लंबी रिकॉर्डिंग के लिए डिवाइस पर स्पीकर लेबल।

बेहतर: अधिक भरोसेमंद लाइव एक्टिविटी कंट्रोल और लंबी रिकॉर्डिंग की बेहतर सुरक्षा।

ठीक किया: क्विक कैप्चर और क्विक रिकॉर्ड विजेट अब लाइट और डार्क रूप से मेल खाते हैं।
""",
    ),
    "id": store_copy(
        "Tangkap teks, tautan, file, gambar, pindaian, sketsa, dan suara ke Markdown. Transkripsi tetap di perangkat.",
        """
Baru: Label pembicara di perangkat untuk rekaman panjang.

Peningkatan: Kontrol Aktivitas Langsung lebih andal dan rekaman panjang lebih aman.

Perbaikan: Widget Tangkapan Cepat dan Rekam Cepat kini mengikuti tampilan terang dan gelap.
""",
    ),
    "it": store_copy(
        "Acquisisci testo, link, file, immagini, scansioni, schizzi e voce in Markdown. La trascrizione resta sul dispositivo.",
        """
Novità: Etichette dei parlanti sul dispositivo per le registrazioni lunghe.

Migliorato: Controlli delle attività in tempo reale più affidabili e registrazioni lunghe più sicure.

Risolto: I widget Acquisizione rapida e Registrazione rapida ora rispettano l’aspetto chiaro e scuro.
""",
    ),
    "ja": store_copy(
        "テキスト、リンク、ファイル、画像、スキャン、スケッチ、音声をMarkdownへ。文字起こしはデバイス上で完結します。",
        """
新機能：長時間録音で、デバイス上の話者ラベルを利用できます。

改善：ライブアクティビティの操作をより確実にし、長時間録音を安全にしました。

修正：クイックキャプチャとクイック録音のウィジェットがライト／ダーク表示に対応しました。
""",
    ),
    "ko": store_copy(
        "텍스트, 링크, 파일, 이미지, 스캔, 스케치, 음성을 Markdown으로 캡처하세요. 전사는 기기에서 처리됩니다.",
        """
새로운 기능: 긴 녹음을 위한 기기 내 화자 레이블.

개선: 실시간 현황 제어의 안정성과 긴 녹음의 안전성을 높였습니다.

수정: 빠른 캡처 및 빠른 녹음 위젯이 라이트·다크 모드에 맞게 표시됩니다.
""",
    ),
    "nl-NL": store_copy(
        "Leg tekst, links, bestanden, afbeeldingen, scans, schetsen en spraak vast als Markdown. Transcriptie blijft op het apparaat.",
        """
Nieuw: Sprekerlabels op het apparaat voor lange opnamen.

Verbeterd: Betrouwbaardere live-activiteitenbediening en veiligere lange opnamen.

Opgelost: Widgets voor Snel vastleggen en Snel opnemen volgen nu de lichte en donkere weergave.
""",
    ),
    "pl": store_copy(
        "Przechwytuj tekst, linki, pliki, obrazy, skany, szkice i głos do Markdown. Transkrypcja pozostaje na urządzeniu.",
        """
Nowość: Etykiety mówców na urządzeniu dla długich nagrań.

Ulepszono: Bardziej niezawodne sterowanie aktywnościami na żywo i bezpieczniejsze długie nagrania.

Naprawiono: Widżety Szybkiego przechwytywania i Szybkiego nagrywania są teraz czytelne w jasnym i ciemnym wyglądzie.
""",
    ),
    "pt-BR": store_copy(
        "Capture texto, links, arquivos, imagens, digitalizações, esboços e voz em Markdown. A transcrição fica no dispositivo.",
        """
Novo: Rótulos de falantes no dispositivo para gravações longas.

Melhorado: Controles de Atividades ao Vivo mais confiáveis e gravações longas mais seguras.

Corrigido: Os widgets Captura Rápida e Gravação Rápida agora acompanham a aparência clara e escura.
""",
    ),
    "ru": store_copy(
        "Сохраняйте текст, ссылки, файлы, изображения, сканы, рисунки и голос в Markdown. Транскрипция остаётся на устройстве.",
        """
Новое: Метки говорящих на устройстве для длинных записей.

Улучшено: Более надёжное управление текущей активностью и безопасные длинные записи.

Исправлено: Виджеты быстрого захвата и записи теперь соответствуют светлому и тёмному оформлению.
""",
    ),
    "th": store_copy(
        "จับข้อความ ลิงก์ ไฟล์ รูปภาพ สแกน ภาพร่าง และเสียงเป็น Markdown การถอดเสียงทำงานบนอุปกรณ์",
        """
ใหม่: ป้ายกำกับผู้พูดบนอุปกรณ์สำหรับการบันทึกที่ยาว

ปรับปรุง: การควบคุมกิจกรรมสดเชื่อถือได้มากขึ้นและการบันทึกที่ยาวปลอดภัยขึ้น

แก้ไข: วิดเจ็ตจับภาพด่วนและบันทึกด่วนรองรับรูปลักษณ์สว่างและมืดแล้ว
""",
    ),
    "tr": store_copy(
        "Metin, bağlantı, dosya, görsel, tarama, çizim ve sesi Markdown’a aktarın. Transkripsiyon aygıtta kalır.",
        """
Yeni: Uzun kayıtlar için aygıt üzerinde konuşmacı etiketleri.

İyileştirildi: Daha güvenilir Canlı Etkinlik denetimleri ve daha güvenli uzun kayıtlar.

Düzeltildi: Hızlı Yakalama ve Hızlı Kayıt araç takımları artık açık ve koyu görünüme uyuyor.
""",
    ),
    "uk": store_copy(
        "Зберігайте текст, посилання, файли, зображення, скани, ескізи й голос у Markdown. Транскрипція залишається на пристрої.",
        """
Нове: Позначки мовців на пристрої для довгих записів.

Поліпшено: Надійніше керування поточною активністю та безпечніші довгі записи.

Виправлено: Віджети швидкого захоплення й запису тепер відповідають світлому та темному оформленню.
""",
    ),
    "vi": store_copy(
        "Ghi văn bản, liên kết, tệp, hình ảnh, bản quét, bản phác thảo và giọng nói vào Markdown. Chép lời chạy trên thiết bị.",
        """
Mới: Nhãn người nói trên thiết bị cho các bản ghi dài.

Cải thiện: Điều khiển Hoạt động trực tiếp đáng tin cậy hơn và bản ghi dài an toàn hơn.

Đã sửa: Tiện ích Ghi nhanh và Ghi âm nhanh giờ phù hợp với giao diện sáng và tối.
""",
    ),
    "zh-Hans": store_copy(
        "将文本、链接、文件、图像、扫描件、草图和语音采集到 Markdown。转录始终在设备上运行。",
        """
新增：长录音可使用设备端说话人标签。

改进：实时活动控制更加可靠，长录音更加安全。

修复：快速采集和快速录音小组件现已适配浅色与深色外观。
""",
    ),
    "zh-Hant": store_copy(
        "將文字、連結、檔案、影像、掃描、草圖和語音擷取至 Markdown。轉錄全程在裝置上執行。",
        """
新增：長時間錄音可使用裝置端說話人標籤。

改進：即時動態控制更加可靠，長時間錄音更加安全。

修正：快速擷取和快速錄音小工具現已適用淺色與深色外觀。
""",
    ),
}

# Region variants intentionally share the same reviewed copy.
METADATA_REVIEWED["es-MX"] = METADATA_REVIEWED["es-ES"]
METADATA_REVIEWED["fr-CA"] = METADATA_REVIEWED["fr-FR"]
