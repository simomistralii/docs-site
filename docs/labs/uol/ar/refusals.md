---
title: "الرفض، مشروحًا بالعربية"
lab: "uol"
source: "https://github.com/simomistralii/uol/blob/9796ceeeecddb1d6c3cfa99f8fa5e8d1f7a038f0/docs/ar/refusals.md"
commit: "9796ceeeecddb1d6c3cfa99f8fa5e8d1f7a038f0"
---

<div class="lab-source" markdown="0">Imported from <a href="https://github.com/simomistralii/uol/blob/9796ceeeecddb1d6c3cfa99f8fa5e8d1f7a038f0/docs/ar/refusals.md"><code>simomistralii/uol/docs/ar/refusals.md</code></a> at commit <a href="https://github.com/simomistralii/uol/tree/9796ceeeecddb1d6c3cfa99f8fa5e8d1f7a038f0"><code>9796cee</code></a>. This page is a copy: the repository is the source of truth.</div>
# الرفض، مشروحًا بالعربية

UOL يرفض أكثر مما يقبل، وهذا هو المقصود: محفظة تُخطئ الشبكة تُكلّف مالًا. لكل
رفض رمز ثابت يطبعه المترجم أو الـsidecar، والقائمة الكاملة للرموز الـ115 مع
نصّها الحرفي في [`docs/refusals.md`](../refusals.md) (بالإنجليزية، مولّدة من
الشيفرة).

العائلات ومعانيها:

| العائلة | ما ترفضه |
| --- | --- |
| `UOL-MODE-…` | برنامجًا بلا نمط، أو عملية خارج نمطها: `audit` بلا شبكة، و`read` لا توقّع |
| `UOL-CHAIN-…` | سلسلة بلا شبكة («btc» وحدها)، أو سلسلة لا يعرفها السجل، أو كتابة غير مثبتة |
| `UOL-NET-…` | شبكة مجهولة، أو عقدة ليست التي سماها البرنامج |
| `UOL-NODE-…` | عقدة معلنة خطأً، أو دالة تنتظر عقدة فتتلقى غيرها |
| `UOL-SEC-…` | اتصالًا بمضيف عام، أو سرًّا يتسرّب إلى شرط أو فهرس |
| `UOL-ENTROPY-…` | مفتاحًا بلا مصدر عشوائية معلن، أو مصدرًا حتميًا بلا `@test-only` |
| `UOL-KEY-…` | `KeyHandle` تُسلسَل أو تُصدَّر برمجيًا تحت `--secure-mode` |
| `UOL-HIST-…` | سجلًّا بلا قاعدة مفهرسة، أو قاعدة مربوطة بسلسلة أخرى، أو عائلة غير مفهرسة |
| `UOL-PKG-…` | حزمة بلا توقيع، أو مفتاحًا غير موجود في ملف الثقة، أو اعتمادية غير محلولة |
| `UOL-TYPE-…` | نوعًا في المواصفة معروفًا وغير منفَّذ، ويُقال ذلك صراحة |
| `UOL-FMT-…` | تنسيقًا كان سيُفقد تعليقًا |
| `UOL-AIRGAP-…` | أي اتصال شبكي تحت `--airgap` |
| `UOL-AGENT-…` | وكيلًا يتجاوز ميزانيته، أو يعلن وكيلًا آخر، أو يقرأ سرًّا من الخارج |

الرمز الذي لا يوجد في [`docs/refusals.md`](../refusals.md) غير موجود: تلك
الصفحة مولّدة من الشيفرة بالأمر `python tools/refusals.py`، ويفشل الاختبار إذا
صارت قديمة.
