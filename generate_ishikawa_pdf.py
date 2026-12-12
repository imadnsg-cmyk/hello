#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
مولّد العرض التقديمي والتقرير الأكاديمي الكامل حول رائد الجودة الياباني كاورو إيشيكاوا
يولّد نسختين:
1. نسخة ويب تفاعلية وأنيقة (ishikawa_presentation.html)
2. نسخة PDF جاهزة للطباعة والعرض (ishikawa_presentation.pdf) باستخدام WeasyPrint
"""

from weasyprint import HTML

# رسوم توضيحية بصيغة SVG عالية الدقة مدمجة مباشرة لضمان ظهورها في الويب والـ PDF بنسبة 100% دون روابط معطلة
SVG_MARKER_COMPARE = """
<svg viewBox="0 0 360 150" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:340px;height:auto;">
  <defs>
    <linearGradient id="bg1" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f0f7ff"/>
      <stop offset="100%" stop-color="#e0efff"/>
    </linearGradient>
  </defs>
  <rect x="4" y="4" width="352" height="142" rx="14" fill="url(#bg1)" stroke="#93c5fd" stroke-width="1.5"/>
  <rect x="45" y="48" width="160" height="24" rx="5" fill="#1e3a8a"/>
  <rect x="205" y="51" width="38" height="18" rx="3" fill="#3b82f6"/>
  <polygon points="243,53 262,60 243,67" fill="#1d4ed8"/>
  <rect x="30" y="50" width="15" height="20" rx="3" fill="#60a5fa"/>
  <text x="125" y="64" fill="#ffffff" font-size="11" font-family="sans-serif" text-anchor="middle" font-weight="bold">QUALITY MARKER</text>

  <rect x="35" y="92" width="90" height="36" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="80" y="108" fill="#dc2626" font-size="11" font-weight="bold" text-anchor="middle">الصين</text>
  <text x="80" y="122" fill="#475569" font-size="9.5" text-anchor="middle">سعر وتنافسية</text>

  <rect x="135" y="92" width="90" height="36" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
  <text x="180" y="108" fill="#059669" font-size="11" font-weight="bold" text-anchor="middle">سوريا</text>
  <text x="180" y="122" fill="#475569" font-size="9.5" text-anchor="middle">طموح وتطوير</text>

  <rect x="235" y="92" width="90" height="36" rx="8" fill="#1e3a8a"/>
  <text x="280" y="108" fill="#fbbf24" font-size="11" font-weight="bold" text-anchor="middle">اليابان</text>
  <text x="280" y="122" fill="#ffffff" font-size="9.5" text-anchor="middle">ريادة الجودة</text>
</svg>
"""

SVG_ISHIKAWA_BIO = """
<svg viewBox="0 0 360 150" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:340px;height:auto;">
  <rect x="4" y="4" width="352" height="142" rx="14" fill="#fffbeb" stroke="#fcd34d" stroke-width="1.5"/>
  <line x1="30" y1="82" x2="330" y2="82" stroke="#d97706" stroke-width="3" stroke-dasharray="4 3"/>
  <circle cx="55" cy="82" r="10" fill="#b45309"/>
  <text x="55" y="62" fill="#92400e" font-size="11" font-weight="bold" text-anchor="middle">1915</text>
  <text x="55" y="108" fill="#451a03" font-size="9.5" text-anchor="middle">الميلاد</text>
  <text x="55" y="121" fill="#78350f" font-size="8.5" text-anchor="middle">طوكيو</text>

  <circle cx="145" cy="82" r="10" fill="#d97706"/>
  <text x="145" y="62" fill="#92400e" font-size="11" font-weight="bold" text-anchor="middle">1939</text>
  <text x="145" y="108" fill="#451a03" font-size="9.5" text-anchor="middle">جامعة طوكيو</text>
  <text x="145" y="121" fill="#78350f" font-size="8.5" text-anchor="middle">كيمياء وبحرية</text>

  <circle cx="235" cy="82" r="10" fill="#f59e0b"/>
  <text x="235" y="62" fill="#92400e" font-size="11" font-weight="bold" text-anchor="middle">1947</text>
  <text x="235" y="108" fill="#451a03" font-size="9.5" text-anchor="middle">أستاذ واتحاد</text>
  <text x="235" y="121" fill="#78350f" font-size="8.5" text-anchor="middle">JUSE</text>

  <circle cx="310" cy="82" r="10" fill="#78350f"/>
  <text x="310" y="62" fill="#92400e" font-size="11" font-weight="bold" text-anchor="middle">1989</text>
  <text x="310" y="108" fill="#451a03" font-size="9.5" text-anchor="middle">إرث عالمي</text>
  <text x="310" y="121" fill="#78350f" font-size="8.5" text-anchor="middle">خالد</text>
  <text x="180" y="28" fill="#92400e" font-size="12" font-weight="bold" text-anchor="middle">مسيرة كاورو إيشيكاوا العلمية والعملية</text>
