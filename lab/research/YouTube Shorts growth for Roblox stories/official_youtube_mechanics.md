# How YouTube itself says Shorts recommendation and growth work (as of 27 December 2026)

Label on every finding:
- **[A]** YouTube states it itself (Help Center, YouTube Blog, TeamYouTube post). "Read 27 Dec 2026" means an undated live page.
- **[B]** Press or a third party reporting what named YouTube staff said. I did not watch the underlying videos.
- **[C]** Third-party claim, unconfirmed or contradicted.

## 1. How does the Shorts feed choose and test videos? Is the "seed audience" official?

### Takeaway
The feed ranks each Short per viewer, on how it performs when shown and on that viewer's history. The "seed audience" idea is not pure folklore: YouTube's Shorts product lead used the term in 2023. No official source gives a test size, a pass mark or fixed stages.

### Cited Findings
- **[A]** Read 27 Dec 2026: Shorts are ranked on performance plus viewer personalization (watch and search history). YouTube says it has no opinion on the type of Short and favors no format. — [YouTube Help, Search & discovery tips, Shorts tab](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en)
- **[A]** Personalization cues for Shorts: Shorts or channels the viewer enjoyed, topics they watch, and trending songs or audio they engaged with. — [same page](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en)
- **[A]** Outside factors also move reach: topic interest, competition and seasonality. A Short with good metrics can get fewer impressions if other channels' Shorts do better; expect swings around major holidays. — [same page](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en)
- **[A]** Read 27 Dec 2026: each video is judged individually. One weak video does not penalize the channel, but a viewer who repeatedly stops watching a channel's videos can hurt it long term. — [YouTube Help, Good to know about recommendations](https://support.google.com/youtube/answer/16559651?hl=en)
- **[B]** Aug 2023, Todd Sherman (Shorts product lead): the system tries to find a Short's audience, sometimes a "seed audience". Early views of a few hundred or thousand are exploratory and can then drop. — [Search Engine Journal](https://www.searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953/); [TechCrunch, 25 Aug 2023](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- **[B]** Aug 2023, Sherman: long-form viewers tap on purpose, Shorts viewers swipe without knowing what is next, so the Shorts feed favors more diverse content. — [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- **[B]** Sep 2026, Todd Beaupré (senior director, growth and discovery): recommendations are generated per viewer when they open the app, and the system learns separately for subscribers, non-subscribers and new viewers. Secondhand only. — [Fliki](https://fliki.ai/blog/youtube-shorts-algorithm)
- **[C]** The "explore, then exploit" two-phase model and the "exploit ceiling" are vidIQ's explanation, not YouTube's. — [vidIQ, updated 9 Oct 2026](https://vidiq.com/blog/post/youtube-shorts-algorithm/)

### Inferences
- "Stuck at a few hundred views" fits Sherman's description of an exploratory audience that did not respond. It is not evidence of a penalty or shadowban.

### Gaps
- No official size, duration or pass mark for any test phase. Sherman's remark is three years old and I found no 2026 restatement.

## 2. Which signals matter, and how much?

### Takeaway
YouTube names a clear set for Shorts: percent who chose to view, average view duration, average percent viewed, then likes and post-watch surveys for enjoyment. It publishes no weights and no target numbers.

### Cited Findings
- **[A]** The most important page for this project. Order given for Shorts: (1) does the viewer watch, ignore or tap "not interested"; (2) do they stick around, measured by "% of viewers who chose to view, avg. view duration and avg. % viewed"; (3) did they enjoy it, judged by likes and survey results. — [YouTube Help, Shorts tab](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en)
- **[A]** Read 27 Dec 2026: primary signals platform-wide are watch history, search history, subscriptions, likes, dislikes, "Not interested", "Don't recommend channel" and satisfaction surveys. Different YouTube features weigh signals differently. — [YouTube Help, How recommendations work](https://support.google.com/youtube/answer/16089387?hl=en)
- **[A]** Metric definitions: "Stayed to watch" is the share of times viewers stayed past a Short's initial seconds. Average view duration and average percent viewed cover only people who stayed, not those who swiped at once. — [YouTube Help, Content performance](https://support.google.com/youtube/answer/12220281?hl=en)
- **[A]** Retention graph: flat means people watch through; gradual decline means fading interest; dips mean leaving or skipping; spikes mean rewatching or sharing (or confusion). YouTube advises moving strong moments earlier. — [YouTube Help, Audience retention](https://support.google.com/youtube/answer/9314415?hl=en)
- **[A]** 28 Jan 2025: creator Jenny Hoyos, on YouTube's own blog, says you have about one second to hook a viewer on Shorts. This is a creator's advice, not a system rule. — [YouTube Blog](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/)
- **[B]** Jan 2025, Beaupré: no single metric drives recommendations; clicks, watch time, likes, comments and surveys are all used, with weights varying by viewer and device. Secondhand. — [Fliki](https://fliki.ai/blog/youtube-shorts-algorithm)
- **[B]** Dec 2024, Sherman with Hoyos: recommendations adjust for duration; surveys feed an estimate of "valued watch time"; likes and shares are sparser signals than watch data. Single secondhand source; a targeted search did not confirm it. — [Fliki](https://fliki.ai/blog/youtube-shorts-algorithm)
- **[C]** Specific swipe cutoffs (60%, 70%, 30-40%) circulate in forum threads, conflict with each other and are not official. — [example YouTube Community thread](https://support.google.com/youtube/thread/480204254/youtube-shorts-suddenly-getting-very-low-views-%E2%80%93-what-could-be-the-reason?hl=en)

| Signal | Named by YouTube for Shorts ranking? |
|---|---|
| Viewed vs swiped away | Yes [A] |
| Average view duration and average % viewed | Yes, both [A] |
| Likes | Yes, as an enjoyment signal [A] |
| Satisfaction surveys | Yes [A] |
| "Not interested" | Yes [A] |
| Comments | Not on the Shorts page; only secondhand, for the platform generally [B] |
| Shares, saves, replays | Not on the Shorts page. Shares only secondhand [B]; none found for saves or replays |
| Subscriptions | A viewer-level personalization signal platform-wide [A]; not described as a per-Short score |

### Inferences
- A Short can show good average percent viewed and still fail, because that metric excludes people who swiped immediately. Read "Stayed to watch" first (opening problem), then the retention curve (story problem).
- Comments, shares and saves are worth earning for community and repeat viewing, but "saves are the top signal" style claims have no YouTube source here.

### Gaps
- No official weights. No official benchmark for a "good" swipe rate or percent viewed.
- No official statement found on whether loops help ranking (they are excluded from engaged views).

## 3. What changed in 2025-2026?

### Takeaway
Raw view counts are now inflated relative to older ones, so compare engaged views. The biggest feed change is the October 2026 originality update. The recency shift reported in late 2025 was never announced, but YouTube's Help Center now says the Shorts feed may weight recency.

### Cited Findings
- **[A]** 15 Oct 2024: square or vertical uploads up to 3 minutes count as Shorts. Supersedes the 60-second limit Sherman cited in 2023. — [YouTube Help](https://support.google.com/youtube/answer/15424877?hl=en)
- **[C]** 31 Mar 2025 is the widely cited date from which every start or replay of a Short counts as a view. — [vidIQ](https://vidiq.com/blog/post/youtube-shorts-algorithm/). **[A]** YouTube confirms the Shorts count changed "last year" (2025) but gives no day. — [TeamYouTube, Aug 2026](https://support.google.com/youtube/thread/433409976?hl=en)
- **[A]** 24 Aug 2026: views count from the first frame on all formats. The older metric survives as "Engaged views" in Advanced Mode. — [TeamYouTube](https://support.google.com/youtube/thread/433409976?hl=en)
- **[A]** 19 Aug 2026: the view change does not alter recommendations; average view duration and retention are still based on engaged views. — [YouTube Blog](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/)
- **[A]** 25 Jun 2026: the dislike button leaves Shorts, a heart replaces thumbs-up, and "Not interested" plus "Don't recommend this channel" carry negative feedback. — [YouTube Blog](https://blog.youtube/news-and-events/youtube-shorts-experience-updates-features/). Studio's Shorts dislike count stopped updating at the end of June; viewers can now give a reason with "Not interested"; 2x speed was added. — [TeamYouTube](https://support.google.com/youtube/thread/445002770?hl=en)
- **[A]** 24 Jul 2026: custom Shorts thumbnails, Partner Program creators first. On desktop, others choose from three suggested frames; the mobile app allows any frame. — [YouTube Blog](https://blog.youtube/news-and-events/youtube-studio-custom-thumbnail-updates/)
- **[A]** Announced 23 Sep 2026: Shorts series. Group Shorts into a show; the feed shows a "watch series" button leading to the episodes in order. — [TeamYouTube](https://support.google.com/youtube/thread/464270211?hl=en). Reported live globally on TV, mobile and web in the Nov 2026 update. — [TeamYouTube](https://support.google.com/youtube/thread/478252502?hl=en)
- **[A]** 1 Oct 2026: the Shorts feed further prioritizes original content. Channels that mainly aggregate or re-upload others' videos without significant change will likely get less distribution. — [TeamYouTube](https://support.google.com/youtube/thread/470890423?hl=en)
- **[B]** 1 Oct 2026, Rene Ritchie (Creator Liaison): voice-over that merely describes the screen, small technical edits and bulk templates do not make someone else's clip original; reach is re-evaluated if a channel changes. No start date or timeline given. — [Search Engine Journal](https://searchenginejournal.com/youtube-original-shorts-reposted-clips-reach/591774/)
- **[C]** 13 Nov 2026: Studio renamed Analytics to "Insights" and Trends to "Research". — [AIR Media-Tech roundup](https://air.io/en/trending/youtube-algorithm-in-2026-month-by-month-changes-that-affect-your-views). Consistent with Help pages now saying "YouTube Insights". — [YouTube Help](https://support.google.com/youtube/answer/12220281?hl=en)
- **[A]** 25 Nov 2026: second-by-second retention data is available for dates from this day on; earlier dates show less detail. — [YouTube Help](https://support.google.com/youtube/answer/9314415?hl=en)
- **[C]** Sep 2025: strategist Mario Joos reported Shorts older than about 30 days losing views across dozens of channels; he called it a theory, and some creators saw no drop. YouTube gave no response. — [Search Engine Journal, 5 Dec 2025](https://www.searchenginejournal.com/youtube-shorts-algorithm-may-now-favor-fresh-over-evergreen/562661/); [Tubefilter, 5 Dec 2025](https://www.tubefilter.com/2025/12/05/youtube-shorts-algorithm-change-new-uploads/)
- **[A]** Read 27 Dec 2026: the Shorts feed "may tune up on the recency of content" to help discovery of new content. This partly supports the claim above, but confirms neither a 30-day cutoff nor a September 2025 change. — [YouTube Help](https://support.google.com/youtube/answer/16559651?hl=en)

### Inferences
- For retention analysis, prefer Shorts with data from 25 Nov 2026 on; older curves are coarser.
- Do not compare raw views across 24 Aug 2026 or across the 2025 Shorts change; use engaged views.
- Shorts series fits episodic story content. It gives a next-episode path, but YouTube does not claim it boosts ranking.

### Gaps
- Threads report Shorts-feed drops from about 14 Dec 2026 ([example](https://support.google.com/youtube/thread/481939410/sudden-loss-of-shorts-feed-distribution-since-december-14-2026?hl=en)). I could read only the title and found no YouTube confirmation.

## 4. Do length, timing, frequency, hashtags, titles, covers, audio, reposting or niche matter?

### Takeaway
YouTube downplays almost all the "hacks". It says make the Short as long as the story needs, post at a pace you can keep, and do not delete and repost.

### Cited Findings

| Factor | What YouTube says | Label, date, source |
|---|---|---|
| Length | No ideal length. Use what the content needs, avoid filler, use retention curves. | [A] read 27 Dec 2026, [Help](https://support.google.com/youtube/answer/16559651?hl=en) |
| Posting time | Does not matter, except for news. | [B] Sherman, Aug 2023, [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/) |
| Frequency | "No minimum posting cadence required" to perform well. | [A] read 27 Dec 2026, [Help, Shorts tab](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en) |
| Frequency vs quality | Posting more does not itself help; quality over quantity. | [B] Sherman, Aug 2023, [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/) |
| Consistency | A consistent, sustainable schedule matters for audience expectations and wellbeing (not framed as ranking). | [A] read 27 Dec 2026, [Help](https://support.google.com/youtube/answer/13616979?co=YOUTUBE._YTVideoType%3Dshorts&hl=en) |
| Hashtags | Not required; sometimes useful. | [B] Sherman, Aug 2023, [SEJ](https://www.searchenginejournal.com/youtube-explains-how-shorts-algorithm-works/494953/) |
| Titles/metadata | Matter in Search, where metadata match is a factor. | [A] read 27 Dec 2026, [Help, Shorts tab](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en) |
| Changing title or thumbnail | Can move performance, because viewers react differently, not because of the edit itself. | [A] read 27 Dec 2026, [Help](https://support.google.com/youtube/answer/16559651?hl=en) |
| Cover frame | Less important for discovery in the Shorts feed; still useful for branding. | [A] 28 Jan 2025, [YouTube Blog](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/) |
| Trending audio | Can help discovery, not required. | [A] 6 May 2025, [YouTube Blog](https://blog.youtube/creator-and-artist-stories/debunking-common-myths-about-youtube-shorts/) |
| Delete and repost | Advised against; can look like spam. | [B] Sherman, Aug 2023, [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/) |
| Niche | Viewers are drawn to channels with a clear niche; but trying new formats does not confuse the algorithm. | [A] read 27 Dec 2026, [Help](https://support.google.com/youtube/answer/16559651?hl=en) |
| Mixing Shorts and long-form | Separate recommendation systems; no evidence Shorts hurt long-form. | [A] 6 May 2025, [YouTube Blog](https://blog.youtube/creator-and-artist-stories/debunking-common-myths-about-youtube-shorts/) |
| Uploading unlisted first | Should not significantly affect performance. | [A] read 27 Dec 2026, [Help](https://support.google.com/youtube/answer/16559651?hl=en) |

- Nuance on "separate systems": the current Help page says interest learned in one format does inform recommendations in others, though viewers crossing formats is uncommon. **[A]** — [YouTube Help](https://support.google.com/youtube/answer/16559651?hl=en)
- **[C]** vidIQ advises posting when your viewers are most active, which conflicts with Sherman's 2023 statement. — [vidIQ](https://vidiq.com/blog/post/youtube-shorts-algorithm/)
- **[C]** "13 and 60 seconds perform best" is third-party research, not YouTube. — [vidIQ](https://vidiq.com/blog/post/youtube-shorts-algorithm/)

### Inferences
- Because the cover is rarely seen before playback in the feed, frame 1 effectively does the thumbnail's job.

### Gaps
- Posting time, hashtags and reposting rest on 2023 statements; I found no newer official wording. The recency wording could make freshness matter more than in 2023, but YouTube does not link it to time of day.

## 5. Can old Shorts take off late? How are small channels treated?

### Takeaway
YouTube says Shorts get a chance regardless of channel size, and that audiences often build over time. It does not promise late take-offs, and the recency wording points the other way for the Shorts feed.

### Cited Findings
- **[B]** 29 Jul 2022, YouTube representative: every Short gets a chance whatever the channel or number of videos, and engagement usually builds over time rather than instantly. — [Search Engine Journal](https://www.searchenginejournal.com/youtube-shorts-algorithm/543939/)
- **[A]** Read 27 Dec 2026: new channels need time to build credibility. A substantial library of good content helps new viewers go deeper and makes further recommendations more likely. — [YouTube Help](https://support.google.com/youtube/answer/16559651?hl=en)
- **[A]** Recency may be weighted up in the Shorts feed. — [YouTube Help](https://support.google.com/youtube/answer/16559651?hl=en)
- **[C]** A third-party study of 9,982 Shorts on 676 channels found about 90% kept gaining views, but mostly very few; not a random sample. Read from a search summary, not the full study. — [OverseerOS](https://www.overseeros.com/blog/do-youtube-shorts-get-views-after-30-days)

### Inferences
- Late growth is possible but should not be the plan. Judge a Short after a few weeks, then move the lesson into the next one instead of reposting.

### Gaps
- No official statement on a new-channel boost for Shorts, and none on how often old Shorts revive.

## 6. Policies that could limit an animated Roblox story channel (AI narrator, known-IP references)

### Takeaway
AI narration and animation are allowed and not down-ranked as such. The real risks are repeating one story template, a wrong "made for kids" setting, claimed audio in Shorts over 1 minute, and monetization thresholds that jump on 1 February 2027.

### Cited Findings

**Inauthentic / repetitive content (affects monetization)**
- **[A]** Renamed from "repetitious" to "inauthentic" on 15 Jul 2025. Not allowed: template-like content, characters facing the same situation with the same outcome, slideshows, generic AI templates. Allowed: a series with a distinct storyline or focus per video, and the same intro/outro. — [YouTube Help, monetization policies](https://support.google.com/youtube/answer/1311392?hl=en)
- **[A]** The same page has an "unsatisfying or off-putting" category (emotionally manipulative formulas, shock without a story). It explicitly allows cohesive storylines and AI used to visualize an original character or to help with scripts, if the creator's vision is evident. — [same page](https://support.google.com/youtube/answer/1311392?hl=en)
- **[B]** 13 Jul 2026: this was a clarification into three groups, not new rules. AI voices are still allowed in general; the ban on AI personas covers expert advice on sensitive topics. — [Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/)

**AI disclosure**
- **[A]** May 2026: an "AI use" survey appears at upload, and YouTube may add a label itself. Disclosure covers realistic, meaningfully altered content; animation and fantastical scenes are exempt. A label alone does not affect recommendations or monetization. — [TeamYouTube](https://support.google.com/youtube/thread/424874071?hl=en)
- **[A]** AI-made videos can be recommended as broadly as others. — [YouTube Help](https://support.google.com/youtube/answer/16089387?hl=en)

**Made for kids (COPPA)**
- **[A]** The creator is legally responsible for the setting. Factors include subject, intended or actual audience, animated characters, and stories or games appealing to children; no single factor decides. "Kid" means under 13 in the US. — [YouTube Help](https://support.google.com/youtube/answer/9528076?hl=en)
- **[A]** "Mixed audience" content that targets children as one audience counts as made for kids. "Animated content that appeals to everyone" is a listed example of general audience, absent signs of targeting kids. — [same page](https://support.google.com/youtube/answer/9528076?hl=en)
- **[A]** Made for kids removes comments, save to playlist/Watch Later, the notification bell, cards and end screens, memberships and personalized ads. Such videos are more likely to be recommended beside other kids' videos. YouTube can override a wrong setting. — [YouTube Help](https://support.google.com/youtube/answer/9527654?hl=en)

**Copyright, IP and music**
- **[A]** Fan fiction, spin-offs and adaptations are derivative works, which the original owner has the right to control. — [YouTube Help, Copyright](https://support.google.com/youtube/answer/2797466?hl=en) (read via search excerpt)
- **[A]** Making something new from others' content, such as a parody, usually still needs permission; only a court decides fair use. — [YouTube Help, Copyright myths](https://support.google.com/youtube/answer/2797449?hl=en) (read via search excerpt)
- **[A]** Shorts over 1 minute with an active Content ID claim are blocked worldwide: not playable, recommended or monetized. No channel penalty. Shorts under 1 minute are unaffected. The English page still said this when read on 27 Dec 2026. — [YouTube Help](https://support.google.com/youtube/answer/15424877?hl=en)
- **[C, CONFLICT]** A 29 Sep 2026 report says that from 24 Sep 2026 a claim no longer automatically blocks new 1-3 minute Shorts, citing that same Help page. — [Quasa](https://quasa.io/fr/media/shorts-de-plus-d-une-minute-le-claim-content-id-ne-bloque-plus-toujours). One search excerpt of the Help page showed the same wording, but the en, en-GB and en-uk versions I opened did not. Treat blocking as the safe assumption.
- **[A]** Safe audio: the Shorts Audio Library (most songs up to 90 seconds, some 30 or 60) or royalty-free tracks from the YouTube Audio Library, which get no Content ID claim. — [YouTube Help](https://support.google.com/youtube/answer/15424877?hl=en)

**Partner Program and Shorts money**

| Item | Until 31 Jan 2027 | From 1 Feb 2027 |
|---|---|---|
| Ad-revenue entry (new creators) | 1,000 subscribers plus 4,000 qualified watch hours (12 months) or 10M qualified Shorts views (90 days) | 8,000 qualified watch hours (365 days) or 20M qualified Shorts views (90 days) |
| Earning from Shorts once in | No 10M rolling requirement | 10M qualified Shorts views in last 90 days |

- **[A]** Current thresholds. — [YouTube Help, YPP overview](https://support.google.com/youtube/answer/72851?hl=en). **[A]** New thresholds, announced 10 Aug 2026; existing members keep their status, fan-funding entry is unchanged, and Shorts revenue resumes automatically on crossing 10M again. — [YouTube Blog](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/?hl=en)
- **[A]** 12 Aug 2026: a qualified Shorts view is an engaged view on a public Short. Loops, ad views, and private, unlisted or deleted Shorts do not count. — [YouTube Blog](https://blog.youtube/news-and-events/youtube-monetization-qualified-watch-hours-shorts-views/)
- **[A]** Non-original Shorts (unedited clips, re-uploads) are ineligible for payment. Creators keep 45% of allocated Shorts revenue whether or not music is used. — [YouTube Help, Shorts monetization](https://support.google.com/youtube/answer/12504220?hl=en)

### Inferences
- Deleting a Short removes its views from the qualified count, a second reason not to delete and repost.
- Self-made Roblox animation with an original script is not the re-upload behavior the October 2026 update describes. YouTube has not addressed Roblox or fan-IP animation specifically.
- An AI narrator over clearly animated scenes appears not to need disclosure, but the pages never state that exact case. Answer the survey honestly; the label carries no stated reach cost.
- Roblox characters plus child-friendly stories touch several made-for-kids factors. "Not made for kids" is defensible only if the videos really target a general or teen audience. This is the owner's legal decision.
- 10M views in 90 days is about 111,000 engaged views per day.

### Gaps
- Not legal advice; no official guidance found on Roblox avatars or on named-IP references in Shorts.
- I did not check Roblox's own creator or brand rules.
- Whether the 1,000-subscriber minimum continues unchanged after 1 Feb 2027 was not confirmed in what I read.

## 7. Source reliability and limits

### Takeaway
The [A] items are strong. The [B] items from 2022-2023 may be out of date, and several Beaupré and Sherman items rest on one secondary blog.

### Cited Findings
- The Fliki article cites staff interviews without linking the underlying videos. Treat every claim sourced only to it as a lead, not a fact. — [Fliki](https://fliki.ai/blog/youtube-shorts-algorithm)
- AIR Media-Tech's 2026 roundup lists the 1 Sep 2026 Beaupré interview and says no rule changed in it. — [AIR Media-Tech](https://air.io/en/trending/youtube-algorithm-in-2026-month-by-month-changes-that-affect-your-views); [the video, not watched](https://www.youtube.com/watch?v=rHLjxrbXmmY)

### Inferences
- When older staff remarks and current Help pages differ (60 seconds vs 3 minutes, view counting, recency), follow the Help pages.

### Gaps
- Creator Insider videos were not watched or transcribed.
- Undated Help pages show today's wording, not when it was introduced.
