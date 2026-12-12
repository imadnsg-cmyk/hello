#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
مولّد العرض التقديمي والتقرير الأكاديمي الكامل حول رائد الجودة الياباني كاورو إيشيكاوا
يولّد نسختين:
1. نسخة ويب تفاعلية وأنيقة (ishikawa_presentation.html)
2. نسخة PDF جاهزة للطباعة والعرض (ishikawa_presentation.pdf) باستخدام WeasyPrint
"""

from weasyprint import HTML

VIS_MARKER_COMPARE = """
<div class="vis-box vis-blue">
  <div class="vis-title">مقارنة مستوى الجودة والتنافسية</div>
  <div class="marker-pen">
    <div class="pen-cap"></div>
    <div class="pen-body">QUALITY MARKER</div>
    <div class="pen-tip"></div>
  </div>
  <div class="vis-row-3">
    <div class="mini-pill pill-red">
      <strong>الصين</strong>
      <span>سعر وتنافسية</span>
    </div>
    <div class="mini-pill pill-green">
      <strong>سوريا</strong>
      <span>طموح وتطوير</span>
    </div>
    <div class="mini-pill pill-navy">
      <strong>اليابان</strong>
      <span>ريادة الجودة</span>
    </div>
  </div>
</div>
"""

VIS_ISHIKAWA_BIO = """
<div class="vis-box vis-amber">
  <div class="vis-title">مسيرة كاورو إيشيكاوا العلمية والعملية</div>
  <div class="timeline-grid">
    <div class="t-node">
      <span class="t-year">1915</span>
      <span class="t-dot"></span>
      <strong>الميلاد</strong>
      <small>طوكيو</small>
    </div>
    <div class="t-node">
      <span class="t-year">1939</span>
      <span class="t-dot"></span>
      <strong>جامعة طوكيو</strong>
      <small>كيمياء وبحرية</small>
    </div>
    <div class="t-node">
      <span class="t-year">1947</span>
      <span class="t-dot"></span>
      <strong>أستاذ واتحاد</strong>
      <small>JUSE</small>
    </div>
    <div class="t-node">
      <span class="t-year">1989</span>
      <span class="t-dot"></span>
      <strong>إرث عالمي</strong>
      <small>خالد</small>
    </div>
  </div>
</div>
"""

VIS_CWQC_CUSTOMER = """
<div class="vis-box vis-emerald">
  <div class="vis-title">سلسلة العميل الداخلي (CWQC)</div>
  <div class="flow-steps">
    <div class="f-step step-1">
      <strong>الإدارة والتصميم</strong>
      <span>مورّد داخلي</span>
    </div>
    <div class="f-arrow">⬅</div>
    <div class="f-step step-2">
      <strong>خط الإنتاج</strong>
      <span>عميل ومورّد</span>
    </div>
    <div class="f-arrow">⬅</div>
    <div class="f-step step-3">
      <strong>العميل النهائي</strong>
      <span>رضا وثقة</span>
    </div>
  </div>
  <div class="vis-caption">«العملية التالية هي عميلك — لا تمرر أي خطأ»</div>
</div>
"""

VIS_LOCAL_CASE = """
<div class="vis-box vis-slate">
  <div class="vis-title">تطبيق الجودة محلياً وتحديات السوق</div>
  <div class="local-split">
    <div class="suitcase-card">
      <div class="suitcase-handle"></div>
      <div class="suitcase-body">
        <strong>إنتاج محلي</strong>
        <span>متانة وابتكار</span>
      </div>
    </div>
    <div class="local-badges">
      <div class="badge-ok">✓ رقابة داخلية ومنافسة بالمتانة</div>
      <div class="badge-warn">! الحاجة لحماية عادلة ومنع الإغراق</div>
    </div>
  </div>
