# Ch 3 · Reproductive Health

The last chapter of the unit leaves the microscope behind and looks at people and society: how a country keeps its people reproductively healthy, how births can be planned, when pregnancy may be ended legally, how infections spread and how couples who cannot have children can be helped. Marks here come from knowing the exact names of methods and devices, how each one works, and which assisted technique suits which problem.

:::tip You need from earlier
- **Hormones of the menstrual cycle:** FSH and LH, the LH surge, ovulation on about day 14 (Class 12, Ch 2).
- **Path of the gametes:** vas deferens for sperms, fallopian tube for the ovum (Class 12, Ch 2).
- **From zygote to blastocyst:** blastomeres, then implantation in the endometrium (Class 12, Ch 2).
- **Pathogens:** bacteria, viruses and protozoans cause different infections (Class 8–9 Science).
:::

## What reproductive health means

The World Health Organisation defines **[[reproductive health|reproductive-health]]** as total well-being in all aspects of reproduction: **physical, emotional, behavioural and social**. So a society is reproductively healthy only when people have working reproductive organs, information, access to care and the freedom to make choices.

India was among the first countries to plan for this at the national level. **Family planning** programmes began in **1951**. Today, broader programmes covering more reproduction-related areas run as **Reproductive and Child Health Care (RCH)** programmes.

How is reproductive health improved? Through awareness using audio-visual and print media; **sex education in schools**, so that young people get correct information and are not misled by myths; information about reproductive organs, adolescence, safe and hygienic sexual practices, sexually transmitted infections and AIDS; teaching couples about birth control, care of pregnant mothers, post-natal care of mother and child, the importance of breastfeeding, and equal opportunities for boys and girls; and medical facilities and support for all reproduction-related problems.

One legal step deserves a separate mention. **[[Amniocentesis|amniocentesis]]** is a test that finds the sex of a [[foetus]] from the chromosomal pattern in the **[[amniotic fluid|amniotic-fluid]]** around it. It can detect genetic disorders, but it was being misused to find the sex of the foetus, followed by abortion of girls. So there is a **statutory ban on amniocentesis for sex determination**, to check female [[foeticide]].

Signs that reproductive health has improved include lower **maternal and infant mortality**, more medically assisted deliveries, better post-natal care, more couples with small families, and better detection and cure of sexually transmitted diseases.

<aside class="side-note"><b>Side note:</b> In amniocentesis a little amniotic fluid is drawn through the mother's abdomen with a fine needle, guided by ultrasound, usually at about 15–20 weeks. Cells shed by the foetus float in it: their chromosomes are counted, and their DNA or enzymes can be tested.</aside>

```ng-explain
id: ch03-why-ban
prompt: In three lines, explain why amniocentesis is allowed for one purpose and banned for another.
lines: 3
answer: The foetal cells in the amniotic fluid show genetic and chromosomal disorders, so the test is useful and allowed for that. The same cells also show the sex chromosomes, and this was misused to abort female foetuses. So the law bans its use for sex determination, to check female foeticide.
```

**In one breath:** Reproductive health = physical, emotional, behavioural and social well-being in reproduction. India: family planning 1951 → RCH programmes; sex education and awareness; amniocentesis for sex determination is banned.

## Population and birth control

Better health care brought a sharp fall in the death rate, the **[[maternal mortality rate|maternal-mortality-rate]] (MMR)** and the **[[infant mortality rate|infant-mortality-rate]] (IMR)**, and more people are in the reproductive age. Population therefore rose fast. The world went from about 2 billion people in 1900 to about 6 billion in 2000 and 7.2 billion in 2011. India had about 350 million people at independence, came close to a billion by 2000 and crossed 1.2 billion in May 2011. Even a growth rate below 2% a year (20 per 1000 per year) makes a population grow rapidly.

Measures to slow this include motivating smaller families through [[contraception]], campaigns such as "**Hum Do Hamare Do**" (we two, our two), some young urban couples adopting a one-child norm, raising the legal **marriageable age to 18 for women and 21 for men**, and incentives for couples with small families.