</svg>
"""

SVG_CWQC_CUSTOMER = """
<svg viewBox="0 0 360 150" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:340px;height:auto;">
  <rect x="4" y="4" width="352" height="142" rx="14" fill="#ecfdf5" stroke="#6ee7b7" stroke-width="1.5"/>
  <text x="180" y="26" fill="#065f46" font-size="11.5" font-weight="bold" text-anchor="middle">سلسلة العميل الداخلي (CWQC)</text>
  <rect x="245" y="48" width="95" height="52" rx="10" fill="#047857"/>
  <text x="292" y="70" fill="#ffffff" font-size="10.5" font-weight="bold" text-anchor="middle">الإدارة والتصميم</text>
  <text x="292" y="86" fill="#a7f3d0" font-size="9" text-anchor="middle">مورّد داخلي</text>

  <path d="M 240 74 L 218 74" stroke="#059669" stroke-width="3"/>
  <polygon points="222,68 210,74 222,80" fill="#059669"/>

  <rect x="115" y="48" width="95" height="52" rx="10" fill="#059669"/>
  <text x="162" y="70" fill="#ffffff" font-size="10.5" font-weight="bold" text-anchor="middle">خط الإنتاج</text>
  <text x="162" y="86" fill="#a7f3d0" font-size="9" text-anchor="middle">عميل ومورّد</text>

  <polygon points="112,68 100,74 112,80" fill="#059669"/>

  <rect x="18" y="48" width="82" height="52" rx="10" fill="#10b981"/>
  <text x="59" y="70" fill="#ffffff" font-size="10.5" font-weight="bold" text-anchor="middle">العميل النهائي</text>
  <text x="59" y="86" fill="#ecfdf5" font-size="9" text-anchor="middle">رضا وثقة</text>
  <text x="180" y="126" fill="#064e3b" font-size="10" font-weight="bold" text-anchor="middle">«العملية التالية هي عميلك — لا تمرر أي خطأ»</text>
</svg>
"""

SVG_LOCAL_CASE = """
<svg viewBox="0 0 360 150" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:340px;height:auto;">
  <rect x="4" y="4" width="352" height="142" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="180" y="26" fill="#1e293b" font-size="11.5" font-weight="bold" text-anchor="middle">تطبيق الجودة محلياً وتحديات السوق</text>
  <rect x="235" y="48" width="85" height="65" rx="10" fill="#334155"/>
  <rect x="260" y="38" width="35" height="12" rx="4" fill="none" stroke="#334155" stroke-width="3"/>
  <line x1="255" y1="48" x2="255" y2="113" stroke="#64748b" stroke-width="2"/>
  <line x1="300" y1="48" x2="300" y2="113" stroke="#64748b" stroke-width="2"/>
  <text x="277" y="84" fill="#f8fafc" font-size="10" font-weight="bold" text-anchor="middle">إنتاج محلي</text>
  <text x="277" y="98" fill="#cbd5e1" font-size="8.5" text-anchor="middle">متانة وابتكار</text>

  <rect x="25" y="45" width="190" height="32" rx="7" fill="#dcfce7" stroke="#86efac"/>
  <text x="120" y="65" fill="#166534" font-size="10" font-weight="bold" text-anchor="middle">✓ رقابة داخلية ومنافسة بالمتانة</text>
  <rect x="25" y="85" width="190" height="32" rx="7" fill="#fee2e2" stroke="#fca5a5"/>
  <text x="120" y="105" fill="#991b1b" font-size="10" font-weight="bold" text-anchor="middle">! الحاجة لحماية عادلة ومنع الإغراق</text>
