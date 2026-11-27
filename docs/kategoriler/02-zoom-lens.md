# 2. Zoom ve Lens (Zoom and lens)

Kamera gövdesi sabit kalır; görüntüyü değiştiren lensin odak uzaklığıdır. Dolly zoom gibi karma teknikler de burada.

Bu kategoride **11** hareket var.

[← Tüm hareketler](../HAREKETLER.md)

## Yavaş zoom in — *Slow zoom in*

`id: slow-zoom-in`

**Ne yapar:** Kamera sabit; lens yavaşça yaklaşır.

**Etkisi:** Gerilimi yükseltir, bir yüzde ya da detayda yoğunlaşır.

**Prompt (kamera bloğu):**

```text
Camera body completely still; the lens zooms in slowly and evenly toward {subject}, then holds on the tight framing.
```

**Dikkat:** Model kamerayı ileri sürebilir (dolly). "zoom only, the camera does not move" yazın.

Etiketler: `duygu` `gerilim` `ugc`

---

## Yavaş zoom out — *Slow zoom out*

`id: slow-zoom-out`

**Ne yapar:** Kamera sabit; lens yakın bir detaydan yavaşça genişler.

**Etkisi:** Küçük bir detayın büyük bağlamını açığa çıkarır; mizahi ya da düşündürücü olabilir.

**Prompt (kamera bloğu):**

```text
Static camera; the lens slowly zooms out from a close detail of {subject} to reveal [the wider scene].
```

**Dikkat:** Geniş planda ne görüneceğini yazmazsanız model uydurur.

Etiketler: `açılış` `komedi` `mekan`

---

## Hızlı zoom in — *Fast zoom in*

`id: fast-zoom-in`

**Ne yapar:** Kısa ve kararlı bir zoom, ardından sabit tutuş.

**Etkisi:** "Şuna bak" der; önemli bir detaya işaret eder.

**Prompt (kamera bloğu):**

```text
Camera stays still; a quick, decisive zoom in on {subject}, then the frame holds steady.
```

**Dikkat:** Yavaş bir yaklaşmaya dönüşebilir. "quick" ve "then holds" yazın.

Etiketler: `gerilim` `keşif` `ürün`

---

## Hızlı zoom out — *Fast zoom out*

`id: fast-zoom-out`

**Ne yapar:** Özneden hızla uzaklaşan zoom; çevre birden ortaya çıkar.

**Etkisi:** Yalnızlık ya da beklenmedik bir durumun ortaya çıkması.

**Prompt (kamera bloğu):**

```text
Locked camera; fast zoom out from {subject} to reveal [the wider scene], then hold.
```

**Dikkat:** Kamera geri yürüyebilir. "zoom only" yazın ve geniş planı tarif edin.

Etiketler: `açılış` `dram`

---

## Crash zoom in — *Crash zoom in*

`id: crash-zoom-in` · **Süre:** < 0.5 sn

**Ne yapar:** Çok hızlı, vurucu bir zoom; özne merkezde.

**Etkisi:** Komedi, şok, punchline, sosyal medya kancası.

**Prompt (kamera bloğu):**

```text
Violent, punchy crash zoom straight into {subject}'s face in a fraction of a second, subject dead centre, camera body still, then freeze on the close-up.
```

**Dikkat:** Özne merkezde değilse zoom yana kayar. "subject centred" yazın.

Etiketler: `komedi` `kanca` `enerji`

---

## Crash zoom out — *Crash zoom out*

`id: crash-zoom-out` · **Süre:** < 0.5 sn

**Ne yapar:** Vurucu biçimde dışarı açılan zoom; büyük bir şeyi bir anda gösterir.

**Etkisi:** Komik ters köşe, twist.

**Prompt (kamera bloğu):**

```text
Sudden crash zoom OUT from a close-up of {subject} to a wide view revealing [the surprise], camera body still.
```

**Dikkat:** Modeller çoğu zaman içeri zoom yapar. "zoom OUT" büyük harfle ve açıkça yazılmalı.

Etiketler: `komedi` `kanca` `twist`

---

## Dolly zoom (Vertigo etkisi) — *Dolly zoom*

`id: dolly-zoom` · **Süre:** 3–4 sn

**Ne yapar:** Kamera bir yöne giderken lens ters yöne zoom yapar; özne aynı boyda kalır, arka plan esner.

**Etkisi:** Baş dönmesi, ani farkındalık, dehşet. Videoda bir kez kullanın.

**Prompt (kamera bloğu):**

```text
Vertigo effect on {subject}: their face stays exactly the same size in frame while the background behind them visibly stretches and warps in perspective, over 3 to 4 seconds.
```

**Dikkat:** Tekniği değil sonucu anlatın. Yalnız "dolly zoom" yazarsanız model düz bir zoom yapar.

Etiketler: `gerilim` `korku` `twist`

---

## İçeri dolly zoom — *Dolly zoom in*

`id: dolly-zoom-in`

**Ne yapar:** Kamera yaklaşır, lens genişler; arka plan geriye doğru düşer.

**Etkisi:** Şok, içe çöküş, dünyanın uzaklaşması.

**Prompt (kamera bloğu):**

```text
{subject} stays the same size in frame while the background recedes and falls away behind them, perspective stretching outward.
```

**Dikkat:** Normal yaklaşmada arka plan büyür. "background shrinks away, face same size" yazın.

Etiketler: `duygu` `korku`

---

## Dışarı dolly zoom — *Dolly zoom out*

`id: dolly-zoom-out`

**Ne yapar:** Kamera uzaklaşır, lens daralır; arka plan özneye doğru yaklaşır.

**Etkisi:** Sıkışmışlık, panik, duvarların üstüne gelmesi.

**Prompt (kamera bloğu):**

```text
{subject} stays the same size in frame while the background compresses and looms closer behind them, the walls seeming to close in.
```

**Dikkat:** Normal geri çekilmede özne küçülür. "background closes in, subject same size" yazın.

Etiketler: `gerilim` `panik`

---

## Yo-yo zoom — *Yo-yo zoom*

`id: yo-yo-zoom` · **Süre:** < 1 sn

**Ne yapar:** Hızlı içeri ve hemen geri dışarı zoom; kamera sabit.

**Etkisi:** Komik vurgu, meme tarzı tepki.

**Prompt (kamera bloğu):**

```text
Quick zoom in on {subject} and immediately back out to the original framing, all in under one second, camera body static.
```

**Dikkat:** Tek yönlü kalabilir. "ends exactly at the starting framing" yazın.

Etiketler: `komedi` `kanca`

---

## Isırık zoom'u — *Eating zoom*

`id: eating-zoom` · **Süre:** < 1 sn

**Ne yapar:** Isırık anına zamanlanmış hızlı zoom; yiyeceğin dokusunda biter.

**Etkisi:** İştah açar; yemek reklamlarının klasik vuruşu.

**Prompt (kamera bloğu):**

```text
As the bite happens, a snap zoom onto {subject} in under one second, ending on an extreme close-up of the texture, steam and sauce, holding there.
```

**Dikkat:** Model yüzde ya da masada bitirebilir. Bitişin yiyeceğin yakın planı olduğunu yazın.

Etiketler: `yemek` `ürün` `kanca`

---
