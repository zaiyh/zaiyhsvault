# Which statistics separate Shorts that stall at 10K-50K from ones that pass 100K?

## 1. Does any measure clearly separate Shorts under 50K from Shorts over 100K?

### Takeaway
No. In 148 collected Shorts, likes and comments per 1,000 views overlap almost completely, and stayed-to-watch and shares cannot be tested because nobody over 100K published them with a view count. "700-1,000 likes per 100K views" is not a dividing line: every 10K-50K Short here with a like count already meets or beats it.

### Cited Findings
The table is `stalled_vs_growing.csv` in this folder. Groups are set by latest views, not by proof that growth ended. It holds one row per Short, with blanks where a number was not published. Rates use the view count at the time likes and comments were read.

| Measure | 10K-50K: lowest / middle / highest (count) | Over 100K: lowest / middle / highest (count) | Chance a random 100K+ Short scores higher* |
|---|---|---|---|
| Likes per 1,000 views | 10 / 31 / 90 (24) | 15 / 21 / 85 (11) | 46% |
| Comments per 1,000 views | 0.09 / 0.56 / 4.8 (22) | 0.02 / 0.27 / 3.9 (36) | 37% |
| Average % viewed | 13 / 83 / 150 (7) | 62 / 82 / 99 (3) | 52% (too few) |
| Engaged views as a share of views | 55.9, 56.5 (2) | 53.5, 57.4 (2) | 50% (too few) |
| Stayed to watch | 75 / 79.5 / 90 (8) | none published | cannot test |
| Shares per 1,000 views | 0 (1) | none published | cannot test |

*50% means the measure tells you nothing.

**Same channel, similar stories (the fairest test here).** 29 GBloxzs Roblox story Shorts, public counts read 30 Dec 2026:

| | 10K-50K (17) | Over 100K (4) |
|---|---|---|
| Likes per 1,000 | 12 / 36 / 68 | 15 / 47.5 / 85 |
| Comments per 1,000 | 0.23 / 0.60 / 3.25 | 0.19 / 2.66 / 3.90 |