</svg>
"""

SVG_FISHBONE = """
<svg viewBox="0 0 640 240" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:620px;height:auto;margin:10px auto;display:block;">
  <rect x="4" y="4" width="632" height="232" rx="16" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>
  <text x="320" y="26" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">مخطط إيشيكاوا (عظمة السمكة / السبب والأثر — Fishbone Diagram)</text>
  <line x1="145" y1="125" x2="575" y2="125" stroke="#1e3a8a" stroke-width="4"/>
  <polygon points="575,125 608,95 608,155" fill="#3b82f6"/>
  <path d="M 145 80 Q 45 80 35 125 Q 45 170 145 170 Z" fill="#dc2626"/>
  <text x="95" y="121" fill="#ffffff" font-size="11.5" font-weight="bold" text-anchor="middle">المشكلة</text>
  <text x="95" y="137" fill="#fee2e2" font-size="9.5" text-anchor="middle">(الأثر / الخلل)</text>

  <line x1="215" y1="125" x2="265" y2="55" stroke="#2563eb" stroke-width="2.5"/>
  <rect x="225" y="38" width="80" height="22" rx="6" fill="#dbeafe" stroke="#3b82f6"/>
  <text x="265" y="53" fill="#1e40af" font-size="10.5" font-weight="bold" text-anchor="middle">الأفراد</text>
  <line x1="235" y1="97" x2="205" y2="97" stroke="#64748b" stroke-width="1.5"/>
  <text x="198" y="94" fill="#475569" font-size="8.5" text-anchor="end">التدريب</text>

  <line x1="345" y1="125" x2="395" y2="55" stroke="#2563eb" stroke-width="2.5"/>
  <rect x="355" y="38" width="80" height="22" rx="6" fill="#dbeafe" stroke="#3b82f6"/>
  <text x="395" y="53" fill="#1e40af" font-size="10.5" font-weight="bold" text-anchor="middle">الآلات</text>
  <line x1="365" y1="97" x2="335" y2="97" stroke="#64748b" stroke-width="1.5"/>
  <text x="328" y="94" fill="#475569" font-size="8.5" text-anchor="end">الصيانة</text>

  <line x1="475" y1="125" x2="525" y2="55" stroke="#2563eb" stroke-width="2.5"/>
  <rect x="485" y="38" width="80" height="22" rx="6" fill="#dbeafe" stroke="#3b82f6"/>
  <text x="525" y="53" fill="#1e40af" font-size="10.5" font-weight="bold" text-anchor="middle">الأساليب</text>
  <line x1="495" y1="97" x2="465" y2="97" stroke="#64748b" stroke-width="1.5"/>
  <text x="458" y="94" fill="#475569" font-size="8.5" text-anchor="end">الإجراءات</text>

  <line x1="215" y1="125" x2="265" y2="195" stroke="#0d9488" stroke-width="2.5"/>
  <rect x="225" y="192" width="80" height="22" rx="6" fill="#ccfbf1" stroke="#14b8a6"/>
  <text x="265" y="207" fill="#115e59" font-size="10.5" font-weight="bold" text-anchor="middle">المواد</text>
  <line x1="235" y1="153" x2="205" y2="153" stroke="#64748b" stroke-width="1.5"/>
  <text x="198" y="150" fill="#475569" font-size="8.5" text-anchor="end">الخامات</text>

  <line x1="345" y1="125" x2="395" y2="195" stroke="#0d9488" stroke-width="2.5"/>
  <rect x="355" y="192" width="80" height="22" rx="6" fill="#ccfbf1" stroke="#14b8a6"/>
  <text x="395" y="207" fill="#115e59" font-size="10.5" font-weight="bold" text-anchor="middle">القياس</text>
  <line x1="365" y1="153" x2="335" y2="153" stroke="#64748b" stroke-width="1.5"/>
  <text x="328" y="150" fill="#475569" font-size="8.5" text-anchor="end">المعايرة</text>

  <line x1="475" y1="125" x2="525" y2="195" stroke="#0d9488" stroke-width="2.5"/>
  <rect x="485" y="192" width="80" height="22" rx="6" fill="#ccfbf1" stroke="#14b8a6"/>
  <text x="525" y="207" fill="#115e59" font-size="10.5" font-weight="bold" text-anchor="middle">البيئة</text>
  <line x1="495" y1="153" x2="465" y2="153" stroke="#64748b" stroke-width="1.5"/>
  <text x="458" y="150" fill="#475569" font-size="8.5" text-anchor="end">ظروف العمل</text>