An **ideal contraceptive** should be user-friendly, easily available, effective and reversible, with no or few side effects, and should not interfere with sexual drive, desire or the sexual act.

```ng-numerical
id: ch03-doubling-time
title: How fast is "only 2 %"?
question: A population grows by {{r}} per 1000 each year. About how many years does it take to double? (Rule of 70: doubling time ≈ 70 ÷ growth rate in %.)
var: r | 10 | 40 | 5
let: p = r/10
answer: 70/p
unit: years
dp: 0
tol: 4
step: {{r}} per 1000 per year = {{p:1}} % per year.
step: Doubling time ≈ 70 ÷ {{p:1}} = **{{70/p:0}} years**.
```

**In one breath:** Falling death rate, MMR and IMR raised population (India crossed 1.2 billion in 2011). Remedies: contraception, small-family campaigns, marriage age 18/21, incentives. An ideal contraceptive is user-friendly, available, effective, reversible and nearly free of side effects.

## Contraceptive methods

Contraceptive methods fall into six groups. Learn each with its example and how it works, because that is exactly how questions are framed.

**1. Natural methods** aim to stop ovum and sperm from meeting.
- **Periodic abstinence**: avoiding coitus from **day 10 to day 17** of the cycle, when [[ovulation]] is expected; this is the **fertile period**.
- **Withdrawal (coitus interruptus)**: the male withdraws before ejaculation.
- **[[Lactational amenorrhea|lactational-amenorrhea]]**: ovulation and the cycle do not occur during intense breastfeeding after delivery, so the chance of conception is almost nil, but only for up to **six months** after parturition.
These have almost no side effects but a **high failure rate**.

```ng-figure
id: ch03-fertile-window
title: Periodic abstinence: the fertile window
svg:
<svg viewBox="0 0 320 92" role="img" aria-label="28-day cycle bar with menstruation on days 1 to 5 and the fertile period on days 10 to 17" fill="none" stroke="currentColor">
<rect x="20" y="34" width="280" height="22" stroke-width="1.2"/>
<rect class="uf" x="20" y="34" width="50" height="22" fill-opacity="0.55" stroke="none"/>
<rect x="110" y="34" width="80" height="22" fill="#E0B400" fill-opacity="0.45" stroke="none"/>
<path stroke-width="1.6" d="M155,26V64"/>
<path stroke-opacity="0.4" d="M70,34V56M110,34V56M190,34V56"/>
<g fill="currentColor" stroke="none" font-size="10"><text x="16" y="72">1</text><text x="64" y="72">5</text><text x="104" y="72">10</text><text x="148" y="72">14</text><text x="184" y="72">17</text><text x="290" y="72">28</text><text x="28" y="24">Menses</text><text x="118" y="20">Ovulation</text><text x="232" y="24">Luteal days</text><text x="114" y="88">Fertile period: avoid coitus</text></g>
</svg>
caption: Avoiding coitus on days 10–17, around ovulation on about day 14, is periodic abstinence. Cycles vary, so the failure rate is high.
part: 45, 45 | Menstrual phase | Days 1–5 of the cycle.
part: 120, 45 | Fertile period | Days 10–17: ovulation is expected, so conception is possible.
part: 158, 45 | Ovulation | About day 14 in a 28-day cycle.
part: 245, 45 | Luteal days | After the fertile period; still not fully safe because cycles vary.
```



**2. Barrier methods** stop sperm from reaching the ovum physically.
- **Condoms** are thin rubber or latex sheaths covering the penis (male) or the vagina and cervix (female). "**Nirodh**" is a popular male condom. Condoms are disposable, self-inserted (so private) and also **protect against STIs and AIDS**, which is why their use has grown.
- **Diaphragms, cervical caps and vaults** are rubber barriers inserted into the female tract to **cover the cervix**. They are **reusable**.
- **Spermicidal** creams, jellies and foams are used with these barriers to raise their efficiency.