- Three of the four big ones had high comment rates, but [Worst Animal Power](https://www.youtube.com/shorts/jbXuYtXbVRk) passed 173K with 0.19 comments and 15 likes per 1,000. [Worst Villain](https://www.youtube.com/shorts/xS0HCPQgYPg) had 3.25 comments and 63 likes per 1,000 at 24K, though it was one day old.

**High scores that still stalled**
- [User-supplied, unverified] Case A: 82% stayed, 27K views, 566 likes (21 per 1,000), 0 shares. Case B: 90% stayed and 90% viewed, stopped at 50K. Case C: 87% stayed, 93.9% viewed, 900+ likes (90 per 1,000), 48 comments, stopped at 10K. (r/shortsAlgorithm thread, 30 Dec 2026; no link supplied.)
- [First-hand without proof, 17 Sep 2026] 87.3% stayed, 27 of 31 seconds watched, stopped at 27.6K. — [YouTube Community](https://support.google.com/youtube/thread/468209113?hl=en)
- [Excerpt only; site blocked us] 88% viewed and 235% retention, stuck at 13K. — [BlackHatWorld](https://www.blackhatworld.com/seo/youtube-shorts-10k-jail.1671813/) (the exact thread for this excerpt is uncertain)

**Modest scores that still grew**
- [First-hand without proof, Dec 2026] An animated Reddit story had 7 comments and 500+ likes at 27K views, with 62% viewed. It was at 889K by 28 Dec. At 27K its comment rate was 0.26 per 1,000. — [Upuekin](https://www.upuekin.com/ai-youtube-shorts-a-reddit-story-channel-went-from-2-views-to-889k-after-two-flops/)
- [Public counts] Large Roblox channels pass 1M views with 0.02-1.0 comments per 1,000, e.g. [Cheater](https://www.youtube.com/shorts/nY0AtUwqTl4), 6.8M views and 131 comments.

**Bigger samples agree**
- [Vendor, 1 Nov 2026] 17,185 Shorts. Middle like rate is 22.4 per 1,000 at 10K-99.9K views and 18.0 at 100K-999.9K. On 78% of 189 channels, the smaller Shorts had the *higher* like rate. — [OverseerOS](https://www.overseeros.com/blog/good-like-to-view-ratio-youtube-shorts)
- [Vendor] Middle comment rate is 0.63 per 1,000 at 10K-99.9K, 0.34 at 100K-999.9K and 0.14 above 1M. — [OverseerOS](https://www.overseeros.com/blog/good-comment-to-view-ratio-youtube-shorts)
- [Vendor, 9 Nov 2026] 32,069 Shorts showed no wall at 10K: 357 sat just below it and 370 just above. — [OverseerOS](https://www.overseeros.com/blog/youtube-shorts-stuck-at-10k-views)
- [First-hand, one channel, 16 Nov 2026] Across 312 Shorts, average % viewed was weakly linked to 7-day views (+0.28). 37 of the 39 that passed 1,700 views had 70% or more viewed, but 80% of those with 70%+ still did not pass. — [aqua_writer](https://note.com/aqua_writer/n/naba835a8e767?hl=en)
- [First-hand, one channel] The creator's own team compared every metric with views. Likes, comments and shares did not matter; swiping, retention and rewatching did. No figures were published. — [Jenny Hoyos, 9 Dec 2024](https://www.youtube.com/watch?v=_tWy-_otnUc)

**The one hint for shares**
- [First-hand without proof, 2023] A Short with about 20 shares per 100 views and 92% stayed did very well. Its creator suspected the shares but said retention could explain it too. No view count was given. — [Hoyos interview transcript](https://yttranscript.ai/video/As7abwNhG7Y)

### Inferences
- High stayed and viewed figures look like an entry ticket, not a guarantee. Very low ones do seem to cap a Short: at one 218-video channel, 139% average viewed still stalled near 1,500 views because over 70% swiped away. — [arukun_lab](https://dev.to/arukun_lab/why-139-retention-shorts-still-stall-at-1500-views-reverse-engineering-stayed-to-watch-from-4fef)
- **Sample bias.** People post when they are surprised, so "great numbers but it stalled" is over-represented and quiet successes are missing. Winners rarely publish swipe figures. Rates also drift down as a Short reaches strangers, so a small Short's rate cannot be compared directly with a big one's.
- The rows mix channel sizes, years and topics. View counting changed on 31 March 2025, and some December 2026 rows overlap a YouTube fault; the CSV flags these.

### Gaps
- No stayed-to-watch figure with a view count was found for any Short over 100K. This is the most important missing number.
- Only one share count (0) was found. The idea that low shares cause stalls is untested, not disproved.
- Some like rates for public-count rows were copied from our earlier notes without the raw like count.

## 2. Do growth curves pause and restart, and after how many days?

### Takeaway
Yes, some do, after anything from half a day to about two months. Big late restarts from the 10K-100K range are uncommon: roughly 1 in 8 doubled after day 7 in one small sample, and none gained 100,000 views in an eight-day check of older Shorts.

### Cited Findings
| Case | Pause | What happened next |
|---|---|---|
| [Reddit Dummy Short 2](https://www.upuekin.com/ai-youtube-shorts-a-reddit-story-channel-went-from-2-views-to-889k-after-two-flops/), Dec 2026 | About 15 hours at 18 views | 1,600 at day 7 (683 is also stated); 30K public on 28 Dec, after the channel's third Short took off |
| [Reddit Dummy Short 1](https://www.upuekin.com/ai-youtube-shorts-a-reddit-story-channel-went-from-2-views-to-889k-after-two-flops/), Dec 2026 | 262 at day 7 | 23K public on 28 Dec |
| [Maron](https://note.com/maron_vtuber/n/n98d9d3174460), March 2023 | About 4 days near 600 views, then a second stall at 300K | 270K on 10 March; second surge late on 11 March to 450K, then finished |
| [Jenny Hoyos](https://yttranscript.ai/video/As7abwNhG7Y), 2023 interview | 50K after 5 days, against her usual 1M | She trimmed the last second; it "went flying". Final views not given |
| [lucid_robin](https://note.com/lucid_robin9492/n/n33d8a3bc53ab?hl=en), date not captured | Stalled at about 5-10K for weeks | 16,512 at day 50, 349,171 at day 70 |
| [BloxNoob](https://www.youtube.com/watch?v=VXWctr0XcmU), Roblox, 2026 | Pause not shown | 450K in April, 1.7M on 30 Dec |

- [Vendor, 29 Oct 2026] 160 Shorts matched from day 7 to about day 30. Among 54 that had 10K-99,999 views at day 7, the middle one already had 83% of its day-30 views, and 7 (13%) at least doubled. For 100K+ Shorts, 18 of 50 doubled. — [OverseerOS](https://www.overseeros.com/blog/youtube-shorts-views-after-7-days)
- [Vendor, 24 Oct-8 Nov 2026] 9,982 Shorts, middle age 72 days, watched for about 8 days. In the 10K-100K group the middle gain was 159 views. None starting below 100K gained 100,000 or more. — [OverseerOS](https://www.overseeros.com/blog/do-youtube-shorts-get-views-after-30-days)
- [First-hand, one channel] About 95% of views came in the first two days. — [aqua_writer](https://note.com/aqua_writer/n/naba835a8e767?hl=en)

### Inferences
- Older Shorts sometimes rise when a new one hits. The two Reddit Dummy flops fit that, though the cause is not shown.

### Gaps
- These cases were found because they restarted, so they cannot show how often it happens.
- No study found recorded hourly or daily curves with a pause clearly marked. A 27,832-video daily panel exists, but only a search excerpt was seen and its files returned an error. — [GitHub](https://github.com/Masaya-Nakahara/youtube-shorts-daily-panel)

## 3. What does YouTube officially say about stalling, wider audiences, and likes, comments and shares?

### Takeaway
YouTube says a Short is tried on a first audience and then grows or tapers depending on the response. Interactions count when there are enough of them, but no weight, pass mark or view level is given, and the usual reason it names for weak results is a higher swipe-away rate.

### Cited Findings
- **Official, 23 Aug 2023 (older):** Shorts lead Todd Sherman described a "seed audience", after which a Short gets more traffic or may "taper off". — [Creator Insider](https://www.youtube.com/watch?v=n3jsYK_-aRU&t=388s)
- **Official, July 2025:** he again described early test audiences and expansion beyond them. — [YouTube Insider](https://www.youtube.com/watch?v=LsJD6qPBP5o)
- **Official, 9 Dec 2024:** likes, dislikes, comments and shares carry "a decent amount of signal" when there is enough volume. Watch time and viewed-versus-swiped exist on every video. When a Short underperforms, the usual finding is that more people swiped away. — [YouTube Insider](https://www.youtube.com/watch?v=_tWy-_otnUc)
- **Official, 1 Sep 2026 (all of YouTube, not only Shorts):** likes, dislikes, comments, surveys and watch time are all used, with no fixed weights. Missing comments are not treated as a lack of engagement. Shares were not in the spoken list. — [YouTube Insider](https://www.youtube.com/watch?v=rHLjxrbXmmY)
- **Official, 11 Dec 2026:** asked about Shorts stuck near 150 views despite about 80% retention, @TeamYouTube pointed to watch duration, likes, watch history and swipe rate. It did not mention comments or shares. — [X](https://x.com/TeamYouTube/status/2131325103795286233)
- **Official, read 30 Dec 2026:** ranking uses the share who chose to view, average view duration and average % viewed. A good Short may get fewer impressions if others are "performing even better", and topics differ in how broad their appeal is. — [YouTube Help](https://support.google.com/youtube/answer/11914225?hl=en&co=YOUTUBE._YTVideoType%3Dshorts)
- **Official, read 30 Dec 2026:** it is "common" for viewers to become interested in old videos later. This is general advice, not about Shorts. — [YouTube Help](https://support.google.com/youtube/answer/141805?hl=en)
- **Official, December 2026:** a fault that cut Shorts views was marked fixed on 21 Dec. — [YouTube Community](https://support.google.com/youtube/thread/482113939?hl=en)

### Inferences
- "It ran out of the first audience and the next one swiped more" fits the official description of a stall. Studio's stayed-to-watch figure by day would test that better than comment counts.

### Gaps
- No official statement was found about stopping at 10K, 30K or 50K, or about a like, comment or share quota.
- No official figure exists for how often old Shorts revive.

## 4. After repeated stalls, what did people change before a bigger Short, and what did not help?

### Takeaway
The changes that came before bigger Shorts were mostly a different topic or format, or a clearer first second. Pushing for comments, copying one's own hit and adding length did not help in the cases found. None of these were controlled tests.

### Cited Findings
**Followed by a bigger Short**
- Topic choice only, with editing and volume unchanged: 58K monthly views in June, 1.12M in September, 2.02M in October. [First-hand] — [Xector](https://www.xector1.com/post/short-1million-b-san)
- Expressive characters, more cuts, a moving first shot, music and a longer story, all at once: flops, then 889K. — [Upuekin](https://www.upuekin.com/ai-youtube-shorts-a-reddit-story-channel-went-from-2-views-to-889k-after-two-flops/)
- A new format, four old Shorts playing at once with a "comment your favourite" prompt: about 2M, against 14K-118K for ordinary ones. — [Tweedex, 20 Nov 2026](https://www.youtube.com/watch?v=fIrvcekYNzQ)
- Re-posting a 500-view flop with new sound and title: 24K. — [floppys, 2025](https://www.youtube.com/watch?v=xjvEaHEL5P8)
- Cutting a one-second drop at the end: % viewed rose from 83 to 88 and views took off again. — [Hoyos](https://yttranscript.ai/video/As7abwNhG7Y)
- A stronger first second, brighter background and bigger text: 90 days near zero, then about 952K in a week. **Weak: promotional post, no proof.** — [Kakeru](https://note.com/freelife_creator/n/n564567feea7a)

**Did not help**
- Asking followers to flood a Short with comments: many comments, no extra views. — [Nem, Jan 2026](https://note.com/nemchan_nel/n/n2feff99fc0a2?hl=en)
- Three more Shorts like a 450K hit: about 1,000, 1,000 and 500 views. — [Maron](https://note.com/maron_vtuber/n/n98d9d3174460)
- Lengthening trivia Shorts from 35 to 53 seconds: middle views 1,034 and 1,039. — [Suisei498, Sep 2026](https://qiita.com/Suisei498/items/ce9284b13f89a14f5532)
- Changing format, editing, length, titles and captions during the December 2026 fault. — [YouTube Community](https://support.google.com/youtube/thread/481602080?hl=en)

### Inferences
- For a channel already holding viewers well, the next thing to test is how many strangers care about the premise, not how to get more comments. This is a judgement from uncontrolled cases.
- Change one thing at a time over several Shorts. A single hit cannot show which change worked.
- Useful numbers to log per Short at day 1, 2, 7 and 30: shown in feed, stayed to watch, average % viewed, likes, comments, shares and subscribers. Falling stayed-to-watch as feed showings rise would point to a wider audience caring less.

### Gaps
- People who changed something and still stalled rarely write about it, so the "helped" list is flattering.
- Reddit was not opened. BlackHatWorld and Medium blocked access. Spanish, Portuguese and Korean searches gave no extra usable cases; Japanese gave most of the non-English ones.