</div>
"""

VIS_FISHBONE = """
<div class="fishbone-wrapper">
  <div class="fb-header">مخطط إيشيكاوا (عظمة السمكة / السبب والأثر — Fishbone Diagram)</div>
  <div class="fb-diagram" dir="rtl">
    <div class="fb-tail">الأسباب<br>المحتملة</div>
    <div class="fb-body">
      <div class="fb-bones-row fb-top-bones">
        <div class="fb-bone">
          <div class="bone-label bone-blue">الأساليب</div>
          <div class="bone-sub">• الإجراءات والمعايير</div>
        </div>
        <div class="fb-bone">
          <div class="bone-label bone-blue">الآلات</div>
          <div class="bone-sub">• الصيانة والكفاءة</div>
        </div>
        <div class="fb-bone">
          <div class="bone-label bone-blue">الأفراد</div>
          <div class="bone-sub">• التدريب والمهارة</div>
        </div>
      </div>
      <div class="fb-spine">
        <span class="spine-text">العمود الفقري (تحليل السبب الجذري بسؤال: لماذا؟)</span>
        <span class="spine-arrow">◀</span>
      </div>
      <div class="fb-bones-row fb-bottom-bones">
        <div class="fb-bone">
          <div class="bone-sub">• ظروف مكان العمل</div>
          <div class="bone-label bone-teal">البيئة</div>
        </div>
        <div class="fb-bone">
          <div class="bone-sub">• دقة الفحص والمعايرة</div>
          <div class="bone-label bone-teal">القياس</div>
        </div>
        <div class="fb-bone">
          <div class="bone-sub">• جودة المواد الخام</div>
          <div class="bone-label bone-teal">المواد</div>
        </div>
      </div>
    </div>
    <div class="fb-head">
      <strong>المشكلة</strong>
      <span>(الأثر / الخلل)</span>
    </div>
  </div>
</div>
"""

VIS_SEVEN_TOOLS = """
<div class="seven-bar">
  <div class="seven-bar-title">أدوات الجودة السبع البسيطة (تحل 95% من مشكلات الجودة دون إحصاء معقد)</div>
  <div class="seven-pills">
    <div class="s-pill">1. عظمة السمكة</div>
    <div class="s-pill">2. قوائم التحقق</div>
    <div class="s-pill">3. باريتو 80/20</div>
    <div class="s-pill">4. المدرج التكراري</div>
    <div class="s-pill">5. مخطط التحكم</div>
    <div class="s-pill">6. مخطط التشتت</div>
    <div class="s-pill">7. مخطط التدفق</div>
  </div>
</div>
"""

VIS_AWARDS_LEGACY = """
<div class="vis-box vis-purple">
  <div class="vis-title">أوسمة عالمية وأثر إداري مستمر</div>
  <div class="awards-vis-layout">
    <div class="medal-badge">
      <div class="medal-circle">JUSE<br><small>ASQ</small></div>
      <div class="medal-ribbon"></div>
    </div>
    <div class="pillars-col">
      <div class="pillar-item">TQM &amp; ISO 9001 (الجودة الشاملة)</div>
      <div class="pillar-item">Lean &amp; Six Sigma (تقليل الهدر)</div>
      <div class="pillar-item">القيادة التشاركية وإدارة المخاطر</div>
    </div>
  </div>