**3. [[Intra-uterine devices|intra-uterine-device]] (IUDs)** are inserted into the uterus through the vagina by a doctor or trained nurse.
- **Non-medicated IUDs**: Lippes loop.
- **Copper-releasing IUDs**: CuT, Cu7, Multiload 375.
- **Hormone-releasing IUDs**: Progestasert, LNG-20.

IUDs increase **[[phagocytosis]] of sperms** in the uterus, and the **copper ions** released **suppress sperm motility and fertilising capacity**. Hormone-releasing IUDs also make the **uterus unsuitable for [[implantation]]** and the **cervix hostile to sperms**. IUDs are ideal for women who want to **delay pregnancy or space children**, and are among the most widely accepted methods in India.

:::tip Lippes loop is not copper
Lippes loop is the non-medicated IUD. CuT, Cu7 and Multiload 375 release copper; Progestasert and LNG-20 release hormones.
:::

**4. Oral contraceptives (pills)** contain small doses of **[[progestogens|progestogen]]** or **progestogen–estrogen** combinations. They are taken daily for **21 days**, starting within the first five days of the cycle, then a gap of **7 days** (when menstruation occurs), and the pattern is repeated. Pills **inhibit ovulation and implantation** and alter the cervical mucus to stop or slow sperm entry. They are very effective, have few side effects and are well accepted. **Saheli**, developed at the Central Drug Research Institute (CDRI), Lucknow, is a **non-steroidal**, **once-a-week** pill with very few side effects.

<aside class="side-note"><b>Side note:</b> Why does a pill stop ovulation? Steady progestogen and estrogen hold back the release of FSH and LH from the pituitary (negative feedback, Ch 2). With no LH surge, no follicle bursts. In the 7 pill-free days the hormone level falls and the endometrium is shed.</aside>

**5. Injections and implants** under the skin contain progestogens alone or with estrogen. They act like pills but work for much longer. **Emergency contraception**: progestogens, progestogen–estrogen combinations or IUDs used within **72 hours** of coitus can prevent pregnancy after rape or unprotected intercourse.

**6. Surgical methods ([[sterilisation]])** are **terminal methods** for those who want no more children. In **[[vasectomy]]**, a small part of the **vas deferens** is removed or tied through a small cut in the scrotum. In **[[tubectomy]]**, a small part of the **fallopian tube** is removed or tied through a small cut in the abdomen or through the vagina. Both block gamete transport and are highly effective, but their **reversibility is very poor**.

```ng-fill
id: ch03-contraceptives
title: Contraceptive methods at a glance
cols: Method | Examples | How it works
row: Natural | periodic abstinence, withdrawal, lactational amenorrhea | [[avoid ovum–sperm meeting]]
row: Barrier | condoms, diaphragm, cervical cap, vault | [[block sperm entry]]
row: IUD | [[Lippes loop]]; CuT, Cu7, Multiload 375; Progestasert, LNG-20 | phagocytosis of sperms; [[Cu ions cut sperm motility]]; hostile uterus and cervix
row: Pills | progestogen ± estrogen; [[Saheli]] | stop [[ovulation and implantation]]; change cervical mucus
row: Injections, implants | progestogen ± estrogen | as pills, longer
row: Surgical | [[vasectomy, tubectomy]] | block gamete transport
```

These methods should not be used without a doctor's advice; possible side effects include nausea, abdominal pain, breakthrough bleeding, irregular menstrual bleeding and even breast cancer.

```ng-mnemonic
id: ch03-iud-types
title: Three kinds of IUD
trick: **L**ittle **C**ousins **P**lay **L**udo: **L**oop · **C**opper · **P**rogestasert / **L**NG-20
meaning: Non-medicated: **L**ippes loop. Copper-releasing: **C**uT, Cu7, Multiload 375. Hormone-releasing: **P**rogestasert, **L**NG-20.
prompt: Name one non-medicated, one copper-releasing and one hormone-releasing IUD.
```

