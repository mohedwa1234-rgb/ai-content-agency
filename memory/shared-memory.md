# الذاكرة المشتركة

هذه الصفحة مرجع عمل موجز للوكلاء. حدّثها بمراجعة بشرية، ولا تضع فيها أسرارًا أو بيانات شخصية حساسة.

## الجمهور والموضوعات
- الجمهور الأساسي: يحدد لكل مهمة في موجز العمل.
- الموضوعات والقنوات: تحدد لكل حملة؛ لا تفترض تفضيلات غير موثقة.

## سير العمل
1. تحديد الهدف والجمهور والقناة.
2. البحث والتحقق عند الحاجة.
3. كتابة المسودة وإعداد الإنتاج.
4. مراجعة الجودة والحوكمة.
5. إعداد حزمة النشر وطلب اعتماد بشري صريح.

## تفضيلات مؤكدة
- تفضيل الأدوات والخدمات المجانية، مع الالتزام بحدود الاستخدام وسياسات كل مزود.
- عدم النشر أو إجراء أي فعل خارجي تلقائيًا.

## عناصر تحتاج تحديثًا
أضف هنا تفضيلات موثقة مع التاريخ والسياق، أو اترك القسم فارغًا حتى تتوفر معلومات مؤكدة.

## إعلان — 2026-12-03: بوابة أمان الكود (AI Code Security Gate) جاهزة للاستخدام المدفوع

### English
**Announcement — 2026-12-03: AI Code Security Gate ready for paid use**
- The gate is live and working: pre-merge code scanning (PASS / WARN / FAIL), batch scanning of up to 100 files with a visible quarantine list, automatic fixing with independent double verification and a provenance chain, and an MCP Shield that checks configs before connecting.
- Payments connected: USDC on Base — a scan costs 5 cents, and a completed assurance cycle (scan + fix + verification + record) costs 25 cents, i.e. 30 cents per file end to end; 20 free scans per key.
- Command Center (management dashboard) is live: Gate Score, 30-day stats, the quarantine list, and the provenance chain — access with an API key or the admin token.
- The gate's home page shows no code; examples and code live only in the gate's GitHub repo.
- The first fully paid cycle has not run yet — it awaits the first USDC top-up of a key.

**The tool's strength — verified numbers, not promises:**
- 105 automated tests passing out of 105, covering scanning, billing, fixing, double verification, provenance, and the dashboard.
- Live trial on GitHub: a pull request with an exposed secret and a dangerous command → FAIL, and its merge was actually blocked; a clean pull request → PASS, and it was merged. The gate blocks merging, it doesn't just warn.
- Independent double verification: no fix counts unless confirmed by two scans using two different methods (the scan engine + an independent checker), so no fake fixes.
- Tamper-resistant provenance chain: every completed cycle is recorded with linked hashes, and any later change is detected.
- MCP Shield: a poisoned config → "do not connect", a clean config → "safe to connect".
- Golden rule: a problem is never hidden — a quarantined file is shown by name and reason, and is never merged.

### العربية
**إعلان — 2026-12-03: بوابة أمان الكود (AI Code Security Gate) جاهزة للاستخدام المدفوع**
- البوابة حية وتعمل: فحص الكود قبل الدمج (PASS / WARN / FAIL)، مع فحص جماعي حتى 100 ملف وقائمة عزل ظاهرة، وإصلاح تلقائي مع تحقق مزدوج مستقل وسلسلة أدلة، ودرع MCP لفحص التكوين قبل الاتصال.
- الدفع متصل: USDC على شبكة Base — الفحص 5 سنتات، ودورة الأمان المكتملة (فحص + إصلاح + تحقق + سجل) 25 سنتًا، أي 30 سنتًا للملف من أوله لآخره؛ و20 فحصًا مجانيًا لكل مفتاح.
- مركز القيادة (لوحة التحكم) حي: نقاط Gate Score، وإحصاءات 30 يومًا، وقائمة العزل، وسلسلة الأدلة — الدخول بمفتاح API أو رمز الإدارة.
- الصفحة الرئيسية للبوابة لا تعرض أي كود؛ الأمثلة والكود داخل مستودع البوابة على GitHub فقط.
- أول دورة مدفوعة كاملة لم تُنفذ بعد — تنتظر أول شحن USDC لمفتاح.

**قوة الأداة — بأرقام موثقة، لا وعود:**
- 105 اختبارات آلية ناجحة من 105، تغطي الفحص والفوترة والإصلاح والتحقق المزدوج وسلسلة الأدلة واللوحة.
- تجربة حية على GitHub: طلب سحب فيه سر مكشوف وأمر خطير → FAIL ومُنع دمجه فعلًا؛ وطلب سحب سليم → PASS وتم دمجه. البوابة تمنع الدمج، لا تكتفي بالتنبيه.
- تحقق مزدوج مستقل: لا يُعتمد أي إصلاح إلا إذا أكده فحصان بطريقتين مختلفتين (محرك الفحص + فاحص مستقل)، فلا إصلاحات وهمية.
- سلسلة أدلة مقاومة للتلاعب: كل دورة مكتملة مسجلة بهاشات مترابطة، وأي تعديل لاحق يُكتشف.
- درع MCP: تكوين مسموم → «لا تتصل»، وتكوين سليم → «آمن للاتصال».
- قاعدة ذهبية: المشكلة لا تُخفى أبدًا — الملف المعزول يظهر باسمه وسببه ولا يُدمج.
