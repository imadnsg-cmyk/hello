import weasyprint

html_content = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800;900&display=swap');

  @page {
    size: A4;
    margin: 12mm 13mm 14mm 13mm;
    @bottom-left {
      content: "مقرر إدارة الجودة والبيئة";
      font-family: 'Tajawal', sans-serif;
      font-size: 8.5pt;
      color: #64748b;
    }
    @bottom-right {
      content: "الصفحة " counter(page) " من " counter(pages);
      font-family: 'Tajawal', sans-serif;
      font-size: 8.5pt;
      font-weight: 700;
      color: #0d9488;
    }
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    font-family: 'Tajawal', sans-serif;
    font-size: 9.5pt;
    line-height: 1.5;
    color: #1e293b;
    background-color: #ffffff;
  }

  /* ترويسة الغلاف المصغرة */
  .banner {
    background: linear-gradient(120deg, #064e3b 0%, #0f766e 60%, #14b8a6 100%);
    color: #ffffff;
    padding: 16px 20px;
    border-radius: 12px;
    margin-bottom: 14px;
    border-bottom: 4px solid #f59e0b;
    position: relative;
  }
  .banner h1 {
    font-size: 18pt;
    font-weight: 900;
    margin-bottom: 4px;
    letter-spacing: -0.3px;
  }
  .banner .subtitle {
    font-size: 10pt;
    color: #ccfbf1;
    font-weight: 500;
  }
  .banner .tags {
    margin-top: 8px;
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .tag {
    background-color: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.3);
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 8.2pt;
    font-weight: 700;
    color: #fef3c7;
  }

  /* عناوين الفصول */
  .chapter-header {
    display: flex;
    align-items: center;
    background-color: #f0fdfa;
    border: 1.5px solid #99f6e4;
    border-right: 6px solid #0d9488;
    padding: 7px 14px;
    border-radius: 8px;
    margin: 14px 0 10px 0;
    page-break-after: avoid;
  }
  .chapter-header.amber {
    background-color: #fffbeb;
    border-color: #fde68a;
    border-right-color: #d97706;
  }
  .chapter-header h2 {
    font-size: 13pt;
    font-weight: 800;
    color: #115e59;
  }
  .chapter-header.amber h2 {
    color: #92400e;
  }

  /* عناوين الأقسام الفرعية */
  .sec-title {
    font-size: 10.8pt;
    font-weight: 800;
    color: #0f766e;
    margin: 10px 0 6px 0;
    padding-bottom: 3px;
    border-bottom: 2px solid #ccfbf1;
    page-break-after: avoid;
  }
  .sec-title.amber {
    color: #b45309;
    border-bottom-color: #fef3c7;
  }

  /* الصناديق والبطاقات */
  .box {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 9px 12px;
    margin-bottom: 9px;
    box-shadow: 0 1px 2px rgba(0,0,0,0.03);
    page-break-inside: avoid;
  }

  .def-box {
    background-color: #f8fafc;
    border-right: 4px solid #14b8a6;
    border-radius: 6px;
    padding: 8px 12px;
    margin-bottom: 8px;
    page-break-inside: avoid;
  }
  .def-title {
    font-weight: 800;
    color: #0f766e;
    font-size: 10pt;
    margin-bottom: 2px;
  }
  .en-term {
    font-family: sans-serif;
    font-size: 8.5pt;
    background-color: #ccfbf1;
    color: #115e59;
    padding: 1px 6px;
    border-radius: 4px;
    font-weight: 700;
    margin-right: 4px;
  }

  /* تنبيهات ومفاتيح الحفظ */
  .exam-tip {
    background-color: #fffbeb;
    border: 1px solid #fcd34d;
    border-right: 4px solid #f59e0b;
    border-radius: 6px;
    padding: 7px 11px;
    margin: 7px 0 9px 0;
    font-size: 9pt;
    color: #78350f;
    page-break-inside: avoid;
  }
  .exam-tip strong {
    color: #92400e;
  }

  /* التخطيط الشبكي */
  .row {
    display: flex;
    gap: 10px;
    margin-bottom: 9px;
    page-break-inside: avoid;
  }
  .col {
    flex: 1;
  }

  /* خطوات التطور الأفقية */
  .steps-flow {
    display: flex;
    justify-content: space-between;
    gap: 5px;
    margin: 8px 0;
    page-break-inside: avoid;
  }
  .step-item {
    flex: 1;
    background: #f0fdfa;
    border: 1px solid #5eead4;
    border-radius: 6px;
    padding: 6px;
    text-align: center;
  }
  .step-item.highlight {
    background: #fef3c7;
    border-color: #f59e0b;
  }
  .step-num {
    display: inline-block;
    background: #0d9488;
    color: white;
    width: 18px;
    height: 18px;
    line-height: 18px;
    border-radius: 50%;
    font-size: 8pt;
    font-weight: 800;
    margin-bottom: 2px;
  }
  .step-item.highlight .step-num {
    background: #d97706;
  }
  .step-name {
    font-weight: 800;
    font-size: 8.8pt;
    color: #115e59;
    display: block;
  }
  .step-desc {
    font-size: 7.8pt;
    color: #475569;
    line-height: 1.3;
    margin-top: 2px;
    display: block;
  }

  /* الجداول */
  table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 10px;
    font-size: 9pt;
    page-break-inside: avoid;
  }
  th {
    background-color: #0f766e;
    color: #ffffff;
    font-weight: 700;
    padding: 6px 9px;
    text-align: right;
    border: 1px solid #0f766e;
  }
  th.amber-th {
    background-color: #b45309;
    border-color: #b45309;
  }
  td {
    padding: 5px 9px;
    border: 1px solid #cbd5e1;
    vertical-align: top;
  }
  tr:nth-child(even) td {
    background-color: #f8fafc;
  }

  /* بطاقات العلماء */
  .pioneer-card {
    border: 1.5px solid #cbd5e1;
    border-top: 4px solid #0d9488;
    border-radius: 8px;
    padding: 10px 13px;
    margin-bottom: 11px;
    background-color: #ffffff;
    page-break-inside: avoid;
  }
  .pioneer-card.gold {
    border-top-color: #d97706;
  }
  .pioneer-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 5px;
    margin-bottom: 7px;
  }
  .pioneer-name {
    font-size: 11pt;
    font-weight: 900;
    color: #064e3b;
  }
  .pioneer-card.gold .pioneer-name {
    color: #78350f;
  }
  .pioneer-badge {
    background-color: #e6fffa;
    color: #0f766e;
    border: 1px solid #99f6e4;
    padding: 2px 9px;
    border-radius: 12px;
    font-size: 8.2pt;
    font-weight: 800;
  }
  .pioneer-card.gold .pioneer-badge {
    background-color: #fef3c7;
    color: #92400e;
    border-color: #fcd34d;
  }

  ul, ol {
    padding-right: 17px;
  }
  li {
    margin-bottom: 2.5px;
  }
  .two-col-list {
    columns: 2;
    column-gap: 18px;
  }

  .quote-box {
    background-color: #f0fdfa;
    border-right: 3px solid #0d9488;
    padding: 5px 10px;
    font-style: italic;
    font-weight: 700;
    color: #115e59;
    margin: 5px 0 7px 0;
    border-radius: 4px;
  }

  /* قسم الاختبار */
  .quiz-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-bottom: 10px;
  }
  .q-item {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 7px 10px;
    font-size: 8.8pt;
    page-break-inside: avoid;
  }
  .q-title {
    font-weight: 800;
    color: #0f766e;
    margin-bottom: 3px;
  }
  .ans-key {
    background-color: #064e3b;
    color: #ecfdf5;
    padding: 7px 12px;
    border-radius: 6px;
    font-size: 8.5pt;
    text-align: center;
    margin-bottom: 10px;
  }

  .page-break {
    page-break-before: always;
  }