```ng-mnemonic
id: ch03-pill-numbers
title: Numbers in contraception
trick: **21–7, 72, 6** (pill days, emergency hours, breastfeeding months)
meaning: Pills: **21** days on, **7** off. Emergency contraception within **72** hours. Lactational amenorrhea works up to **6** months.
prompt: Within how many hours must emergency contraception be used?
```

```ng-figure
id: ch03-sterilisation
title: Where the cut is made
svg:
<svg viewBox="0 0 330 330" role="img" aria-label="Vasectomy: both vasa deferentia cut and tied; tubectomy: both fallopian tubes cut and tied" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round">
<path stroke-opacity="0.35" d="M56,96C46,150 74,168 110,168S174,150 164,96"/>
<path stroke-opacity="0.5" d="M99,64V136Q110,146 121,136V64M107,58V140M113,58V140"/>
<ellipse cx="110" cy="26" rx="24" ry="14" stroke-opacity="0.5"/><rect x="98" y="42" width="24" height="16" rx="7" stroke-opacity="0.7"/>
<ellipse class="uf" cx="78" cy="138" rx="13" ry="19" fill-opacity="0.35"/><ellipse class="uf" cx="142" cy="138" rx="13" ry="19" fill-opacity="0.35"/>
<path class="u" stroke-width="3" d="M66,130C60,116 64,108 68,100M72,80C76,60 84,50 98,50M154,130C160,116 156,108 152,100M148,80C144,60 136,50 122,50"/>
<path stroke="#E0B400" stroke-width="3.5" d="M62,98L74,102M66,82L78,78M158,98L146,102M154,82L142,78"/>
<path stroke-width="0.8" d="M147,68L212,52M156,90L212,90M155,140L212,132"/>
<path stroke-opacity="0.3" d="M10,178H320"/>
<path d="M88,226C88,214 132,214 132,226C132,250 121,262 119,286H101C99,262 88,250 88,226Z"/><path stroke-opacity="0.5" d="M101,286L97,318M119,286L123,318"/>
<path class="u" stroke-width="3" d="M88,224C80,216 74,212 68,211M50,212C38,214 28,222 26,234M132,224C140,216 146,212 152,211M170,212C182,214 192,222 194,234"/>
<path stroke-width="1.2" d="M26,234L19,240M26,234L25,243M26,234L32,241M194,234L201,240M194,234L195,243M194,234L188,241"/>
<path stroke="#E0B400" stroke-width="3.5" d="M69,204V218M50,205V219M151,204V218M170,205V219"/>
<ellipse class="uf" cx="46" cy="250" rx="14" ry="9" fill-opacity="0.35"/><ellipse class="uf" cx="174" cy="250" rx="14" ry="9" fill-opacity="0.35"/>
<path stroke-width="0.8" d="M161,206L226,197M186,218L226,221M189,250L226,250M122,276L226,281"/>
<g fill="currentColor" stroke="none" font-size="11.5"><text x="8" y="16" font-weight="700">Vasectomy</text><text x="216" y="56">Vas deferens</text><text x="216" y="94">Cut and tied</text><text x="216" y="136">Testis</text><text x="8" y="318" font-weight="700">Tubectomy</text><text x="230" y="201">Cut and tied</text><text x="230" y="225">Fallopian tube</text><text x="230" y="254">Ovary</text><text x="230" y="285">Uterus</text></g>
</svg>
caption: Vasectomy (top) cuts and ties both vasa deferentia; tubectomy (bottom) cuts and ties both fallopian tubes. The gonads are not touched. Front views, simplified.
part: 70, 90 | Gap in the vas deferens | A small part is removed or tied, so sperms cannot leave the testis side.
part: 78, 140 | Testis | Untouched: it still makes sperms (which are reabsorbed) and testosterone.
part: 110, 50 | Prostate and seminal fluid | Still added, so semen is released but carries no sperms.
part: 60, 212 | Gap in the fallopian tube | Ovum and sperms can no longer meet in the ampulla.
part: 46, 250 | Ovary | Untouched: ovulation and the menstrual cycle go on.
```