</svg>
"""

SVG_SEVEN_TOOLS = """
<svg viewBox="0 0 640 130" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:620px;height:auto;margin:8px auto;display:block;">
  <rect x="4" y="4" width="632" height="122" rx="14" fill="#eef2ff" stroke="#a5b4fc" stroke-width="1.5"/>
  <text x="320" y="25" fill="#312e81" font-size="12" font-weight="bold" text-anchor="middle">أدوات الجودة السبع البسيطة (تحل 95% من مشكلات الجودة)</text>
  <g font-size="9.5" font-weight="bold" text-anchor="middle">
    <rect x="542" y="40" width="82" height="72" rx="8" fill="#4338ca"/>
    <text x="583" y="68" fill="#ffffff">1. عظمة</text>
    <text x="583" y="84" fill="#c7d2fe">السمكة</text>

    <rect x="454" y="40" width="82" height="72" rx="8" fill="#4f46e5"/>
    <text x="495" y="68" fill="#ffffff">2. قوائم</text>
    <text x="495" y="84" fill="#c7d2fe">التحقق</text>

    <rect x="366" y="40" width="82" height="72" rx="8" fill="#6366f1"/>
    <text x="407" y="68" fill="#ffffff">3. مخطط</text>
    <text x="407" y="84" fill="#e0e7ff">باريتو 80/20</text>

    <rect x="278" y="40" width="82" height="72" rx="8" fill="#4338ca"/>
    <text x="319" y="68" fill="#ffffff">4. المدرج</text>
    <text x="319" y="84" fill="#c7d2fe">التكراري</text>

    <rect x="190" y="40" width="82" height="72" rx="8" fill="#4f46e5"/>
    <text x="231" y="68" fill="#ffffff">5. مخطط</text>
    <text x="231" y="84" fill="#c7d2fe">التحكم</text>

    <rect x="102" y="40" width="82" height="72" rx="8" fill="#6366f1"/>
    <text x="143" y="68" fill="#ffffff">6. مخطط</text>
    <text x="143" y="84" fill="#e0e7ff">التشتت</text>

    <rect x="14" y="40" width="82" height="72" rx="8" fill="#4338ca"/>
    <text x="55" y="68" fill="#ffffff">7. مخطط</text>
    <text x="55" y="84" fill="#c7d2fe">التدفق</text>
  </g>
</svg>
"""

SVG_AWARDS_LEGACY = """
<svg viewBox="0 0 360 150" xmlns="http://www.w3.org/2000/svg" style="width:100%;max-width:340px;height:auto;">
  <rect x="4" y="4" width="352" height="142" rx="14" fill="#fdf4ff" stroke="#f0abfc" stroke-width="1.5"/>
  <text x="180" y="26" fill="#701a75" font-size="11.5" font-weight="bold" text-anchor="middle">أوسمة عالمية وأثر إداري مستمر</text>
  <circle cx="285" cy="78" r="26" fill="#f59e0b" stroke="#b45309" stroke-width="2.5"/>
  <polygon points="275,102 268,132 285,122 302,132 295,102" fill="#dc2626"/>
  <text x="285" y="82" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">JUSE</text>

  <rect x="22" y="42" width="215" height="26" rx="6" fill="#fae8ff" stroke="#e879f9"/>
  <text x="130" y="59" fill="#86198f" font-size="9.5" font-weight="bold" text-anchor="middle">TQM &amp; ISO 9001 (الجودة الشاملة)</text>

  <rect x="22" y="75" width="215" height="26" rx="6" fill="#fae8ff" stroke="#e879f9"/>
  <text x="130" y="92" fill="#86198f" font-size="9.5" font-weight="bold" text-anchor="middle">Lean &amp; Six Sigma (تقليل الهدر)</text>

  <rect x="22" y="108" width="215" height="26" rx="6" fill="#fae8ff" stroke="#e879f9"/>
  <text x="130" y="125" fill="#86198f" font-size="9.5" font-weight="bold" text-anchor="middle">القيادة التشاركية وإدارة المخاطر</text>