</div>
"""

HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>كاورو إيشيكاوا وإدارة الجودة الشاملة — حلقة بحث</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">
  <style>
    @page {{
      size: A4;
      margin: 13mm 13mm 15mm 13mm;
      @bottom-center {{
        content: "حلقة بحث: كاورو إيشيكاوا | إشراف: د. أحمد سليم | إعداد: عماد و لؤي أحمد — صفحة " counter(page) " من " counter(pages);
        font-family: 'Cairo', 'Noto Sans Arabic', sans-serif;
        font-size: 8.5pt;
        color: #64748b;
      }}
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      font-family: 'Cairo', 'Noto Sans Arabic', Tahoma, sans-serif;
      background-color: #f1f5f9;
      color: #1e293b;
      line-height: 1.72;
      font-size: 10.8pt;
      direction: rtl;
    }}

    .container {{
      max-width: 960px;
      margin: 0 auto;
      background: #ffffff;
      padding: 26px 32px;
      border-radius: 16px;
      box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
    }}

    @media print {{
      body {{ background: #ffffff; }}
      .container {{ box-shadow: none; padding: 0; max-width: 100%; }}
      .no-print {{ display: none !important; }}
      .page-break {{ page-break-before: always; }}
      .card, .quote-box, .tools-grid, .fishbone-wrapper, .seven-bar {{ break-inside: avoid; }}
    }}

    .hero {{
      background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 60%, #2563eb 100%);
      color: #ffffff;
      padding: 24px 28px;
      border-radius: 16px;
      margin-bottom: 20px;
    }}

    .hero-badge {{
      display: inline-block;
      background: rgba(251, 191, 36, 0.2);
      border: 1px solid #fbbf24;
      color: #fde68a;
      padding: 3px 14px;
      border-radius: 999px;
      font-size: 9.5pt;
      font-weight: 700;
      margin-bottom: 8px;
    }}

    .hero h1 {{
      font-size: 20pt;
      font-weight: 800;
      margin-bottom: 6px;
      line-height: 1.35;
    }}

    .hero p {{
      font-size: 10.5pt;
      color: #dbeafe;
      margin: 0 0 14px 0;
    }}

    .meta-bar {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      border-top: 1px solid rgba(255, 255, 255, 0.2);
      padding-top: 12px;
      font-size: 9.8pt;
    }}

    .meta-chip {{
      background: rgba(255, 255, 255, 0.12);
      padding: 5px 12px;
      border-radius: 8px;
    }}

    .web-toolbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: #e2e8f0;
      padding: 10px 18px;
      border-radius: 10px;
      margin-bottom: 18px;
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
      padding: 10px 16px;
      border-radius: 10px;
      margin: 16px 0 14px 0;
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
      font-size: 12.5pt;
      font-weight: 800;
      color: #0f172a;
    }}

    .card {{
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 14px;
      padding: 16px 18px;
      margin-bottom: 15px;
      box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
    }}

    .card-grid {{
      display: flex;
      gap: 18px;
      align-items: center;
      justify-content: space-between;
    }}

    .card-text {{ flex: 1.45; }}
    .card-visual {{ flex: 1; min-width: 260px; }}

    h2.sec-title {{
      font-size: 12pt;
      font-weight: 800;
      color: #1e3a8a;
      margin-bottom: 8px;
    }}

    .partner-sec h2.sec-title {{ color: #065f46; }}

    p {{ margin-bottom: 8px; text-align: justify; }}

    .discussion-pill {{
      background: #fef3c7;
      border: 1px dashed #d97706;
      color: #92400e;
      padding: 7px 12px;
      border-radius: 9px;
      font-weight: 700;
      font-size: 9.5pt;
      margin: 8px 0;
    }}

    .quote-box {{
      background: linear-gradient(to left, #ecfdf5, #f8fafc);
      border-right: 4px solid #10b981;
      padding: 10px 14px;
      border-radius: 8px;
      font-weight: 700;
      color: #064e3b;
      margin: 8px 0;
      font-size: 10pt;
    }}

    .vis-box {{
      border-radius: 14px;
      padding: 14px;
      text-align: center;
    }}
    .vis-title {{
      font-size: 10pt;
      font-weight: 800;
      margin-bottom: 10px;
    }}
    .vis-blue {{ background: #eff6ff; border: 1.5px solid #93c5fd; color: #1e3a8a; }}
    .vis-amber {{ background: #fffbeb; border: 1.5px solid #fcd34d; color: #92400e; }}
    .vis-emerald {{ background: #ecfdf5; border: 1.5px solid #6ee7b7; color: #065f46; }}
    .vis-slate {{ background: #f8fafc; border: 1.5px solid #cbd5e1; color: #1e293b; }}
    .vis-purple {{ background: #fdf4ff; border: 1.5px solid #f0abfc; color: #701a75; }}

    .marker-pen {{
      display: flex;
      align-items: center;
      justify-content: center;
      margin: 8px auto 12px auto;
      direction: ltr;
    }}
    .pen-cap {{ width: 16px; height: 22px; background: #60a5fa; border-radius: 4px 0 0 4px; }}
    .pen-body {{
      background: #1e3a8a;
      color: #fff;
      font-size: 9pt;
      font-weight: 800;
      padding: 3px 16px;
      letter-spacing: 0.5px;
    }}
    .pen-tip {{
      width: 0; height: 0;
      border-top: 9px solid transparent;
      border-bottom: 9px solid transparent;
      border-left: 16px solid #2563eb;
    }}
    .vis-row-3 {{
      display: flex;
      gap: 6px;
      justify-content: space-between;
    }}
    .mini-pill {{
      flex: 1;
      background: #fff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 6px 4px;
      font-size: 8.8pt;
    }}
    .mini-pill strong {{ display: block; font-size: 9.5pt; }}
    .pill-red strong {{ color: #dc2626; }}
    .pill-green strong {{ color: #059669; }}
    .pill-navy {{ background: #1e3a8a; color: #fff; border-color: #1e3a8a; }}
    .pill-navy strong {{ color: #fbbf24; }}

    .timeline-grid {{
      display: flex;
      justify-content: space-between;
      gap: 4px;
      position: relative;
      padding-top: 4px;
    }}
    .t-node {{
      flex: 1;
      background: #ffffff;
      border: 1px solid #fde68a;
      border-radius: 8px;
      padding: 6px 3px;
    }}
    .t-year {{
      display: block;
      font-weight: 800;
      color: #b45309;
      font-size: 9.5pt;
    }}
    .t-dot {{
      display: inline-block;
      width: 9px;
      height: 9px;
      background: #d97706;
      border-radius: 50%;
      margin: 3px 0;
    }}
    .t-node strong {{ display: block; font-size: 8.8pt; color: #451a03; }}
    .t-node small {{ display: block; font-size: 8pt; color: #78350f; }}

    .flow-steps {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
      margin: 8px 0;
    }}
    .f-step {{
      flex: 1;
      color: #fff;
      border-radius: 9px;
      padding: 8px 4px;
      font-size: 8.5pt;
    }}
    .f-step strong {{ display: block; font-size: 9pt; }}
    .step-1 {{ background: #047857; }}
    .step-2 {{ background: #059669; }}
    .step-3 {{ background: #10b981; }}
    .f-arrow {{ font-weight: 800; color: #047857; font-size: 12pt; }}
    .vis-caption {{ font-size: 8.8pt; font-weight: 700; color: #064e3b; margin-top: 6px; }}

    .local-split {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .suitcase-card {{
      width: 90px;
      text-align: center;
    }}
    .suitcase-handle {{
      width: 32px;
      height: 8px;
      border: 3px solid #334155;
      border-bottom: none;
      border-radius: 5px 5px 0 0;
      margin: 0 auto;
    }}
    .suitcase-body {{
      background: #334155;
      color: #fff;
      border-radius: 9px;
      padding: 10px 6px;
      font-size: 8.5pt;
    }}
    .suitcase-body strong {{ display: block; font-size: 9.2pt; }}
    .local-badges {{
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }}
    .badge-ok {{
      background: #dcfce7;
      border: 1px solid #86efac;
      color: #166534;
      padding: 6px 8px;
      border-radius: 7px;
      font-size: 8.8pt;
      font-weight: 700;
    }}
    .badge-warn {{
      background: #fee2e2;
      border: 1px solid #fca5a5;
      color: #991b1b;
      padding: 6px 8px;
      border-radius: 7px;
      font-size: 8.8pt;
      font-weight: 700;
    }}

    .fishbone-wrapper {{
      background: #f8fafc;
      border: 1.5px solid #94a3b8;
      border-radius: 14px;
      padding: 14px;
      margin: 12px 0;
    }}
    .fb-header {{
      text-align: center;
      font-weight: 800;
      color: #0f172a;
      font-size: 11pt;
      margin-bottom: 12px;
    }}
    .fb-diagram {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }}
    .fb-tail {{
      background: #3b82f6;
      color: #fff;
      font-weight: 800;
      font-size: 9pt;
      padding: 14px 10px;
      border-radius: 10px;
      text-align: center;
      min-width: 68px;
    }}
    .fb-body {{
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 8px;
    }}
    .fb-bones-row {{
      display: flex;
      justify-content: space-around;
      gap: 8px;
    }}
    .fb-bone {{
      flex: 1;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 9px;
      padding: 6px 8px;
      text-align: center;
    }}
    .bone-label {{
      font-weight: 800;
      font-size: 9.5pt;
      padding: 3px 8px;
      border-radius: 6px;
      margin-bottom: 3px;
    }}
    .fb-bottom-bones .bone-label {{ margin-bottom: 0; margin-top: 3px; }}
    .bone-blue {{ background: #dbeafe; color: #1e40af; border: 1px solid #93c5fd; }}
    .bone-teal {{ background: #ccfbf1; color: #115e59; border: 1px solid #5eead4; }}
    .bone-sub {{ font-size: 8.5pt; color: #475569; font-weight: 600; }}
    .fb-spine {{
      background: #1e3a8a;
      color: #ffffff;
      padding: 5px 12px;
      border-radius: 999px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 9pt;
      font-weight: 700;
    }}
    .fb-head {{
      background: #dc2626;
      color: #ffffff;
      padding: 16px 14px;
      border-radius: 28px 10px 10px 28px;
      text-align: center;
      min-width: 96px;
    }}
    .fb-head strong {{ display: block; font-size: 11pt; }}
    .fb-head span {{ font-size: 8.5pt; color: #fee2e2; }}

    .seven-bar {{
      background: #eef2ff;
      border: 1.5px solid #a5b4fc;
      border-radius: 12px;
      padding: 12px;
      margin: 10px 0;
      text-align: center;
    }}
    .seven-bar-title {{
      font-weight: 800;
      color: #312e81;
      font-size: 10.5pt;
      margin-bottom: 8px;
    }}
    .seven-pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      justify-content: center;
    }}
    .s-pill {{
      background: #4338ca;
      color: #ffffff;
      padding: 5px 10px;
      border-radius: 8px;
      font-size: 8.8pt;
      font-weight: 700;
    }}

    .tools-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 9px;
      margin-top: 10px;
    }}

    .tool-item {{
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-right: 4px solid #4f46e5;
      border-radius: 9px;
      padding: 8px 12px;
    }}

    .tool-item strong {{
      color: #312e81;
      display: block;
      margin-bottom: 2px;
      font-size: 10pt;
    }}

    .tool-item span {{ font-size: 9.3pt; color: #334155; }}

    .awards-vis-layout {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .medal-badge {{ width: 64px; text-align: center; }}
    .medal-circle {{
      width: 54px;
      height: 54px;
      border-radius: 50%;
      background: #f59e0b;
      border: 3px solid #b45309;
      color: #fff;
      font-weight: 800;
      font-size: 9.5pt;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      margin: 0 auto;
      line-height: 1.1;
    }}
    .medal-ribbon {{
      width: 24px;
      height: 16px;
      background: #dc2626;
      margin: -2px auto 0 auto;
      border-radius: 0 0 4px 4px;
    }}
    .pillars-col {{
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }}
    .pillar-item {{
      background: #fae8ff;
      border: 1px solid #e879f9;
      color: #86198f;
      padding: 5px 8px;
      border-radius: 7px;
      font-size: 8.6pt;
      font-weight: 700;
    }}

    .awards-list {{ list-style: none; margin-top: 6px; }}
    .awards-list li {{
      padding: 6px 12px;
      background: #fdf4ff;
      border-right: 3px solid #c026d3;
      border-radius: 6px;
      margin-bottom: 6px;
      font-size: 9.8pt;
    }}

    .footer-note {{
      text-align: center;
      margin-top: 18px;
      padding: 12px;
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
      <div class="hero-badge">حلقة بحث • إدارة الجودة الشاملة — المدرسة اليابانية</div>
      <h1>كاورو إيشيكاوا (Kaoru Ishikawa) وفلسفة الجودة الشاملة</h1>
      <p>من التساؤل الواقعي حول جودة الصناعة المحلية والعالمية، إلى أدوات الجودة السبع ومخطط عظمة السمكة وتطبيقاتها المعاصرة.</p>
      <div class="meta-bar">
        <div class="meta-chip"><strong>الدكتور المشرف:</strong> د. أحمد سليم</div>
        <div class="meta-chip"><strong>إعداد وتقديم:</strong> عماد، لؤي أحمد</div>
      </div>
    </div>

    <div class="speaker-header">
      <span class="speaker-tag">الجزء الأول (عماد)</span>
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
        <div class="card-visual">{VIS_MARKER_COMPARE}</div>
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
        <div class="card-visual">{VIS_ISHIKAWA_BIO}</div>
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
        <div class="card-visual">{VIS_CWQC_CUSTOMER}</div>
      </div>
    </div>

    <div class="card">
      <div class="card-grid">
        <div class="card-text">
          <h2 class="sec-title">4. الخاتمة والربط بالواقع المحلي (نموذج صناعي)</h2>
          <p>نحن كسوريين كيف ممكن نقرّب من هاد المستوى؟ أكيد بالانضباط، والتدريب المستمر، ومراقبة كل خطوة بالتصنيع. وإذا سألنا: هل في نموذج محلي عم يحاول يطبّق مبادئ الجودة والاهتمام بالتفاصيل حتى بدون أتمتة وروبوتات متقدمة؟</p>
          <p>نعم، في تجارب محلية مثل <strong>شركة النسمة لصناعة الحقائب</strong> اللي حاولت تقدم حقائب سفر بمتانة وأسعار منافسة وتبتكر حلول تناسب السوق والظروف الصعبة، بس بنفس الوقت بنشوف إنو نجاح المصنع وإدارته الجيدة لحالهم ما بيكفوا إذا غاب الدعم والحماية العادلة للسوق، مثل دخول بضائع مستوردة أو معفاة من الرسوم بمواسم الذروة مثل موسم الحج، مما يسبب ركوداً وتضرراً للعمال حتى لو كانت الإدارة والمنتج جيدين.</p>
          <p><strong>لهون بكون خلصت كلامي، وشكراً كتير لحسن استماعكم، ورح يكمل معكم زميلي لؤي أحمد ليشرح كيف إيشيكاوا حوّل هالفلسفة لأدوات عملية وكيف بقي أثرها لليوم.</strong></p>
        </div>
        <div class="card-visual">{VIS_LOCAL_CASE}</div>
      </div>
    </div>

    <div class="page-break"></div>

    <div class="speaker-header partner">
      <span class="speaker-tag">الجزء الثاني (لؤي أحمد)</span>
      <span class="speaker-title">مخطط عظمة السمكة، أدوات الجودة السبع، التكريمات، والأثر الحديث</span>
    </div>

    <div class="card partner-sec">
      <h2 class="sec-title">5. مخطط عظمة السمكة / مخطط إيشيكاوا (Fishbone Diagram)</h2>
      <p>يعطيكم العافية جميعاً، وشكراً لزميلي عماد على هالمدخل الواقعي والواضح. بعد ما شفنا فلسفة كاورو إيشيكاوا (1915–1989) وكيف حوّل الجودة من مجرد فحص للمنتجات النهائية إلى ثقافة شاملة تشارك فيها كل مستويات المؤسسة، خلونا نشوف <strong>الأدوات العملية</strong> اللي ابتكرها لحتى يقدر أي شخص يطبّق هالشي.</p>
      <p>أبرز أداة ارتبطت باسمه هي <strong>مخطط عظمة السمكة أو مخطط إيشيكاوا (Cause-and-Effect Diagram)</strong>؛ وهي أداة بصرية منظمة لتحليل المشكلات وتحديد أسبابها الجذرية عبر ربط المشكلة بالأساس ووضع الأسباب المحتملة كنظام لتبسيط تحسين الجودة وحل المشكلات بشكل منهجي.</p>
      {VIS_FISHBONE}
      <p><strong>مكوّنات المخطط وخطوات بنائه:</strong> نضع المشكلة بوضوح في <strong>الرأس</strong>، ونرسم خطاً أفقياً يمثل <strong>العمود الفقري</strong>، ثم نرسم <strong>العظام الرئيسية</strong> كفروع مائلة تمثل الفئات الكبرى (الأفراد، الأساليب، الآلات، المواد، القياس، البيئة)، ثم نضيف <strong>العظام الفرعية</strong> عبر العصف الذهني وسؤال <strong>«لماذا؟»</strong> للوصول إلى الجذر الحقيقي.</p>
      <p><strong>المزايا والقيود:</strong> ينظّم العصف الذهني ويعرض كل الأسباب المحتملة في صورة واحدة ويكشف تكرار الأسباب، لكنه قد يصبح معقداً في المشكلات شديدة التشابك ولا يُظهر الوزن النسبي أو العلاقات المتبادلة بين الأسباب دون بيانات داعمة.</p>
    </div>

    <div class="card partner-sec">
      <h2 class="sec-title">6. أدوات الجودة السبع البسيطة (The 7 Basic Quality Tools)</h2>
      <p>ابتكر أو جمع إيشيكاوا سبع تقنيات رسومية بسيطة تحل نحو <strong>95%</strong> من مشكلات الجودة دون الحاجة لإحصاء معقد، لتمكين العمال العاديين من حل المشكلات بأنفسهم:</p>
      {VIS_SEVEN_TOOLS}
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
        <div class="card-visual">{VIS_AWARDS_LEGACY}</div>
      </div>
    </div>

    <div class="footer-note">
      شكراً كثير لوقتكم واستماعكم، وإذا في أي سؤال أو نقاش عند د. أحمد سليم أو الشباب نحن جاهزين.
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