<aside class="side-note"><b>Side note:</b> Sterilisation stops gametes, not hormones. After a vasectomy the testes still release testosterone into the blood; after a tubectomy the ovaries still ovulate and the cycle goes on. Sperms already beyond the cut take some weeks to clear, so another method is needed until a semen test shows none.</aside>

```ng-draw
id: ch03-draw-sterilisation
title: Draw the vasectomy and tubectomy sites
svg: ref: notes#ch03-sterilisation
time: 5
```

```ng-compare
id: ch03-vasectomy-vs-tubectomy
title: Vasectomy vs tubectomy
cols: Vasectomy | Tubectomy
row: Done in | males | females
row: Part cut or tied | vas deferens | fallopian tube
row: Approach | small cut in the scrotum | small cut in the abdomen, or through the vagina
row: Reversibility | very poor | very poor
```

```ng-video
id: ch03-video-contraceptives
title: How do contraceptives work? - NWHunter
youtube: https://www.youtube.com/watch?v=Zx8zbTMTncs
channel: TED-Ed
note: It sorts methods into three jobs: block sperms, disable sperms, suppress ovulation. Rule three columns on paper and place every NCERT method in one of them.
```

**In one breath:** Natural (days 10–17, withdrawal, lactational amenorrhea up to 6 months), barriers (Nirodh; diaphragms cover the cervix), IUDs (Lippes loop; Cu-releasing; hormone-releasing), pills (21 days + 7 off; Saheli weekly, non-steroidal), injections/implants, emergency within 72 h, and terminal sterilisation (vasectomy, tubectomy).

## Medical termination of pregnancy

**[[Medical termination of pregnancy|medical-termination-of-pregnancy]] (MTP)**, or induced abortion, is the intentional ending of a pregnancy before full term. Worldwide about 45–50 million MTPs are done each year, about one-fifth of all pregnancies. MTP is not meant for population control, but it does reduce numbers.

India **legalised MTP in 1971** with strict conditions to prevent misuse. As NCERT describes the law (the **MTP (Amendment) Act, 2017**), a pregnancy may be ended on certain grounds within the **first 12 weeks** on the opinion of **one** registered medical practitioner; between **12 and 24 weeks**, **two** registered medical practitioners must agree that the grounds exist. The grounds are that continuing the pregnancy would risk the woman's life or cause grave injury to her physical or mental health, or that there is a substantial risk the child would be born with serious physical or mental abnormalities.

MTPs are done to end unwanted pregnancies (after unprotected intercourse, contraceptive failure or rape) and when continuing a pregnancy would harm the mother, the foetus or both. They are relatively **safe in the first [[trimester]]** (up to 12 weeks); second-trimester abortions are much riskier. Two worrying trends are illegal MTPs by unqualified quacks, which are unsafe and can be fatal, and the misuse of amniocentesis to find the sex of the foetus followed by abortion of girls.

:::tip Which law to write
Write the NCERT version: 12 weeks with one registered medical practitioner, 12–24 weeks with two.
:::

<aside class="side-note"><b>Side note:</b> The Act was amended again in 2021: one practitioner's opinion up to 20 weeks, two for 20–24 weeks for certain groups of women, and a Medical Board beyond 24 weeks when the foetus has substantial abnormalities. In the exam, follow your textbook's 12 and 24 weeks.</aside>

```ng-fill
id: ch03-mtp-rule
title: MTP rule as NCERT gives it
cols: Stage of pregnancy | Opinion needed
row: Up to [[12 weeks]] | [[one]] registered medical practitioner
row: [[12 to 24 weeks]] | [[two]] registered medical practitioners
```

**In one breath:** MTP = intentional ending of pregnancy; legal in India since 1971; NCERT: up to 12 weeks with one RMP, 12–24 weeks with two; safest in the first trimester; quacks and sex-selective abortion are the dangers.