</svg>
"""

HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>كاورو إيشيكاوا وإدارة الجودة الشاملة — عرض تقديمي متكامل</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
  <style>
    @page {{
      size: A4;
      margin: 14mm 14mm 16mm 14mm;
      @bottom-center {{
        content: "عرض إدارة الجودة — كاورو إيشيكاوا (Kaoru Ishikawa) | صفحة " counter(page) " من " counter(pages);
        font-family: 'Cairo', 'Noto Sans Arabic', sans-serif;
        font-size: 9pt;
        color: #64748b;
      }}
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      font-family: 'Cairo', 'Noto Sans Arabic', 'Amiri', Tahoma, sans-serif;
      background-color: #f1f5f9;
      color: #1e293b;
      line-height: 1.75;
      font-size: 11pt;
      direction: rtl;
    }}

    .container {{
      max-width: 960px;
      margin: 0 auto;
      background: #ffffff;
      padding: 28px 34px;
      border-radius: 16px;
      box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
    }}

    @media print {{
      body {{ background: #ffffff; }}
      .container {{ box-shadow: none; padding: 0; max-width: 100%; }}
      .no-print {{ display: none !important; }}
      .page-break {{ page-break-before: always; }}
      .card, .quote-box, .tools-grid {{ break-inside: avoid; }}
    }}

    .hero {{
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 60%, #2563eb 100%);
      color: #ffffff;
      padding: 28px 30px;
      border-radius: 16px;
      margin-bottom: 24px;
    }}

    .hero-badge {{
      display: inline-block;
      background: rgba(251, 191, 36, 0.2);
      border: 1px solid #fbbf24;
      color: #fde68a;
      padding: 4px 14px;
      border-radius: 999px;
      font-size: 9.5pt;
      font-weight: 700;
      margin-bottom: 10px;
    }}

    .hero h1 {{
      font-size: 21pt;
      font-weight: 800;
      margin-bottom: 8px;
      line-height: 1.35;
    }}

    .hero p {{
      font-size: 11pt;
      color: #dbeafe;
      max-width: 720px;
    }}

    .web-toolbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: #e2e8f0;
      padding: 10px 18px;
      border-radius: 10px;
      margin-bottom: 20px;
    }}

    .btn-print {{
      background: #1e3a8a;
      color: #ffffff;
      border: none;
      padding: 8px 18px;
      border-radius: 8px;
      font-family: inherit;
      font-weight: 700;
      cursor: pointer;
      font-size: 10pt;
    }}

    .speaker-header {{
      display: flex;
      align-items: center;
      gap: 12px;
      background: #eff6ff;
      border-right: 6px solid #1d4ed8;
      padding: 12px 18px;
      border-radius: 10px;
      margin: 22px 0 16px 0;
    }}

    .speaker-header.partner {{
      background: #f0fdf4;
      border-right-color: #059669;
    }}

    .speaker-tag {{
      background: #1d4ed8;
      color: #fff;
      font-weight: 800;
      padding: 4px 12px;
      border-radius: 8px;
      font-size: 10pt;
      white-space: nowrap;
    }}

    .speaker-header.partner .speaker-tag {{ background: #059669; }}

    .speaker-title {{
      font-size: 13pt;
      font-weight: 800;
      color: #0f172a;
    }}

    .card {{
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 14px;
      padding: 18px 20px;
      margin-bottom: 18px;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }}

    .card-grid {{
      display: flex;
      gap: 20px;
      align-items: center;
      justify-content: space-between;
    }}

    .card-text {{ flex: 1.4; }}
    .card-visual {{ flex: 1; text-align: center; }}

    h2.sec-title {{
      font-size: 12.5pt;
      font-weight: 800;
      color: #1e3a8a;
      margin-bottom: 8px;
    }}

    .partner-sec h2.sec-title {{ color: #065f46; }}

    p {{ margin-bottom: 10px; text-align: justify; }}

    .discussion-pill {{
      background: #fef3c7;
      border: 1px dashed #d97706;
      color: #92400e;
      padding: 8px 14px;
      border-radius: 10px;
      font-weight: 700;
      font-size: 10pt;
      margin: 8px 0;
    }}

    .quote-box {{
      background: linear-gradient(to left, #ecfdf5, #f8fafc);
      border-right: 4px solid #10b981;
      padding: 12px 16px;
      border-radius: 8px;
      font-weight: 700;
      color: #064e3b;
      margin: 10px 0;
    }}

    .tools-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 10px;
      margin-top: 12px;
    }}

    .tool-item {{
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-right: 4px solid #4f46e5;
      border-radius: 10px;
      padding: 10px 14px;
    }}

    .tool-item strong {{
      color: #312e81;
      display: block;
      margin-bottom: 3px;
      font-size: 10.5pt;
    }}

    .tool-item span {{ font-size: 9.8pt; color: #334155; }}

    .awards-list {{ list-style: none; margin-top: 8px; }}
    .awards-list li {{
      padding: 6px 12px;
      background: #fdf4ff;
      border-right: 3px solid #c026d3;
      border-radius: 6px;
      margin-bottom: 6px;
      font-size: 10pt;
    }}

    .footer-note {{
      text-align: center;
      margin-top: 22px;
      padding: 14px;
      background: #0f172a;
      color: #f8fafc;
      border-radius: 12px;
      font-weight: 700;
    }}
  </style>
</head>
<body>
  <div class="container">
    <div class="web-toolbar no-print">
      <span><strong>نسخة العرض التفاعلية (Web &amp; Print Ready)</strong></span>
      <button class="btn-print" onclick="window.print()">طباعة / حفظ كـ PDF</button>
    </div>

    <div class="hero">
      <div class="hero-badge">إدارة الجودة الشاملة • المدرسة اليابانية</div>
      <h1>كاورو إيشيكاوا (Kaoru Ishikawa) وفلسفة الجودة الشاملة</h1>
      <p>من التساؤل الواقعي حول جودة الصناعة المحلية والعالمية، إلى أدوات الجودة السبع ومخطط عظمة السمكة وتطبيقاتها المعاصرة.</p>
    </div>

    <div class="speaker-header">
      <span class="speaker-tag">الجزء الأول</span>
      <span class="speaker-title">المدخل التفاعلي، نشأة إيشيكاوا، مفهوم CWQC، والربط المحلي</span>
    </div>

    <div class="card">
      <div class="card-grid">
        <div class="card-text">
          <h2 class="sec-title">1. مدخل تفاعلي: قصة القلم ومقارنة الجودة</h2>
          <p>السلام عليكم، مرحباً كيفكم شباب؟ شو الأخبار؟ الله يعطيه العافية الدكتور، محاضرته كالعادة كانت رائعة وشكراً له.</p>
          <p>هلق بصراحة مسكت الـ <strong>marker</strong> وعم أتطلع على وين مصنوع، ومكتوب إنه من الصين وشكله ظريف. برأيكم لو كان هاد القلم مصنوع بسوريا كيف رح يكون؟ أسوأ ولا أحسن؟ وليش؟</p>
          <div class="discussion-pill">⏱ وقفة نقاش مع الطلاب (دقيقة واحدة): مقارنة الصناعة المحلية والصينية واليابانية</div>
          <p>ممكن فعلاً نعمل وننافس الصين إذا اشتغلنا على حالنا، بس السؤال الجوهري بموضوع اليوم: هل بنحسن نتحدى اليابان بصناعة الأقلام أو نصل لمستواهم؟ والجواب غالباً لأ، لأن اليابان سابقة بسنوات طويلة بالمنهجية الصناعية، وقد يكون عنا فرصة ننافس بأسعار أو حلول معينة، بس المنافسة مع اليابان بالجودة والانضباط المؤسسي صعبة جداً. برأيكم شو السبب؟</p>
        </div>
        <div class="card-visual">{SVG_MARKER_COMPARE}</div>
      </div>
    </div>

    <div class="card">
      <div class="card-grid">
        <div class="card-text">
          <h2 class="sec-title">2. نشأة كاورو إيشيكاوا وتكوين شخصيته العلمية</h2>
          <p>أكيد الجد والعمل والقوانين والتعليم أشياء أساسية، بس أحد أبرز أسباب الجودة اللي وصلتلها اليابان هي العقول الإدارية في الجودة، ومن أهم الأسماء اللي أسست لهالمفاهيم عائلة إيشيكاوا: <strong>إيتشيرو إيشيكاوا</strong> و<strong>كاورو إيشيكاوا</strong>.</p>
          <p>إيتشيرو إيشيكاوا كان من أبرز قادة القطاع الصناعي والهندسي في اليابان وأول رئيس لاتحاد العلماء والمهندسين اليابانيين (<strong>JUSE</strong>). وابنه كاورو إيشيكاوا وُلد عام <strong>1915</strong>، وتخرج من جامعة طوكيو عام <strong>1939</strong> في الكيمياء التطبيقية، واشتغل في شركة نيسان للوقود وخدم ضابطاً فنياً في البحرية اليابانية.</p>
          <p>من هون تكوّنت شخصيته العلمية: أولاً استفاد من بيئة والده الصناعية والاتحاد الهندسي، وثانياً من تجربته العملية والقيادية في ظروف صعبة، ففهم أن العنصر الأهم في أي مؤسسة هو <strong>العقل البشري وتطويره</strong>، مو الآلة وحدها.</p>
        </div>
        <div class="card-visual">{SVG_ISHIKAWA_BIO}</div>
      </div>
    </div>

    <div class="card">
      <div class="card-grid">
        <div class="card-text">
          <h2 class="sec-title">3. الرقابة الشاملة على الجودة (CWQC) والعميل الداخلي</h2>
          <p>عام <strong>1947</strong> التحق كاورو إيشيكاوا بجامعة طوكيو أستاذاً، وانضم لمجموعة أبحاث الجودة في اتحاد JUSE، وطوّر مفهوم <strong>الرقابة الشاملة على الجودة على مستوى الشركة (CWQC - Company-Wide Quality Control)</strong>.</p>
          <p>الفكرة ببساطة إنو الجودة ما عادت محصورة بقسم الفحص أو مهندسي الجودة، بل صارت مسؤولية كل شخص بالشركة من الإدارة العليا للخطوط الإنتاجية، وبكل مراحل المنتج.</p>
          <div class="quote-box">مبدأ العميل الداخلي (Internal Customer): «العملية التالية هي عميلك» — كل موظف أو قسم يسلّم عملاً متقناً للقسم الذي يليه لمنع تراكم الأخطاء.</div>
        </div>
        <div class="card-visual">{SVG_CWQC_CUSTOMER}</div>
      </div>
    </div>

    <div class="card">
      <div class="card-grid">
        <div class="card-text">
          <h2 class="sec-title">4. الخاتمة والربط بالواقع المحلي (نموذج صناعي)</h2>
          <p>نحن كسوريين كيف ممكن نقرّب من هاد المستوى؟ أكيد بالانضباط، والتدريب المستمر، ومراقبة كل خطوة بالتصنيع. وإذا سألنا: هل في نموذج محلي عم يحاول يطبّق مبادئ الجودة والاهتمام بالتفاصيل حتى بدون أتمتة وروبوتات متقدمة؟</p>
          <p>نعم، في تجارب محلية مثل <strong>شركة النسمة لصناعة الحقائب</strong> اللي حاولت تقدم حقائب سفر بمتانة وأسعار منافسة وتبتكر حلول تناسب السوق والظروف الصعبة، بس بنفس الوقت بنشوف إنو نجاح المصنع وإدارته الجيدة لحالهم ما بيكفوا إذا غاب الدعم والحماية العادلة للسوق، مثل دخول بضائع مستوردة أو معفاة من الرسوم بمواسم الذروة مثل موسم الحج، مما يسبب ركوداً وتضرراً للعمال حتى لو كانت الإدارة والمنتج جيدين.</p>
          <p><strong>لهون بكون خلصت كلامي، وشكراً كتير لحسن استماعكم، ورح يكمل معكم زميلي ليشرح كيف إيشيكاوا حوّل هالفلسفة لأدوات عملية وكيف بقي أثرها لليوم.</strong></p>
        </div>
        <div class="card-visual">{SVG_LOCAL_CASE}</div>
      </div>
    </div>

    <div class="page-break"></div>

    <div class="speaker-header partner">
      <span class="speaker-tag">الجزء الثاني (الزميل)</span>
      <span class="speaker-title">مخطط عظمة السمكة، أدوات الجودة السبع، التكريمات، والأثر الحديث</span>
    </div>

    <div class="card partner-sec">
      <h2 class="sec-title">5. مخطط عظمة السمكة / مخطط إيشيكاوا (Fishbone Diagram)</h2>
      <p>يعطيكم العافية جميعاً، وشكراً لزميلي على هالمدخل الواقعي والواضح. بعد ما شفنا فلسفة كاورو إيشيكاوا (1915–1989) وكيف حوّل الجودة من مجرد فحص للمنتجات النهائية إلى ثقافة شاملة تشارك فيها كل مستويات المؤسسة، خلونا نشوف <strong>الأدوات العملية</strong> اللي ابتكرها لحتى يقدر أي شخص يطبّق هالشي.</p>
      <p>أبرز أداة ارتبطت باسمه هي <strong>مخطط عظمة السمكة أو مخطط إيشيكاوا (Cause-and-Effect Diagram)</strong>؛ وهي أداة بصرية منظمة لتحليل المشكلات وتحديد أسبابها الجذرية عبر ربط المشكلة بالأساس ووضع الأسباب المحتملة كنظام لتبسيط تحسين الجودة وحل المشكلات بشكل منهجي.</p>
      {SVG_FISHBONE}
      <p><strong>مكوّنات المخطط وخطوات بنائه:</strong> نضع المشكلة بوضوح في <strong>الرأس</strong>، ونرسم خطاً أفقياً يمثل <strong>العمود الفقري</strong>، ثم نرسم <strong>العظام الرئيسية</strong> كفروع مائلة تمثل الفئات الكبرى (الأفراد، الأساليب، الآلات، المواد، القياس، البيئة)، ثم نضيف <strong>العظام الفرعية</strong> عبر العصف الذهني وسؤال <strong>«لماذا؟»</strong> للوصول إلى الجذر الحقيقي.</p>
      <p><strong>المزايا والقيود:</strong> ينظّم العصف الذهني ويعرض كل الأسباب المحتملة في صورة واحدة ويكشف تكرار الأسباب، لكنه قد يصبح معقداً في المشكلات شديدة التشابك ولا يُظهر الوزن النسبي أو العلاقات المتبادلة بين الأسباب دون بيانات داعمة.</p>
    </div>

    <div class="card partner-sec">
      <h2 class="sec-title">6. أدوات الجودة السبع البسيطة (The 7 Basic Quality Tools)</h2>
      <p>ابتكر أو جمع إيشيكاوا سبع تقنيات رسومية بسيطة تحل نحو <strong>95%</strong> من مشكلات الجودة دون الحاجة لإحصاء معقد، لتمكين العمال العاديين من حل المشكلات بأنفسهم:</p>
      {SVG_SEVEN_TOOLS}
      <div class="tools-grid">
        <div class="tool-item">
          <strong>1. مخطط إيشيكاوا (عظمة السمكة / السبب والأثر)</strong>
          <span>تحديد المشكلة وأسبابها المحتملة للوصول إلى الجذور الحقيقية للخلل.</span>
        </div>
        <div class="tool-item">
          <strong>2. قوائم التحقق (Check Sheets)</strong>
          <span>أداة بسيطة لجمع البيانات وتسجيل تكرار الأخطاء بشكل منظم.</span>
        </div>
        <div class="tool-item">
          <strong>3. مخطط باريتو (Pareto Chart)</strong>
          <span>يرتب المشكلات من الأكثر تأثيراً إلى الأقل وفق قاعدة 80/20 (80% من المشكلات تنتج عن 20% من الأسباب).</span>
        </div>
        <div class="tool-item">
          <strong>4. المدرج التكراري (Histogram)</strong>
          <span>رسم بياني يوضح توزيع البيانات وانتشارها عبر فئات مختلفة.</span>
        </div>
        <div class="tool-item">
          <strong>5. مخطط التحكم (Control Chart)</strong>
          <span>يراقب استقرار العملية عبر الزمن ويكشف الانحرافات غير الطبيعية مبكراً.</span>
        </div>
        <div class="tool-item">
          <strong>6. مخطط التشتت (Scatter Diagram)</strong>
          <span>يختبر وجود علاقة أو ارتباط بين متغيرين رقميين.</span>
        </div>
        <div class="tool-item" style="grid-column: span 2;">
          <strong>7. مخطط التدفق الانسيابي (Flowchart)</strong>
          <span>يرسم خطوات العملية بالترتيب لكشف الحلقات الزائدة أو نقاط التعثر والاختناق.</span>
        </div>
      </div>
    </div>

    <div class="card partner-sec">
      <div class="card-grid">
        <div class="card-text">
          <h2 class="sec-title">7. أبرز الجوائز وأثره في الإدارة الحديثة</h2>
          <ul class="awards-list">
            <li><strong>جائزة ديمنج للأفراد (1952):</strong> من اتحاد العلماء والمهندسين اليابانيين (JUSE) تقديراً لإسهاماته في نظرية الرقابة الإحصائية وتطبيقها.</li>
            <li><strong>جائزة غرانت (1972) وميدالية شوارت (1982–1983):</strong> من الجمعية الأمريكية للجودة (ASQ) للقيادة الفنية المتميزة.</li>
            <li><strong>وسام الكنز المقدس من الدرجة الثانية (1988):</strong> من إمبراطور اليابان للنهوض بالاقتصاد والصناعة، بالإضافة إلى تخليد اسمه في جائزة وميدالية إيشيكاوا.</li>
          </ul>
          <p style="margin-top:8px;"><strong>أثره في الإدارة الحديثة:</strong> تشكّل أفكاره الأساس النظري لـ <strong>إدارة الجودة الشاملة (TQM)</strong> ومعايير <strong>ISO 9001</strong>، وتعتمد منهجيات <strong>Lean</strong> و<strong>Six Sigma</strong> يومياً على مخطط عظمة السمكة لتقليل الهدر، فضلاً عن ترسيخ القيادة التشاركية وتمكين الموظفين.</p>
        </div>
        <div class="card-visual">{SVG_AWARDS_LEGACY}</div>
      </div>
    </div>

    <div class="footer-note">
      شكراً كثير لوقتكم واستماعكم، وإذا في أي سؤال أو نقاش عند الدكتور أو الشباب نحن جاهزين.
    </div>
  </div>
</body>
</html>
"""

def main():
    html_file = "ishikawa_presentation.html"
    pdf_file = "ishikawa_presentation.pdf"

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
    print(f"Generated Web HTML: {html_file}")

    HTML(string=HTML_CONTENT, base_url=".").write_pdf(pdf_file)
    print(f"Generated PDF: {pdf_file}")

if __name__ == "__main__":
    main()
