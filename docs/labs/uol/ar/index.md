---
title: "UOL بالعربية: الأساسيات"
lab: "uol"
source: "https://github.com/simomistralii/uol/blob/a584da0e4eaee7de3bc69fc8a1505c0a3b0347e5/docs/ar/index.md"
commit: "a584da0e4eaee7de3bc69fc8a1505c0a3b0347e5"
---

<div class="lab-source" markdown="0">Imported from <a href="https://github.com/simomistralii/uol/blob/a584da0e4eaee7de3bc69fc8a1505c0a3b0347e5/docs/ar/index.md"><code>simomistralii/uol/docs/ar/index.md</code></a> at commit <a href="https://github.com/simomistralii/uol/tree/a584da0e4eaee7de3bc69fc8a1505c0a3b0347e5"><code>a584da0</code></a>. This page is a copy: the repository is the source of truth.</div>
# UOL بالعربية: الأساسيات

UOL (لغة واحدة للجميع) لغة لكتابة المحافظ والعمليات على السلاسل: ملف مصدري واحد
يقرأه الإنسان وينفّذه الحاسوب، ويُكتب بالإنجليزية أو الفرنسية أو العربية أو
بخليط منها، ثم يُنتج **شجرة نحوية واحدة** ويُنفَّذ بالطريقة نفسها. ما يميّزه ليس
ما يسمح به، بل ما يرفضه، ولكل رفض رمز (`UOL-…`) يطبعه البرنامج.

الإصدار: **v0.2.0**. الوثائق المرجعية (المواصفة الكاملة، قائمة الفروق، الجداول
لكل سلسلة ولكل مكوّن) بالإنجليزية؛ هذه الصفحة تعطي الأساسيات وتدلّ عليها.

## البدء السريع

```console
$ git clone https://github.com/simomistralii/uol && cd uol
$ cargo build --release
$ ./target/release/uol run examples/wallet.en.uol --nodes nodes.toml
$ ./target/release/uol run examples/wallet.ar.uol --nodes nodes.toml   # نفس السطور
$ ./target/release/uol ast examples/wallet.ar.uol                       # الشجرة نفسها
```

العقد محلية فقط: `bitcoind` في وضع regtest، و`anvil`، و`solana-test-validator`.
لا يُقبل أي مزوّد RPC خارجي (`SEC-001`). ولتشغيل كل شيء بأمر واحد، يشغّل
[orchestra-lab](../../orchestra-lab/index.md) بيتكوين كورش
وgeth ومحقّق سولانا وrpc-mesh وindexer-lab؛ انظر
[`docs/orchestra.md`](../orchestra.md).

## السلاسل الإحدى عشرة، وما تُثبته فعلًا

بيتكوين (regtest)، لايتكوين، دوجكوين، إيثيريوم، BNB، بوليغون، أربيتروم، أوبتيميزم،
بيس، أفالانش، سولانا. تُعرَّف هوية كل عقدة قبل أول قراءة: بصمة الكتلة الأولى، أو
معرّف السلسلة، أو اسم الشبكة، حسب العائلة، والهوية تأتي من `registry-lab` مع
اقتباس مثبَّت.

وما يُثبته ذلك بالضبط: ثلاث عائلات جُرِّبت على عقدة حقيقية (`bitcoind` regtest،
و`anvil`، و`solana-test-validator`)، والباقي على عقد وهمية تجيب عن هويتها
الحقيقية. جدول [`docs/PROVENANCE.md`](../PROVENANCE.md) يقول، سطرًا بسطر، أيها
هو أيها. **لا شيء هنا يدّعي الجهوزية للشبكة الرئيسية**: الشبكة الرئيسية مرفوضة
بمعرّف السلسلة وباسم الشبكة وببصمة الكتلة الأولى، وكذلك السجل.

## أين تقرأ المزيد

| الوثيقة | المحتوى |
| --- | --- |
| [`docs/SPEC.md`](../SPEC.md) | المواصفة وإضافاتها |
| [`docs/deviations.md`](../deviations.md) | كل فرق، ولماذا |
| [`docs/PROVENANCE.md`](../PROVENANCE.md) | من يقرّر الهوية، ومن ينقل، وما تم إثباته |
| [`docs/refusals.md`](../refusals.md) | رموز الرفض الـ313، مولّدة من الشيفرة |
| [`docs/ar/refusals.md`](refusals.md) | عائلات الرفض، مشروحة بالعربية |
| [`docs/orchestra.md`](../orchestra.md) | منصة العرض بأمر واحد |
| [`docs/fr/index.md`](../fr/index.md) | الصفحة نفسها بالفرنسية |