## Sexually transmitted infections

Infections spread by sexual contact are **[[sexually transmitted infections|sexually-transmitted-infection]] (STIs)**, also called venereal diseases (VD) or reproductive tract infections (RTI). Common ones are **gonorrhoea, syphilis, genital herpes, chlamydiasis, genital warts, trichomoniasis, hepatitis-B and HIV** (which leads to AIDS).

Some, like hepatitis-B and HIV, also spread by sharing injection needles or surgical instruments, by transfusion of infected blood, and from an infected mother to her foetus. Except for **hepatitis-B, genital herpes and HIV**, the others are completely curable if detected early and treated properly.

Early symptoms are mild: itching, fluid discharge, slight pain and swelling in the genital region. Infected women may have no symptoms at all for a long time. Mild symptoms and social [[stigma]] keep people from getting tested and treated, and that is dangerous, because untreated STIs can lead to **[[pelvic inflammatory disease|pelvic-inflammatory-disease]] (PID)**, abortions, still births, **[[ectopic pregnancy|ectopic-pregnancy]]**, infertility and even cancer of the reproductive tract. Anyone can be infected, but cases are highest in the **15–24 years** age group.

Prevention comes down to three rules: avoid sex with unknown or multiple partners; always use condoms during coitus; and, in case of doubt, see a qualified doctor early and complete the treatment.

```ng-mnemonic
id: ch03-not-curable
title: STIs that are not completely curable
trick: **Triple H**
meaning: **H**epatitis-B, genital **H**erpes, **H**IV. The others are curable if treated early.
prompt: Which three STIs are not completely curable?
```

<aside class="side-note"><b>Side note:</b> PID leads to ectopic pregnancy by scarring. Infection climbs from the vagina to the fallopian tubes, and scar tissue narrows them. Sperms may still pass, but the much larger embryo gets stuck and implants in the tube, which can burst. If both tubes close, the result is infertility. Vaccines exist against hepatitis-B and against the papilloma viruses that cause genital warts and cervical cancer.</aside>

```ng-video
id: ch03-video-sti
title: Sexually Transmitted Infections (STIs) | Reproductive Health | Biology | Khan Academy
youtube: https://www.youtube.com/watch?v=OLI8sdPvGak
channel: Khan Academy India - English
note: Then write from memory: eight STIs, three ways of spreading other than sexual contact, and three rules of prevention.
```

```ng-fill
id: ch03-sti-curable
title: Cause and cure
cols: Infection | Caused by | Fully curable if treated early?
row: Gonorrhoea | bacterium | [[yes]]
row: Syphilis | bacterium | [[yes]]
row: Tricho­moniasis | protozoan | [[yes]]
row: Hepatitis-B | [[virus]] | [[no]]
row: Genital herpes | [[virus]] | [[no]]
row: HIV | [[virus]] | [[no]]
```

**In one breath:** STIs include gonorrhoea, syphilis, genital herpes, chlamydiasis, genital warts, trichomoniasis, hepatitis-B and HIV; hepatitis-B, herpes and HIV are not fully curable. Untreated STIs cause PID, ectopic pregnancy and infertility. Prevent: no unknown or multiple partners, condoms, early treatment.

## Infertility and assisted reproductive technologies

Many couples are **[[infertile|infertility]]**: they cannot have children despite unprotected sexual co-habitation. Causes may be physical, [[congenital]], disease-related, drug-related, immunological or psychological. In India the woman is often blamed, but the problem is just as often with the man. Specialised clinics can diagnose and treat some causes; when correction is impossible, **assisted reproductive technologies (ART)** can help.

**[[In vitro fertilisation|in-vitro-fertilisation]] followed by embryo transfer (IVF–ET)**, the "test-tube baby" programme, works like this. Ova from the wife or a donor and sperms from the husband or a donor are collected and made to form a [[zygote]] in the laboratory, under conditions like those in the body. The zygote or early embryo is then transferred:

