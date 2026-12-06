# معايرة النسخة العربية / Arabic calibration (honest results)

All data public, used locally for statistics only, nothing redistributed, no private data.

| Test | Data (license as stated) | Result |
|---|---|---|
| AI-text detect | CogniSAL/ARATECT; KFUPM-JRCAI/arabic-generated-social-media-posts (HF, no license stated) | AUC full length: ARATECT original 0.84 -> Arabic 0.93; KFUPM 0.73 -> 0.65. At 70 words: 0.64 -> 0.72 and 0.56 -> 0.55. Absolute verdicts flag formal human Arabic ~80%: use to compare drafts only. No re-weighting helped robustly, so none applied. |
| Speaking rate | TornadoLabs/masc-arabic (YouTube captions, academic-source terms) | 209k segments, median 110 wpm (IQR 86-139). ARABIC_WPM 130 -> 110 (applied). |
| Hook vs views | ScrapeExchange/youtube-video-821m-plus (CC BY-SA 4.0 on compilation; content belongs to creators) | 589 Arabic channels, 29,850 Shorts (5-60 s). Within-channel top vs bottom third AUC: original 0.497, Arabic 0.491 (CI ~0.48-0.51). No signal. Word count vs views corr 0.04. No hook-window or weight change justified. |

Limits: titles are not spoken hooks; views depend on far more than wording; hookscore catches weak hooks (AUC 0.99 on 26 hooks vs 10 weak ones written by us) but does NOT predict views. Caption lint is uncalibrated. Detect on short colloquial reel captions is unvalidated.

2026-12-06 (expanded reel check, signed in as the owner's account, read-only, human pace, 16 page loads): 38 external Arabic reels sampled across @ai_bilarabi, @dina.hashish, @try_applyy, plus one Mapify reel re-verified live. Observed support: the صار+capability frame, question hooks and how-to hooks all appear in external high-view Arabic AI reels (14.2K-103K views); two new opening shapes added to suggest.py (new-release-reaction, 66.4K; define-term, 212K collab). Still n=1-2 per pattern. hookscore unchanged: it ranks wording quality, it does not predict views.