</style>
</head>
<body>

  <!-- الترويسة -->
  <div class="banner">
    <h1>الملخص الذكي: مقرر إدارة الجودة والبيئة</h1>
    <div class="subtitle">دليل دراسي شامل ومنظم للفهم، الحفظ السريع، وحل أسئلة الامتحان (الفصل الأول والثاني)</div>
    <div class="tags">
      <span class="tag">📌 تعاريف ومصطلحات</span>
      <span class="tag">📊 جداول ومقارنات</span>
      <span class="tag">🧠 رواد الجودة الشاملة</span>
      <span class="tag">📝 بنك أسئلة متوقعة</span>
    </div>
  </div>

  <!-- ==================== الفصل الأول ==================== -->
  <div class="chapter-header">
    <h2>الفصل الأول: طبيعة عمل إدارة الجودة في المنظمة</h2>
  </div>

  <div class="sec-title">1. تعريف الجودة (Definition of Quality)</div>
  <div class="row">
    <div class="col def-box">
      <div class="def-title">أولاً: الملاءمة للاستخدام <span class="en-term">Fitness for Use</span></div>
      <p>أن تكون السلعة أو الخدمة مناسبة للاستخدام الذي يريده الزبون، والزبون هو الذي يحدد هذا الاستخدام من خلال احتياجاته.</p>
    </div>
    <div class="col def-box">
      <div class="def-title">ثانياً: الملاءمة للغرض <span class="en-term">Fitness for Purpose</span></div>
      <p>أن تكون السلعة أو الخدمة مناسبة للغرض الذي صُممت من أجله، وأن تلبي مواصفاتها احتياجات الزبائن فعلياً وتحقق أداءً متفوقاً.</p>
    </div>
  </div>
  <div class="exam-tip">
    <strong>💡 الفكرة الأساسية للامتحان:</strong> الجودة ليست فقط أن يكون المنتج جيداً من الناحية الفنية، بل أن يحقق ما يحتاجه الزبون فعلياً.
  </div>

  <div class="sec-title">2. تطور مفهوم إدارة الجودة (4 مراحل أساسية + مرحلة خامسة)</div>
  <div class="steps-flow">
    <div class="step-item">
      <span class="step-num">1</span>
      <span class="step-name">المعاينة (Inspection)</span>
      <span class="step-desc">الفحص والقياس والاختبار ومقارنة النتائج بالمواصفات لاكتشاف المعيبة.</span>
    </div>
    <div class="step-item">
      <span class="step-num">2</span>
      <span class="step-name">رقابة الجودة (QC)</span>
      <span class="step-desc">الأنشطة والطرق التشغيلية المستخدمة لمراقبة العمليات وضبطها.</span>
    </div>
    <div class="step-item">
      <span class="step-num">3</span>
      <span class="step-name">توكيد الجودة (QA)</span>
      <span class="step-desc">الأعمال والأنشطة المخططة لإعطاء الثقة بتلبية متطلبات الجودة.</span>
    </div>
    <div class="step-item">
      <span class="step-num">4</span>
      <span class="step-name">الجودة الشاملة (TQM)</span>
      <span class="step-desc">منهج يشمل جميع الأفراد والإدارات لتحقيق النجاح بإرضاء الزبائن.</span>
    </div>
    <div class="step-item highlight">
      <span class="step-num">5</span>
      <span class="step-name">الإدارة الاستراتيجية</span>
      <span class="step-desc">اعتبار الجودة ميزة تنافسية ودمجها بالتخطيط الاستراتيجي للإدارة العليا.</span>
    </div>
  </div>
  <div class="exam-tip">
    <strong>⚠️ معلومة امتحانية مهمة جداً (التداخل):</strong> المراحل متداخلة وليست منفصلة:
    الرقابة الإحصائية تتضمن المعاينة ➔ توكيد الجودة يتضمن الرقابة الإحصائية ➔ إدارة الجودة الشاملة تتضمن توكيد الجودة ➔ الإدارة الاستراتيجية ترافق المراحل السابقة وتستفيد منها.
  </div>

  <div class="sec-title">3. أهمية دراسة الجودة في المنظمات (4 جوانب)</div>
  <div class="row">
    <div class="col box">
      <strong>1. التكاليف وحصة السوق (Costs & Market Share):</strong>
      <ul>
        <li>زيادة المبيعات، الحصة السوقية، رضا الزبائن، والأرباح.</li>
        <li>تقليل المنتجات المعيبة، وتكاليف الخردة وإعادة العمل، وتكاليف الضمان.</li>
        <li>زيادة الإنتاجية وخفض تكاليف التصنيع.</li>
      </ul>
    </div>
    <div class="col box">
      <strong>2. المسؤولية القانونية للسلعة (Product Liability):</strong>
      <p>تتحمل المنظمة المسؤولية القانونية والدعاوى القضائية عند حدوث أضرار بسبب:</p>
      <ul>
        <li>التصميم الخاطئ للسلعة.</li>
        <li>تصنيع منتجات معيبة.</li>
        <li>استخدام عمال غير مهرة أو غير مدربين.</li>
      </ul>
    </div>
  </div>
  <div class="row">
    <div class="col box">
      <strong>3. سمعة المنظمة (Reputation):</strong>
      <ul>
        <li>تحسين سمعة المنظمة في الأسواق.</li>
        <li>جذب الموظفين ذوي الخبرة.</li>
        <li>زيادة مبيعات المنتجات الجديدة.</li>
        <li>تسهيل الحصول على القروض من المؤسسات المالية.</li>
      </ul>
    </div>
    <div class="col box">
      <strong>4. التطبيقات الدولية (International Implications):</strong>
      <ul>
        <li>المنافسة في الأسواق العالمية وبناء ولاء الزبائن.</li>
        <li>تمييز المنتجات وتخفيض تكاليف التسويق.</li>
        <li>تحسين سمعة المنظمة والدولة وزيادة القدرة التنافسية.</li>
      </ul>
    </div>
  </div>

  <div class="page-break"></div>

  <div class="sec-title">4. أبعاد الجودة الثمانية عند ديفيد غارفين (David A. Garvin)</div>
  <table>
    <thead>
      <tr>
        <th style="width:24%;">البُعد (Dimension)</th>
        <th style="width:36%;">المعنى العلمي</th>
        <th style="width:22%;">سؤال التمييز بالامتحان</th>
        <th style="width:18%;">مثال (السيارة)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>1. الأداء (Performance)</strong></td>
        <td>الصفات الأساسية لتشغيل السلعة أو تقديم الخدمة.</td>
        <td>هل يؤدي وظيفته الأساسية؟</td>
        <td>السرعة والمكابح</td>
      </tr>
      <tr>
        <td><strong>2. السمات (Features)</strong></td>
        <td>الخصائص الإضافية المكملة للوظيفة الأساسية.</td>
        <td>ما المميزات الإضافية فيه؟</td>
        <td>التجهيزات الإضافية</td>
      </tr>
      <tr>
        <td><strong>3. الموثوقية (Reliability)</strong></td>
        <td>احتمال عدم فشل السلعة خلال فترة محددة.</td>
        <td>هل يتعطل كثيراً؟</td>
        <td>عدم تعطلها باستمرار</td>
      </tr>
      <tr>
        <td><strong>4. المطابقة (Conformance)</strong></td>
        <td>مدى مطابقة السلعة للمواصفات والمعايير المحددة.</td>
        <td>هل يطابق المواصفات؟</td>
        <td>مطابقة أجزائها للمواصفات</td>
      </tr>
      <tr>
        <td><strong>5. المتانة (Durability)</strong></td>
        <td>مدة استخدام السلعة قبل أن تتعطل أو تحتاج لاستبدال.</td>
        <td>كم يعيش المنتج؟</td>
        <td>طول عمرها الافتراضي</td>
      </tr>
      <tr>
        <td><strong>6. القابلية للخدمة (Serviceability)</strong></td>
        <td>سهولة وسرعة ودقة إصلاح السلعة.</td>
        <td>هل إصلاحه سهل؟</td>
        <td>سهولة إصلاحها</td>
      </tr>
      <tr>
        <td><strong>7. الجماليات (Aesthetics)</strong></td>
        <td>الشكل والملمس والصوت والطعم والرائحة.</td>
        <td>هل شكله/صوته جذاب؟</td>
        <td>شكلها وصوتها</td>
      </tr>
      <tr>
        <td><strong>8. الجودة المدركة (Perceived)</strong></td>
        <td>انطباع الزبون عن الجودة من خلال السمعة والعلامة التجارية.</td>
        <td>هل يثق بالعلامة التجارية؟</td>
        <td>سمعة الشركة المصنعة</td>
      </tr>
    </tbody>
  </table>

  <div class="sec-title">5. ثقافة الجودة في المنظمة (Quality Culture)</div>
  <div class="def-box">
    <div class="def-title">مفهوم ومكونات ثقافة الجودة</div>
    <p>هي نظام من القيم التنظيمية ينتج عنه مناخ مناسب لتأسيس الجودة وتحقيق التحسين المستمر، ويتكون من القيم والتقاليد والإجراءات والتوقعات التي تعزز الجودة. وتقوم على <strong>مكوّنين</strong>:
    <strong>(1) المكوّن التنظيمي:</strong> المهام والمعايير ومسؤوليات الأفراد ووحدات الخدمات.
    <strong>(2) المكوّن النفسي:</strong> الفهم والمرونة والمشاركة والآمال والعواطف.</p>
  </div>

  <table>
    <thead>
      <tr>
        <th style="width:50%;">✅ مناخ الجودة المطلوب</th>
        <th style="width:50%; background-color:#991b1b; border-color:#991b1b;">❌ مناخ الجودة المرفوض</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>الاستماع إلى الزبون لمعرفة احتياجاته</td>
        <td>الاعتقاد بأننا نعرف احتياجات الزبون</td>
      </tr>
      <tr>
        <td>الجودة مسؤولية كل فرد في المنظمة</td>
        <td>الجودة مسؤولية قسم ضبط الجودة فقط</td>
      </tr>
      <tr>
        <td>منع تكرار المنتجات المعيبة من الجذور</td>
        <td>مجرد منع وصول المنتجات المعيبة للزبون</td>
      </tr>
      <tr>
        <td>الجودة غير المقبولة تكلف أكثر</td>
        <td>اعتبار الجودة نشاطاً مكلفاً</td>
      </tr>
      <tr>
        <td>التحسين المستمر</td>
        <td>التحسين لمرة واحدة</td>
      </tr>
    </tbody>
  </table>

  <div class="row">
    <div class="col box">
      <strong>عوامل النجاح الحرجة لثقافة الجودة (CSF - 5):</strong>
      <ol>
        <li>الأهداف والقياسات (Goals & Measurements).</li>
        <li>قيادة الإدارة العليا.</li>
        <li>التمكين والتنمية الذاتية.</li>
        <li>المشاركة.</li>
        <li>الاعتراف بالجهود والمكافآت.</li>
      </ol>
    </div>
    <div class="col box">
      <strong>خصائص ثقافة الجودة (5 أساسية + أفكار مساندة):</strong>
      <ul>
        <li><strong>الأمانة والصدق (Honesty):</strong> قول الحقيقة والعمل الصحيح.</li>
        <li><strong>الثقة (Trust):</strong> بين العاملين والإدارة، وبين المنظمة وزبائنها.</li>
        <li><strong>النزاهة (Integrity):</strong> الشرف والمسؤولية والاعتماد على الفرد.</li>
        <li><strong>الخلو من اللوم (Guiltless):</strong> معالجة الأسباب دون الاكتفاء بالتوبيخ.</li>
        <li><strong>الإنجاز طويل الأجل:</strong> الجودة تحتاج وقتاً واستمرارية.</li>
        <li><em>أفكار أساسية أيضاً:</em> العمل الجماعي، التركيز على الزبون، تحسين الأداء، التعاون مع الموردين.</li>
      </ul>
    </div>
  </div>

  <!-- ==================== الفصل الثاني ==================== -->
  <div class="page-break"></div>
  <div class="chapter-header amber">
    <h2>الفصل الثاني: أهم رواد الجودة الشاملة</h2>
  </div>

  <!-- 1. شيوارت -->
  <div class="pioneer-card">
    <div class="pioneer-header">
      <span class="pioneer-name">1. والتر شيوارت (Walter A. Shewhart) | 1891–1967</span>
      <span class="pioneer-badge">المعلم الأول في الرقابة المعاصرة</span>
    </div>
    <ul>
      <li>عمل في مختبرات بيل للهواتف (Bell Laboratories) وأسهم في تأسيس <strong>الرقابة الإحصائية على الجودة (SQC)</strong>.</li>
      <li>قدّم الأساليب الإحصائية وابتكر <strong>خريطة الرقابة (Control Chart)</strong>.</li>
      <li>نشر كتابه الشهير عام 1931 بعنوان: <em>«الرقابة الاقتصادية على جودة السلعة المصنعة»</em>.</li>
    </ul>
  </div>

  <!-- 2. ديمنغ -->
  <div class="pioneer-card gold">
    <div class="pioneer-header">
      <span class="pioneer-name">2. إدواردز ديمنغ (W. Edwards Deming)</span>
      <span class="pioneer-badge">أبو التحسين المستمر • 14 نقطة • PDCA</span>
    </div>
    <p style="margin-bottom:5px;"><strong>أهم أفكاره:</strong> الجودة مسؤولية الإدارة لا العامل وحده؛ التخلص من الهدر؛ التركيز على الزبون؛ الأساليب الإحصائية؛ التدريب المستمر؛ العمل الجماعي؛ بيئة عمل آمنة؛ التحسين المستمر.</p>

    <div class="box" style="background-color:#fffbeb; border-color:#fde68a;">
      <strong style="color:#92400e;">أ. نقاط ديمنغ الأربعة عشر (The 14 Points):</strong>
      <ol class="two-col-list" style="margin-top:3px; font-size:8.7pt;">
        <li>خلق هدف مستقر لتحسين السلعة والخدمة للمنافسة والبقاء.</li>
        <li>تبني فلسفة جديدة.</li>
        <li>التوقف عن الاعتماد على الفحص المكثف، وبناء الجودة داخل السلعة.</li>
        <li>عدم اختيار الموردين على أساس السعر فقط، وتخفيض التكلفة الكلية.</li>
        <li>التحسين المستمر في التخطيط والإنتاج والخدمة وتخفيض الهدر.</li>
        <li>استخدام الطرق الحديثة في التعليم والتدريب.</li>
        <li>تبني طرق حديثة في الإشراف ومساعدة العمال.</li>
        <li>إزالة الخوف وتوفير الأمان والاطمئنان في العمل.</li>
        <li>إزالة الحواجز والخلافات بين الأقسام والإدارات.</li>
        <li>التخلي عن الشعارات والهتافات غير العملية.</li>
        <li>إزالة معايير العمل التي تعيق الجودة، وتطوير الإدارة بالأهداف.</li>
        <li>إزالة الحواجز التي تمنع العمال من الإبداع والابتكار.</li>
        <li>إقامة برامج التعليم والتدريب والتحسين الذاتي لجميع العاملين.</li>
        <li>إشراك جميع العاملين في مجموعات عمل بدعم الإدارة العليا.</li>
      </ol>
    </div>

    <div class="row">
      <div class="col box">
        <strong>ب. مثلث ديمنغ (3 أضلاع):</strong>
        <ol>
          <li>دعم ومؤازرة الإدارة للتحسين.</li>
          <li>تحسين العلاقات الداخلية.</li>
          <li>تطبيق المنهج الإحصائي.</li>
        </ol>
        <strong style="display:block; margin-top:5px;">ج. دورة ديمنغ / شيوارت (PDCA):</strong>
        <ul>
          <li><strong>Plan (خطط):</strong> تحديد الأهداف والموارد والمخاطر.</li>
          <li><strong>Do (نفذ):</strong> تنفيذ ما تم التخطيط له.</li>
          <li><strong>Check (افحص):</strong> قياس النتائج ومقارنتها بالأهداف.</li>
          <li><strong>Act (اتخذ القرار):</strong> اتخاذ الإجراءات والتحسين.</li>
        </ul>
      </div>

      <div class="col box">
        <strong>د. الأمراض السبعة القاتلة لديمنغ:</strong>
        <ol style="font-size:8.6pt;">
          <li>عدم استقرار الهدف للتخطيط للمنتج أو الخدمة.</li>
          <li>التركيز على الأرباح قصيرة الأجل.</li>
          <li>تقويم الأداء ونظام العلاوات أو المراجعة السنوية.</li>
          <li>حراك الإدارة والتنقل بين الوظائف.</li>
          <li>الإدارة باستخدام الأرقام الظاهرية.</li>
          <li>التكاليف الطبية الباهظة.</li>
          <li>تكاليف المسؤولية القانونية الباهظة.</li>
        </ol>
      </div>
    </div>

    <div class="box" style="margin-bottom:0;">
      <strong>هـ. نظام المعرفة العميقة (4 أجزاء مترابطة):</strong>
      (1) <strong>معرفة النظام:</strong> فهم المنظمة ككل مترابط لا أجزاء منفردة |
      (2) <strong>معرفة التغير:</strong> فهم الاختلافات في المخرجات وتقليلها |
      (3) <strong>نظرية المعرفة:</strong> لا معرفة دون نظرية والتجربة وحدها لا تكفي |
      (4) <strong>علم النفس:</strong> فهم الأفراد والفروق بينهم والعلاقات مع القيادة.
    </div>
  </div>

  <!-- 3. جوران -->
  <div class="page-break"></div>
  <div class="pioneer-card">
    <div class="pioneer-header">
      <span class="pioneer-name">3. جوزيف إم. جوران (Joseph M. Juran) | 1904–2008</span>
      <span class="pioneer-badge">ثلاثية جوران • الزبائن الداخليون والخارجيون</span>
    </div>
    <div class="quote-box">«لا تحدث الجودة بالمصادفة، بل يجب أن يكون مخططاً لها».</div>

    <div class="row">
      <div class="col box">
        <strong>1. تخطيط الجودة (6 خطوات):</strong>
        <ol style="font-size:8.6pt;">
          <li>تحديد أهداف الجودة.</li>
          <li>تحديد من هم الزبائن.</li>
          <li>تحديد حاجات الزبائن.</li>
          <li>تطوير صفات السلعة المستجيبة للحاجات.</li>
          <li>تطوير العمليات القادرة على إنتاج الصفات.</li>
          <li>تحديد رقابة العملية وتحويل الخطط لإجراءات.</li>
        </ol>
      </div>
      <div class="col box">
        <strong>2. رقابة الجودة (3 مراحل):</strong>
        <ol style="font-size:8.6pt;">
          <li>تقييم الأداء الفعلي.</li>
          <li>مقارنة الأداء الفعلي بأهداف الجودة.</li>
          <li>معالجة الانحرافات.</li>
        </ol>
        <strong style="display:block; margin-top:6px;">أنواع الزبائن عند جوران (2):</strong>
        <ul style="font-size:8.6pt;">
          <li><strong>خارجيون:</strong> يتأثرون بالسلعة وليسوا أعضاء بالمنظمة (مشترون، حكومة).</li>
          <li><strong>داخليون:</strong> أفراد وإدارات داخل المنظمة يستلمون مخرجات بعضهم.</li>
        </ul>
      </div>
      <div class="col box">
        <strong>3. تحسين الجودة (7 خطوات):</strong>
        <ol style="font-size:8.6pt;">
          <li>تحديد الأساس للتحسين السنوي.</li>
          <li>تحديد احتياجات التحسين ووضع الخطط.</li>
          <li>تشكيل فريق عمل وتحديد مسؤولياته.</li>
          <li>تجهيز الموارد والتحفيز والتدريب.</li>
          <li>تشخيص الأسباب.</li>
          <li>تحديد الحلول.</li>
          <li>وضع الطرق الرقابية للسيطرة.</li>
        </ol>
      </div>
    </div>
    <p style="font-size:8.7pt; color:#334155;"><strong>أفكار جوران المهمة:</strong> الإدارة العليا مسؤولة عن تصميم الجودة؛ نشر الأهداف بالمستويات التنفيذية؛ تشكيل مجالس جودة للعمليات الكبيرة؛ التحسين مستمر ولا ينتهي؛ الجودة تشمل السلع والخدمات والعمليات.</p>
  </div>

  <!-- 4. كروسبي -->
  <div class="pioneer-card gold">
    <div class="pioneer-header">
      <span class="pioneer-name">4. فيليب بي. كروسبي (Philip B. Crosby) | 1926–2001</span>
      <span class="pioneer-badge">فلسفة العيوب صفر (Zero Defects)</span>
    </div>
    <p style="margin-bottom:5px;"><strong>تعريف الجودة عنده:</strong> <strong>المطابقة للمتطلبات (Conformance to Requirements)</strong>، وليس الأناقة أو الفخامة. مؤلف كتاب <em>«الجودة مجانية – Quality Is Free»</em> (1979).</p>
    <p style="margin-bottom:6px;"><strong>فلسفة العيوب صفر:</strong> صنع السلعة أو تقديم الخدمة بشكل صحيح من المرة الأولى دون عيوب أو إصلاحات لتقليل الأخطاء وإعادة العمل والتكاليف ورفع المطابقة بالاعتماد على التدريب والتعليم.</p>

    <div class="row" style="margin-bottom:0;">
      <div class="col box" style="margin-bottom:0;">
        <strong>المبادئ الخمسة الأساسية لكروسبي:</strong>
        <ol style="font-size:8.7pt;">
          <li>الجودة هي المطابقة للمتطلبات وليس الأناقة.</li>
          <li>لا يوجد شيء اسمه مشكلة الجودة بحد ذاتها.</li>
          <li>الأرخص دائماً أداء العمل بشكل صحيح من المرة الأولى.</li>
          <li>المقياس الوحيد للأداء هو تكلفة الجودة.</li>
          <li>معيار الأداء الوحيد هو العيوب صفر (Zero Defects).</li>
        </ol>
      </div>
      <div class="col box" style="margin-bottom:0;">
        <strong>خطوات برنامج العيوب صفر (14 خطوة):</strong>
        <ol class="two-col-list" style="font-size:8.3pt;">
          <li>تأسيس التزام الإدارة.</li>
          <li>تشكيل فرق تحسين الجودة.</li>
          <li>تأسيس قياسات الجودة.</li>
          <li>تقييم تكلفة الجودة.</li>
          <li>زيادة الوعي بالجودة.</li>
          <li>تصحيح المشكلات.</li>
          <li>تخطيط العيوب صفر.</li>
          <li>تدريب المشرفين والمديرين.</li>
          <li>عقد يوم صفر عيوب.</li>
          <li>تشجيع وضع أهداف التحسين.</li>
          <li>الإبلاغ عن الصعوبات.</li>
          <li>الاعتراف بالإسهامات.</li>
          <li>إنشاء مجالس الجودة.</li>
          <li>تكرار العملية من جديد.</li>
        </ol>
      </div>
    </div>
  </div>

  <!-- جداول المقارنة والأرقام -->
  <div class="sec-title amber">ملخص المقارنات والأرقام الذهبية للامتحان</div>
  <div class="row">
    <div class="col">
      <table>
        <thead>
          <tr>
            <th class="amber-th" style="width:28%;">العالم</th>
            <th class="amber-th" style="width:30%;">الفكرة المحورية</th>
            <th class="amber-th">أبرز إسهاماته</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>شيوارت</strong></td>
            <td>الرقابة الإحصائية</td>
            <td>خرائط الرقابة والأساليب الإحصائية.</td>
          </tr>
          <tr>
            <td><strong>ديمنغ</strong></td>
            <td>التحسين المستمر</td>
            <td>14 نقطة، دورة PDCA، 7 أمراض، المعرفة العميقة.</td>
          </tr>
          <tr>
            <td><strong>جوران</strong></td>
            <td>ثلاثية الجودة</td>
            <td>التخطيط والرقابة والتحسين، الزبائن الداخليون/الخارجيون.</td>
          </tr>
          <tr>
            <td><strong>كروسبي</strong></td>
            <td>العيوب صفر</td>
            <td>المطابقة للمتطلبات، العمل الصحيح من المرة الأولى.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="col" style="flex:0.85;">
      <table>
        <thead>
          <tr>
            <th class="amber-th">الموضوع</th>
            <th class="amber-th" style="width:22%; text-align:center;">العدد</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>مراحل تطور الجودة (أساسية + استراتيجية)</td><td style="text-align:center;"><strong>4 + 1</strong></td></tr>
          <tr><td>أبعاد الجودة (غارفين) / أجزاء المعرفة العميقة</td><td style="text-align:center;"><strong>8 / 4</strong></td></tr>
          <tr><td>عوامل النجاح الحرجة لثقافة الجودة</td><td style="text-align:center;"><strong>5</strong></td></tr>
          <tr><td>نقاط ديمنغ / الأمراض القاتلة / دورة PDCA</td><td style="text-align:center;"><strong>14 / 7 / 4</strong></td></tr>
          <tr><td>أقسام ثلاثية جوران / أنواع الزبائن</td><td style="text-align:center;"><strong>3 / 2</strong></td></tr>
          <tr><td>مبادئ كروسبي / خطوات العيوب صفر</td><td style="text-align:center;"><strong>5 / 14</strong></td></tr>
        </tbody>
      </table>
    </div>
  </div>

  <!-- ==================== بنك الأسئلة ==================== -->
  <div class="page-break"></div>
  <div class="chapter-header">
    <h2>بنك الأسئلة الامتحانية المتوقعة (اختبر نفسك)</h2>
  </div>

  <div class="sec-title">أولاً: أسئلة الاختيار من متعدد</div>
  <div class="quiz-grid">
    <div class="q-item">
      <div class="q-title">1. المعلم الأول في الرقابة المعاصرة للجودة هو:</div>
      أ) ديمنغ &nbsp;|&nbsp; ب) شيوارت &nbsp;|&nbsp; ج) جوران &nbsp;|&nbsp; د) كروسبي
    </div>
    <div class="q-item">
      <div class="q-title">2. عدد أبعاد الجودة عند غارفين هو:</div>
      أ) 4 &nbsp;|&nbsp; ب) 5 &nbsp;|&nbsp; ج) 7 &nbsp;|&nbsp; د) 8
    </div>
    <div class="q-item">
      <div class="q-title">3. صاحب فلسفة العيوب صفر (Zero Defects) هو:</div>
      أ) كروسبي &nbsp;|&nbsp; ب) جوران &nbsp;|&nbsp; ج) ديمنغ &nbsp;|&nbsp; د) شيوارت
    </div>
    <div class="q-item">
      <div class="q-title">4. تتكون ثلاثية جوران من:</div>
      أ) التخطيط والرقابة والتحسين &nbsp;|&nbsp; ب) الفحص والقياس والتدريب &nbsp;|&nbsp; ج) الإنتاج والتسويق والبيع
    </div>
    <div class="q-item">
      <div class="q-title">5. تتكون دورة ديمنغ (PDCA) من:</div>
      أ) ثلاث مراحل &nbsp;|&nbsp; ب) أربع مراحل &nbsp;|&nbsp; ج) خمس مراحل &nbsp;|&nbsp; د) سبع مراحل
    </div>
    <div class="q-item">
      <div class="q-title">6. الجودة عند كروسبي تعني:</div>
      أ) الأناقة &nbsp;|&nbsp; ب) السعر المنخفض &nbsp;|&nbsp; ج) المطابقة للمتطلبات &nbsp;|&nbsp; د) المظهر الخارجي
    </div>
    <div class="q-item">
      <div class="q-title">7. المصطلح الإنجليزي لتوكيد الجودة هو:</div>
      أ) Quality Control &nbsp;|&nbsp; ب) Quality Assurance &nbsp;|&nbsp; ج) Inspection &nbsp;|&nbsp; د) Aesthetics
    </div>
    <div class="q-item">
      <div class="q-title">8. الزبائن الذين يستلمون مخرجات أقسام أخرى داخل المنظمة هم:</div>
      أ) الخارجيون &nbsp;|&nbsp; ب) الموردون &nbsp;|&nbsp; ج) الداخليون &nbsp;|&nbsp; د) المنافسون
    </div>
    <div class="q-item">
      <div class="q-title">9. عدد الأمراض القاتلة التي حددها ديمنغ:</div>
      أ) 5 &nbsp;|&nbsp; ب) 7 &nbsp;|&nbsp; ج) 8 &nbsp;|&nbsp; د) 14
    </div>
    <div class="q-item">
      <div class="q-title">10. المرحلة التي تجعل الجودة ميزة تنافسية في التخطيط الاستراتيجي:</div>
      أ) المعاينة &nbsp;|&nbsp; ب) رقابة الجودة &nbsp;|&nbsp; ج) توكيد الجودة &nbsp;|&nbsp; د) الإدارة الاستراتيجية للجودة
    </div>
  </div>

  <div class="ans-key">
    <strong>🔑 مفتاح الإجابات الصحيحة:</strong>
    1 (ب) &nbsp;•&nbsp; 2 (د) &nbsp;•&nbsp; 3 (أ) &nbsp;•&nbsp; 4 (أ) &nbsp;•&nbsp; 5 (ب) &nbsp;•&nbsp; 6 (ج) &nbsp;•&nbsp; 7 (ب) &nbsp;•&nbsp; 8 (ج) &nbsp;•&nbsp; 9 (ب) &nbsp;•&nbsp; 10 (د)
  </div>

  <div class="sec-title amber">ثانياً: أهم الأسئلة المقالية (اشرح / عدّد / قارن)</div>
  <div class="row">
    <div class="col box">
      <strong>أسئلة الفصل الأول:</strong>
      <ol style="font-size:8.8pt;">
        <li>عرّف الجودة ووضّح الفرق بين الملاءمة للاستخدام والملاءمة للغرض.</li>
        <li>اشرح مراحل تطور إدارة الجودة وبيّن تداخلها.</li>
        <li>عدّد أهمية دراسة الجودة في المنظمات (الجوانب الأربعة).</li>
        <li>عدّد أبعاد الجودة الثمانية عند غارفين مع شرح كل بُعد ومثال عليه.</li>
        <li>عرّف ثقافة الجودة واذكر مكوناتها وعوامل نجاحها الحرجة الخمسة.</li>
        <li>قارن بين مناخ الجودة المطلوب ومناخ الجودة المرفوض.</li>
        <li>عدّد خصائص ثقافة الجودة الأساسية.</li>
      </ol>
    </div>
    <div class="col box">
      <strong>أسئلة الفصل الثاني:</strong>
      <ol style="font-size:8.8pt;">
        <li>اشرح نقاط ديمنغ الأربعة عشر لإدارة الجودة.</li>
        <li>اشرح دورة ديمنغ (PDCA) ومثلث ديمنغ.</li>
        <li>عدّد الأمراض السبعة القاتلة التي حددها ديمنغ.</li>
        <li>اشرح مكونات نظام المعرفة العميقة عند ديمنغ.</li>
        <li>اشرح ثلاثية جوران بالتفصيل (التخطيط، الرقابة، التحسين).</li>
        <li>قارن بين الزبائن الداخليين والزبائن الخارجيين عند جوران.</li>
        <li>اشرح فلسفة العيوب صفر وعدّد مبادئ كروسبي الخمسة وخطواته الـ 14.</li>
      </ol>
    </div>
  </div>

  <div class="exam-tip" style="margin-top:4px;">
    <strong>🎯 خطة الحفظ الذكية للمراجعة النهائية:</strong>
    (1) احفظ التعاريف والمصطلحات الإنجليزية أولاً ➔ (2) ثبّت الأرقام والتعدادات من جدول الأرقام الذهبية ➔ (3) اربط كل عالم بفكرته الأساسية من جدول المقارنة ➔ (4) اختبر نفسك بالأسئلة أعلاه غيباً قبل الامتحان.
  </div>

</body>
</html>
"""

weasyprint.HTML(string=html_content).write_pdf("Quality_Environment_Summary.pdf")
print("Quality & Environment PDF generated successfully!")