- **ZIFT** (zygote intra-fallopian transfer): zygote or early embryo with **up to 8 [[blastomeres|blastomere]]** into the **fallopian tube**.
- **IUT** (intra-uterine transfer): embryo with **more than 8 blastomeres** into the **uterus**.

Embryos formed by fertilisation inside a woman's body ([[in vivo|in-vivo]]) can also be transferred to help women who cannot conceive. Other techniques:

- **GIFT** (gamete intra-fallopian transfer): an **ovum from a donor** is placed in the fallopian tube of a woman who **cannot produce ova** but can provide a suitable environment for fertilisation and development.
- **ICSI** (intra-cytoplasmic sperm injection): a **sperm is injected directly into the ovum** in the laboratory to form an embryo.
- **[[Artificial insemination|artificial-insemination]] (AI)**: for men who cannot inseminate or have **very low sperm counts**, semen from the husband or a healthy donor is placed in the **vagina**, or in the **uterus** (**IUI**, intra-uterine insemination).

```ng-compare
id: ch03-art
title: Assisted reproductive technologies
cols: What is transferred, where | Suits
row: ZIFT | zygote / embryo (≤ 8 cells) → fallopian tube | woman who cannot conceive
row: IUT | embryo (> 8 cells) → uterus | woman who cannot conceive
row: GIFT | donor ovum → fallopian tube | woman who cannot produce ova
row: ICSI | sperm injected into ovum (lab) | very low sperm count or motility
row: AI / IUI | semen → vagina / uterus | man cannot inseminate; low sperm count
```

These techniques need highly skilled professionals and costly equipment, so they are available in only a few centres and only some can afford them; emotional, religious and social factors also hold people back. With so many orphaned and destitute children in India, **legal adoption** remains one of the best options for couples who want to be parents.

:::tip ZIFT vs GIFT
ZIFT transfers a zygote (fertilisation already done in the lab); GIFT transfers a gamete, the donor ovum, so fertilisation happens inside the body.
:::

```ng-steps
id: ch03-ivf-et
title: IVF–ET, the test-tube baby route
step: Collect **ova** (wife or donor) and **sperms** (husband or donor).
step: Let them fuse in the **laboratory**, under conditions like those in the body: a **zygote** forms (in vitro fertilisation).
step: Up to **8 blastomeres**: transfer into the **fallopian tube** (**ZIFT**).
step: More than **8 blastomeres**: transfer into the **uterus** (**IUT**).
```

```ng-mnemonic
id: ch03-zift-iut
title: ZIFT or IUT?
trick: **8 and below goes to the tube; above 8 goes to the uterus**
meaning: ZIFT: ≤ 8 blastomeres → fallopian tube. IUT: > 8 blastomeres → uterus. GIFT: a **G**amete (donor ovum) → tube.
prompt: Where is an embryo with more than 8 blastomeres transferred, and what is the method called?
```

```ng-video
id: ch03-video-gift
title: Artificial insemination and GIFT | Reproductive health | Biology | Khan Academy
youtube: https://www.youtube.com/watch?v=MNtbVGl3n48
channel: Khan Academy India - English
note: Then draw one uterus with its two tubes and mark with arrows where AI, IUI, GIFT, ZIFT and IUT each place their material.
```

```ng-fill
id: ch03-which-art
title: Which technique fits?
cols: Need | Technique
row: No ova, but a healthy tube | [[GIFT]]
row: Lab embryo, 8 cells | [[ZIFT]]
row: Lab embryo, 16 cells | [[IUT]]
row: Sperm put into the ovum in the lab | [[ICSI]]
row: Few sperms: semen placed in the uterus | [[IUI]]
```

**In one breath:** Infertility has many causes and can lie with either partner. IVF–ET → ZIFT (≤ 8 cells, tube) or IUT (> 8 cells, uterus); GIFT puts a donor ovum in the tube; ICSI injects a sperm into the ovum; AI/IUI places semen in the vagina or uterus. ART is costly and rare, so adoption is a strong option.
