"""Build public/library/gop-2028-race/index.html (EN/IT/RO) in the format of the other Library posts."""
import re

from pathlib import Path
SITE = str(Path(__file__).resolve().parents[2] / 'public')
SLUG = 'gop-2028-race'
src = open(f'{SITE}/library/us-midterms-2026/index.html', encoding='utf-8').read()
base_css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
# keep the shared article styles, drop the map-specific block of the midterms post
base_css = base_css.split('.mapfig{')[0]
nav = re.search(r'(<nav aria-label="Site".*?</nav>)', src, re.S).group(1)
lang_script = re.search(r'(<script>\n\(function \(\) \{\n  var OK.*?</script>)', src, re.S).group(1).replace('midterms-lang', 'gop2028-lang')
analytics = re.search(r'(<!-- Cloudflare Web Analytics -->.*?<!-- End Cloudflare Web Analytics -->)', src, re.S).group(1)

EXTRA_CSS = '''
.c-v{fill:var(--s1);stroke:var(--s1)}.c-r{fill:var(--s2);stroke:var(--s2)}.c-d{fill:var(--muted);stroke:var(--muted)}
.chart .soft{fill-opacity:.35;stroke:none}.chart .solid{stroke:none}
.chart .link{stroke:var(--rule);stroke-width:4;stroke-linecap:round}
.chart .ln{fill:none;stroke-width:3}
.chart .base{stroke:var(--rule);stroke-width:1}
.chart .vlab{font:12px var(--sans);fill:var(--muted)}
.chart .vlab.b{font-weight:600;fill:var(--ink)}
.chart .end{font:600 13px var(--sans)}
.chart .end.c-v,.chart .end.c-r{stroke:none}
.ct{font:600 16px/1.35 var(--sans);margin-bottom:2px}
.cs{font:14px/1.4 var(--sans);color:var(--muted);margin-bottom:6px}
.legend .dot{display:inline-block;width:12px;height:12px;border-radius:50%;background:var(--ink);vertical-align:-1px;margin-right:6px}
.legend .dot.soft{opacity:.3}
@media (max-width:600px){.chart .vlab,.chart .end,.chart .lbl{font-size:21px}.chart .ax{font-size:16px}}
'''

def pct(v, l):
    s = f'{v:g}'
    return (s.replace('.', ',') if l != 'en' else s) + '%'

def chart_markets(l, L):
    rows = [('JD Vance', 'v', 32, 32), ('Marco Rubio', 'r', 21, 26), ('Ron DeSantis', 'd', 16, 16)]
    x = lambda v: 170 + v / 50 * 560
    g = []
    for i, (n, c, a, b) in enumerate(rows):
        y = 44 + i * 62
        # when the two readings are close, push the labels apart so they never overlap
        ya = y - 17
        if abs(a - b) < 4:
            # readings almost equal: new value above the dots, previous value below them
            (xa, ta), (xb, tb), ya = (x(a), 'middle'), (x(b), 'middle'), y + 30
        elif abs(a - b) < 10:
            (xa, ta), (xb, tb) = ((x(a) + 6, 'end'), (x(b) - 6, 'start')) if a < b else ((x(a) - 6, 'start'), (x(b) + 6, 'end'))
        else:
            (xa, ta), (xb, tb) = (x(a), 'middle'), (x(b), 'middle')
        g.append(f'<g><text class="lbl" x="152" y="{y+5}" text-anchor="end">{n}</text>'
                 f'<line class="link" x1="{x(a):.1f}" y1="{y}" x2="{x(b):.1f}" y2="{y}"/>'
                 f'<circle class="c-{c} soft" cx="{x(a):.1f}" cy="{y}" r="9"><title>{n}, {L["d1"]}: {pct(a,l)}</title></circle>'
                 f'<circle class="c-{c} solid" cx="{x(b):.1f}" cy="{y}" r="9"><title>{n}, {L["d2"]}: {pct(b,l)}</title></circle>'
                 f'<text class="vlab" x="{xa:.1f}" y="{ya}" text-anchor="{ta}">{pct(a,l)}</text>'
                 f'<text class="vlab b" x="{xb:.1f}" y="{y-17}" text-anchor="{tb}">{pct(b,l)}</text></g>')
    return (f'<figure><div class="ct">{L["c1t"]}</div><div class="cs">{L["c1s"]}</div>'
            f'<div class="legend"><span><i class="dot soft"></i>{L["d1"]}</span><span><i class="dot"></i>{L["d2l"]}</span></div>'
            f'<svg class="chart" viewBox="0 0 760 206" role="img" aria-label="{L["c1t"]}">{"".join(g)}</svg>'
            f'<figcaption>{L["c1c"]}</figcaption></figure>')

def chart_nh(l, L):
    polls = [('UNH', 53, 7), ('St Anselm', 46, 27), ('St Anselm', 37, 30), ('UNH', 36, 26), ('St Anselm', 38, 36), ('St Anselm', 38, 38)]
    xs = lambda i: 74 + i * 108
    y = lambda v: 250 - v / 60 * 210
    out = [f'<line class="base" x1="40" y1="250" x2="640" y2="250"/>']
    for k, (n, c) in enumerate([('JD Vance', 'v'), ('Marco Rubio', 'r')]):
        vals = [p[1 + k] for p in polls]
        pts = ' '.join(f'{xs(i)},{y(v):.1f}' for i, v in enumerate(vals))
        out.append(f'<polyline class="ln c-{c}" style="fill:none" points="{pts}"/>')
        for i, v in enumerate(vals):
            out.append(f'<circle class="c-{c} solid" cx="{xs(i)}" cy="{y(v):.1f}" r="5"><title>{n}, {L["months"][i]} 2026 ({polls[i][0]}): {v}%</title></circle>')
        out.append(f'<text class="vlab b" x="{xs(0)-12}" y="{y(vals[0])+5:.1f}" text-anchor="end">{vals[0]}%</text>')
        ly = y(vals[-1]) - 12 if c == 'v' else y(vals[-1]) + 24
        out.append(f'<text class="end c-{c}" x="{xs(5)+14}" y="{ly:.1f}">{n.split()[-1]} {vals[-1]}%</text>')
    for i, p in enumerate(polls):
        out.append(f'<text class="lbl" x="{xs(i)}" y="274" text-anchor="middle">{L["months"][i]}</text>'
                   f'<text class="ax" x="{xs(i)}" y="292" text-anchor="middle">{p[0]}</text>')
    return (f'<figure><div class="ct">{L["c2t"]}</div><div class="cs">{L["c2s"]}</div>'
            f'<svg class="chart" viewBox="0 0 760 300" role="img" aria-label="{L["c2t"]}">{"".join(out)}</svg>'
            f'<figcaption>{L["c2c"]}</figcaption></figure>')

def org(kind, href, text):
    return f'<a class="org org-{kind}" href="{href}" target="_blank" rel="noopener">{text}</a>'

K = org('fc', 'https://kalshi.com', 'Kalshi')
PM = org('fc', 'https://polymarket.com', 'Polymarket')
PC = org('poll', 'https://www.pollcheck.com/primaries/republican/', 'PollCheck')
SA = org('poll', 'https://www.anselm.edu', 'Saint Anselm College')
EM = org('poll', 'https://emersoncollegepolling.com', 'Emerson College')
USAT = org('news', 'https://www.usatoday.com/story/news/politics/2026/11/16/cygnal-2028-presidential-primary-poll/92811750007/', 'USA Today')
YG = org('poll', 'https://yougov.com/en-us/articles/55977-jd-vance-kamala-harris-top-lists-preferred-2028-presidential-candidates-november-9-11-2026-economist-yougov-poll', 'YouGov')
EM2 = org('poll', 'https://emersoncollegepolling.com/national-poll-rubio-leads-2028-gop-nomination-contest-ossoff-rises-among-democrats/', 'Emerson College')
USAT2 = org('news', 'https://www.yahoo.com/news/politics/articles/jd-vance-behind-marco-rubio-192147261.html', 'USA Today')
NW = org('news', 'https://newsweek.com/jd-vance-dealt-2028-blow-against-marco-rubio-in-post-midterm-poll-12741514', 'Newsweek')
AX = org('news', 'https://axios.com/2026/11/19/republicans-israel-poll-2028-primary-states', 'Axios')
VIN = org('news', 'https://vinnews.com/2026/11/23/rubio-holds-double-digit-lead-over-vance-in-early-state-2028-gop-primary-poll/', 'VIN News')
AP = org('news', 'https://www.pbs.org/newshour/politics/trump-auditions-potential-successors-as-rubio-and-vance-join-him-for-white-house-briefing', 'AP')
FOX2 = org('news', 'https://www.foxnews.com/politics/trump-says-vance-rubio-doing-fantastically-ahead-2028-republican-presidential-primary', 'Fox News')
FOX3 = org('news', 'https://www.foxnews.com/politics/marco-rubios-2028-stock-surges-among-house-republicans-trump-insiders-split-vance', 'Fox News')
DB = org('news', 'https://www.thedailybeast.com/hunt-for-vances-2028-fans-ends-in-embarrassing-result/', 'Daily Beast')
AP2 = org('news', 'https://www.pbs.org/newshour/politics/gop-midterm-losses-mean-new-openings-and-risks-for-potential-2028-presidential-candidates', 'AP')
HH = org('news', 'https://www.yahoo.com/news/politics/articles/jd-vance-tops-2028-gop-181251504.html', 'The Columbus Dispatch')
NW2 = org('news', 'https://www.newsweek.com/jd-vance-hidden-advantage-marco-rubio-2028-poll-12794624', 'Newsweek')
TIME = org('news', 'https://time.com/article/2026/12/04/2028-presidential-election-republican-contenders', 'TIME')
KOMO = org('news', 'https://komonews.com/news/nation-world/jd-vance-samford-university-alabama-american-democracy-midterm-elections-2028-donald-trump-republican-party', 'KOMO News')
ABC = org('news', 'https://abcnews.com/Politics/rubios-plans-early-2027-leave-door-open-presidential/story?id=138831341', 'ABC News')
WT = org('news', 'https://www.washingtontimes.com/news/2026/dec/12/jd-vance-doesnt-object-marco-rubio-2028-presidential-run/', 'The Washington Times')
TT = org('news', 'https://www.turkiyetoday.com/world/vance-says-he-will-seriously-consider-2028-presidential-run-in-new-year-3234214', 'Türkiye Today')
WE = org('news', 'https://www.washingtonexaminer.com/news/campaigns/congressional/4833270/ron-desantis-rules-out-senate-run/', 'Washington Examiner')
REU = org('news', 'https://www.koreatimes.co.kr/world/20261209/here-are-the-republicans-emerging-as-potential-2028-presidential-candidates', 'Reuters')
USAT3 = org('news', 'https://aol.com/articles/democratic-front-runner-gop-tie-180401000.html', 'USA Today')
YALE = org('poll', 'https://youthpoll.yale.edu/fall-2026-results', 'Yale Youth Poll')
MI = org('poll', 'https://manhattan.institute/article/the-wide-open-middle-survey-analysis-of-american-voters-following-the-2026-midterms', 'Manhattan Institute')
FOX = org('news', 'https://www.foxnews.com/politics/trump-told-donors-we-need-elect-jd-source-confirms-weighs-vance-rubio-2028.amp', 'Fox News')

SOURCES = '''<ol class="sources">
<li><b>Prediction-market prices, 4 October, 4, 9, 16, 23 and 30 November and 7 and 14 December 2026.</b> <a href="https://defirate.com/odds/republican-nominee/">DeFi Rate (Kalshi and Polymarket, prices updated 14 December, 8:36 pm ET; previous readings 7 December, 4:52 pm ET, 30 November, about 11:30 am ET, 23 November, 5:20 am ET, 16 November, 7:39 pm ET, and 9 November, 1:14 pm ET)</a>; <a href="https://kalshi.com/markets/kxpresnomr/republican-primary-winner/kxpresnomr-28">Kalshi market page (read 15 December, 02:48 UTC: Vance 31–32%, Rubio 26%, DeSantis 16%)</a>; <a href="https://kalshiview.com/markets/2028-republican-presidential-nominee/">KalshiView (Kalshi snapshot, 30 November, 16:01 UTC: Vance 32%, Rubio 20%, DeSantis 16%; earlier snapshot, 22 November: Vance 30%, Rubio 24%, DeSantis 16%)</a>; <a href="https://newsweek.com/jd-vance-dealt-2028-blow-against-marco-rubio-in-post-midterm-poll-12741514">Newsweek (Kalshi and Polymarket, 19 November)</a>; <a href="https://www.newsweek.com/college-republicans-snub-vance-and-rubio-for-surprise-2028-pick-12712777">Newsweek (Kalshi and Polymarket, 13 November; College Republican straw polls)</a>; <a href="https://www.newsweek.com/trump-asked-who-should-succeed-him-what-he-said-12685327">Newsweek (Kalshi and Polymarket, 8 November)</a>; <a href="https://defirate.com/prediction-markets/republican-presidential-nominee-odds/">DeFi Rate (Kalshi and Polymarket, 4 October)</a>; <a href="https://www.tampafp.com/vp-vances-2028-odds-slip-after-midterm-shellacking-florida-gov-desantis-surges-on-prediction-markets/">Tampa Free Press (Kalshi, 3–4 November; DeSantis interview on SiriusXM)</a>; <a href="https://news.kalshi.com/p/2026-midterms-recap-the-mega-mega-blue-tsunami">Kalshi midterms recap</a>.</li>
<li><b>Trump on his successor.</b> <a href="https://www.newsweek.com/trump-asked-who-should-succeed-him-what-he-said-12685327">Newsweek (CBS, 60 Minutes, aired 8 November 2026)</a>; <a href="https://www.pbs.org/newshour/politics/trump-auditions-potential-successors-as-rubio-and-vance-join-him-for-white-house-briefing">AP via PBS NewsHour, 21 November 2026 (White House briefing of 20 November)</a>; <a href="https://www.foxnews.com/politics/trump-says-vance-rubio-doing-fantastically-ahead-2028-republican-presidential-primary">Fox News (interview, 21 November 2026)</a>; <a href="https://www.ibtimes.co.uk/trump-praises-aoc-declines-2028-endorsement-1833805">IBTimes UK, 21 November 2026</a>.</li>
<li><b>Vance undecided on 2028.</b> <a href="https://www.nj.com/politics/2026/11/jd-vance-hits-roadblock-over-possible-2028-presidential-bid.html">NJ.com, 9 November 2026, citing The Wall Street Journal</a>; <a href="https://www.yahoo.com/news/politics/articles/vance-won-t-decision-2028-032509201.html">Mediaite via Yahoo News, 16 November 2026, citing Axios (decision after the new year)</a>; <a href="https://newsweek.com/jd-vance-dealt-2028-blow-against-marco-rubio-in-post-midterm-poll-12741514">Newsweek, 19 November 2026 (Vance: “We’ll figure it out sometime next year”)</a>; <a href="https://www.foxnews.com/politics/gop-midterm-bloodbath-exposes-cracks-vances-2028-white-house-ambitions">Fox News, 14 November 2026 (reaction to Vance’s post-election remarks)</a>.</li>
<li><b>New national polls after the midterms.</b> <a href="https://yougov.com/en-us/articles/55977-jd-vance-kamala-harris-top-lists-preferred-2028-presidential-candidates-november-9-11-2026-economist-yougov-poll">YouGov (Economist/YouGov poll, 9–11 November 2026, published 13 November)</a>; <a href="https://www.usatoday.com/story/news/politics/2026/11/16/cygnal-2028-presidential-primary-poll/92811750007/">USA Today (Cygnal poll, 4–5 November 2026, published 16 November)</a>; <a href="https://emersoncollegepolling.com/national-poll-rubio-leads-2028-gop-nomination-contest-ossoff-rises-among-democrats/">Emerson College Polling (national poll, 14–16 November 2026, released 19 November)</a>; <a href="https://www.yahoo.com/news/politics/articles/jd-vance-behind-marco-rubio-192147261.html">USA Today via Yahoo News, 19 November 2026 (Emerson results)</a>; <a href="https://newsweek.com/jd-vance-dealt-2028-blow-against-marco-rubio-in-post-midterm-poll-12741514">Newsweek, 19 November 2026 (Emerson; Echelon Insights, 12–16 November)</a>; <a href="https://townhall.com/news/dmitri-bolt/2026/11/20/a-new-poll-puts-this-republican-in-the-lead-for-2028-n2686806">Townhall, 20 November 2026 (Emerson results with a list of names; RealClearPolitics average)</a>.</li>
<li><b>Early-state poll (OnMessage for CAM Action, 7–10 November 2026).</b> <a href="https://axios.com/2026/11/19/republicans-israel-poll-2028-primary-states">Axios, 19 November 2026 (sponsor, dates, sample)</a>; <a href="https://vinnews.com/2026/11/23/rubio-holds-double-digit-lead-over-vance-in-early-state-2028-gop-primary-poll/">VIN News, 23 November 2026 (primary figures, overall and by state)</a>.</li>
<li><b>Developments in the week to 30 November 2026.</b> <a href="https://www.foxnews.com/politics/marco-rubios-2028-stock-surges-among-house-republicans-trump-insiders-split-vance">Fox News, 25 November 2026 (House Republicans on Rubio)</a>; <a href="https://www.thedailybeast.com/hunt-for-vances-2028-fans-ends-in-embarrassing-result/">Daily Beast, 30 November 2026, citing a profile in The Atlantic by Vivian Salama and Matt Viser</a>.</li>
<li><b>Developments in the week to 7 December 2026.</b> <a href="https://www.yahoo.com/news/politics/articles/jd-vance-tops-2028-gop-181251504.html">The Columbus Dispatch via Yahoo News, 4 December 2026 (Harvard CAPS/Harris poll, 20–23 November, released 2 December)</a>; <a href="https://time.com/article/2026/12/04/2028-presidential-election-republican-contenders">TIME, 4 December 2026 (Harvard CAPS/Harris; Nikki Haley on NBC’s Meet the Press)</a>; <a href="https://www.newsweek.com/jd-vance-hidden-advantage-marco-rubio-2028-poll-12794624">Newsweek, 5 December 2026 (Prolific poll, 30 November–1 December)</a>; <a href="https://www.pbs.org/newshour/politics/gop-midterm-losses-mean-new-openings-and-risks-for-potential-2028-presidential-candidates">AP via PBS NewsHour, 6 December 2026 (openings for potential candidates; DeSantis interview with The New York Times; Josh Hawley)</a>; <a href="https://www.yahoo.com/news/politics/articles/possible-vance-rubio-challenger-floats-170853285.html">NJ.com via Yahoo News, 20 November 2026 (DeSantis interview with The New York Times)</a>; <a href="https://komonews.com/news/nation-world/jd-vance-samford-university-alabama-american-democracy-midterm-elections-2028-donald-trump-republican-party">KOMO News (Sinclair), 1 December 2026 (Vance at Samford University)</a>.</li>
<li><b>Developments in the week to 14 December 2026.</b> <a href="https://abcnews.com/Politics/rubios-plans-early-2027-leave-door-open-presidential/story?id=138831341">ABC News, 10 December 2026 (Rubio’s plans for early 2027; State Department response)</a>; <a href="https://www.washingtontimes.com/news/2026/dec/12/jd-vance-doesnt-object-marco-rubio-2028-presidential-run/">The Washington Times, 12 December 2026 (Vance interview with The Wall Street Journal)</a>; <a href="https://www.turkiyetoday.com/world/vance-says-he-will-seriously-consider-2028-presidential-run-in-new-year-3234214">Türkiye Today, 10 December 2026 (Vance on Fox News; Rubio’s press conference of 9 December)</a>; <a href="https://www.koreatimes.co.kr/world/20261209/here-are-the-republicans-emerging-as-potential-2028-presidential-candidates">Reuters via The Korea Times, 8 December 2026 (Reuters/Ipsos poll, 2–7 December; potential candidates; Trump interview of 19 November)</a>; <a href="https://www.washingtonexaminer.com/news/campaigns/congressional/4833270/ron-desantis-rules-out-senate-run/">Washington Examiner, 14 December 2026 (DeSantis rules out a 2030 Senate run)</a>.</li>
<li><b>National polls published 8–14 December 2026.</b> <a href="https://aol.com/articles/democratic-front-runner-gop-tie-180401000.html">USA Today via AOL, 14 December 2026 (NBC News Decision Desk poll powered by SurveyMonkey, 16 November–7 December)</a>; <a href="https://youthpoll.yale.edu/fall-2026-results">Yale Youth Poll, fall 2026 (10–24 November)</a>; <a href="https://www.courthousenews.com/poll-finds-buttigieg-and-rubio-narrowly-lead-in-potential-2028-presidential-primaries/">Courthouse News, 14 December 2026 (Yale: dates and sample)</a>; <a href="https://manhattan.institute/article/the-wide-open-middle-survey-analysis-of-american-voters-following-the-2026-midterms">Manhattan Institute, 8 December 2026 (19–23 November)</a>; <a href="https://www.pollcheck.com/primaries/republican/">PollCheck (Zogby poll, 1–2 December)</a>; <a href="https://www.realclearpolling.com/latest-polls/2028">RealClearPolling, latest 2028 polls (read 15 December; NBC, Manhattan Institute, Cygnal figures)</a>.</li>
<li><b>DeSantis on the midterm result.</b> <a href="https://www.newsweek.com/ron-desantis-issues-dire-prediction-for-gop-after-stunning-midterm-defeat-12666035">Newsweek</a>.</li>
<li><b>Polls.</b> <a href="https://www.pollcheck.com/primaries/republican/">PollCheck, national Republican primary average (updated 15 December 2026: 19 polls from 18 pollsters, last 60 days; previous reading: 11 polls, 60 days to 31 October 2026)</a>; <a href="https://www.pollcheck.com/primaries/republican/new-hampshire/">PollCheck, New Hampshire polls and average (updated 15 December 2026)</a>; <a href="https://www.abc27.com/news/top-stories/marco-rubio-jd-vance-virtually-tied-in-2028-presidential-primary-poll-emerson-college-polling/amp/">abc27 (Emerson College poll, May 2026)</a>; <a href="https://www.realclearpolling.com/polls/president/republican-primary/2028/national">RealClearPolling, national polls and average (checked 10 November 2026)</a>; <a href="https://www.realclearpolling.com/polls/president/republican-primary/2028/new-hampshire">RealClearPolling, New Hampshire polls (checked 10 November and 8 December 2026)</a>.</li>
<li><b>Trump, Vance and Rubio on 2028.</b> <a href="https://www.foxnews.com/politics/poll-complicates-vance-status-trump-likely-2028-heir-apparent.print">Fox News (Vance–Rubio ticket; Rubio backing Vance)</a>; <a href="https://www.foxnews.com/politics/trump-told-donors-we-need-elect-jd-source-confirms-weighs-vance-rubio-2028.amp">Fox News (Trump’s remark to donors; Vance’s plans after the midterms)</a>; <a href="https://www.jpost.com/american-politics/article-885672">Jerusalem Post (Reuters)</a>; <a href="https://digital-release.cbs42.com/?p=2047668">CBS 42 (endorsement expected after the midterms)</a>; <a href="https://arynews.tv/us-vp-vance-campaigns-hometown-eye-on-2028">ARY News (AFP)</a>; <a href="https://gulfnews.com/amp/story/world%2Famericas%2Fvance-2028-buzz-grows-but-midterms-could-sting-1.500705402">Gulf News (AFP, RNC finance role)</a>.</li>
<li><b>Closeness to Trump as a liability.</b> <a href="https://justthenews.com/nation/states/center-square/poll-vance-widens-lead-2028-republican-presidential-primary-field">The Center Square, via Just the News</a>.</li>
</ol>'''

C = {}
C['en'] = dict(
 weekly='This article will be updated every week with new numbers and relevant developments. Last updated: 15 December 2026.',
 eyebrow='Library · Data · 5 November 2026',
 h1='After the midterms, the race to succeed Trump is suddenly open', h1s='Vance vs Rubio, and a late challenger: what the markets and the polls say',
 dek='Two days after Democrats won control of both chambers of Congress, the money riding on the 2028 Republican nomination moved fast. JD Vance is still the favourite, but his lead has narrowed sharply, and Ron DeSantis, written off for most of the year, is back in the conversation.',
 stamp=['About 10 min read', 'Figures as of 15 December 2026', 'A source for every figure'],
 orgkey='Links in the text: <span class="k k-news">news organisations</span><span class="k k-poll">pollsters and researchers</span><span class="k k-fc">forecasters and markets</span>',
 alt='Illustration in the style of a wrestling fight card: VANCE vs RUBIO under a 2028 championship belt. Market odds on Kalshi, 14 December: Vance 32%, Rubio 26%. National polls, average on 15 December: Vance 30.1%, Rubio 29.6%. New Hampshire, Saint Anselm College poll, October: 38% each. Late challenger: Ron DeSantis, from about 5% before the midterms to 16% on Kalshi.',
 cap=f'The contest at a glance. Free to share. Odds: {K}, 14 December 2026; polls: {PC} and {SA}.',
 d1='7 Dec 2026', d2='14 Dec 2026', d2l='14 Dec 2026, latest reading',
 c1t='Rubio climbs again: Vance’s lead on the markets is down to 6 points', c1s='Kalshi: implied chance of winning the 2028 Republican nomination',
 c1c=f'Gap between Vance and Rubio: 27 points on 4 October, 8 points on 4 November, 13 points on 9 November, 20 points on 16 November, 6 points on 23 November, 11 points on 30 November and on 7 December, 6 points on 14 December. Source: {K} prices via DeFi Rate and Tampa Free Press.',
 months=['Feb', 'Mar', 'Jun', 'Jul', 'Aug', 'Oct'],
 c2t='New Hampshire: Rubio has caught up with Vance', c2s='Republican primary polls in New Hampshire, 2026',
 c2c=f'Polls of likely or registered Republican primary voters by the University of New Hampshire (UNH) and {SA}, via {PC}, as of 15 December 2026. Not charted: the November OnMessage poll, with only about 250 respondents in the state (see the text below).',
 body=lambda c1, c2: f'''
<h2>What’s new this week</h2>
<div class="callout"><b>Update of 15 December.</b> Rubio closed much of the gap this week. On {K}, he rose from 21% on 7 December to 26% on 14 December, while Vance stayed at 32% and DeSantis at 16%. {PM} had Vance at about 34% (31% a week earlier), Rubio at 26% (20%) and DeSantis at just under 14% (16%) (DeFi Rate, 14 December). The {PC} national polling average, which could be checked again for the first time since early November, now has the two virtually level: Vance 30.1%, Rubio 29.6%, against 39% and 18% at the end of October. An NBC News poll released on 13 December has them tied at 32% ({USAT3}). No new poll of New Hampshire alone was found.<br><br>Nobody among the leading names declared, but the positioning was more visible. {ABC} reported on 10 December, citing unnamed sources, that Rubio’s plans for early 2027 are being designed around the possibility that he leaves the State Department in the first months of the year to launch a campaign. The department’s head of public affairs called this “baseless speculation from anonymous sources”, and Rubio says he has “no plans” to leave. On 11 December Vance told The Wall Street Journal that “Marco doesn’t need my blessing” to run ({WT}). On 14 December DeSantis ruled out running for the Senate in 2030 and left the question of 2028 open ({WE}).</div>
<h2>How do you measure a race nobody has entered yet?</h2>
<p>None of the leading Republicans has formally declared for 2028. Three instruments still give a useful reading:</p>
<ul>
<li><b>Prediction markets</b> such as {K} and {PM}, where traders buy contracts that pay out if a candidate wins. A price of 34 cents means the market puts that candidate’s chances at about 34%.</li>
<li><b>Polls of likely primary voters</b>, which measure today’s preference. This far out, they mostly reflect name recognition.</li>
<li><b>Signals from the party itself</b>: whom Donald Trump blesses, where the big donors go, who actually decides to run.</li>
</ul>
<p>Each measures something different. Read together, they show a contest that has shifted.</p>
<h2>What the markets say</h2>
{c1}
<p>The big move came within 24 hours of the results. On election day, DeSantis was still trading around 5%; by the next evening he was near 20%, while Vance slipped from 35% to 31%. A month earlier, on 4 October, Kalshi had Vance at 45% and Rubio at 18%. In the days that followed, prices settled somewhat: by 9 November Vance was back at 34%, Rubio at 21% and DeSantis at 17%. On 16 November, Vance stood at 37%, Rubio at 17% and DeSantis at 16%. The following week Rubio climbed: by 23 November Kalshi had Vance at 31%, Rubio at 25% and DeSantis still at 16%, about three times his pre-election price. On {PM} the gap was wider, with Vance at about 29%, Rubio at 19% and DeSantis at 16% (DeFi Rate, 23 November). In the following week Rubio gave back part of that gain: on 30 November, and again on 7 December, Kalshi had Vance at 32%, Rubio at 21% and DeSantis at 16%. Then he climbed again: on 14 December Kalshi had Vance still at 32%, Rubio at 26% and DeSantis at 16%, while Polymarket had Vance at about 34%, Rubio at 26% and DeSantis at just under 14% (DeFi Rate, 14 December). No other name traded at 5% or more on either market; the next were John McEntee, at 3.1% on both, and the commentator Tucker Carlson, at 3% on Polymarket and 2.8% on Kalshi.</p>
<p>What traders rewarded in DeSantis was distance. He called the outcome a worst-case scenario for Republicans and, in a SiriusXM interview, argued that the confrontation with Iran was pushing up fuel prices and hurting working-class voters. He also called for a ban on stock trading by members of Congress. In an interview with The New York Times released on 20 November, he said that “V.P.s tend to be derivative” and that “a lot of people, if they’re smart, they would kind of wait to see how things are developing”, without naming Vance. After a defeat, a Republican willing to criticise the administration looks like an asset to the market.</p>
<div class="callout">A caution: these markets are thin and react to headlines. A one-day jump can fade as fast as it came.</div>
<h2>What the voters say</h2>
<p>The polls have moved the same way. Before the midterms, Vance led clearly nationally: the {PC} average of 11 national polls through 31 October had him at 39%, ahead of Rubio (18%), Donald Trump Jr. (13%) and DeSantis (9%). On 15 December the same average, now based on 19 polls over the previous 60 days, some of them taken before the vote, had Vance at 30.1% and Rubio at 29.6%, with DeSantis at 11.2% and Trump Jr. at 8.3%. RealClearPolling’s average, with polls up to 1 November, had Vance at 38%, Rubio at 26% and DeSantis at 8%. The last national poll before the vote, by AtlasIntel (31 October–1 November), put Rubio ahead, 46% to 33%; the other national polls in RealClearPolling’s list since late August show Vance ahead by 12 to 22 points (RealClearPolling, checked 10 November). Once the post-election polls were added, the RealClearPolitics average showed Rubio narrowly ahead, by 35.4% to 34%, with DeSantis at 10.2%, according to Townhall (20 November).</p>
<p>The polls taken after the vote point in different directions. In an Economist/{YG} poll of 9–11 November, which asked intended Republican primary voters an open question about whom they would vote for, 40% named Vance, 33% Rubio, 14% DeSantis and 9% Donald Trump. An Echelon Insights poll of 12–16 November had Vance at 40%, Rubio at 26% and DeSantis at 12% ({NW}). Other surveys put Rubio in front. A Cygnal survey of 3,000 midterm voters on 4–5 November, reported by {USAT}, found Rubio ahead of Vance by more than three points, with DeSantis a distant third; RealClearPolling lists the result as 34%, 31% and 14%. The {EM2} poll of 14–16 November, of 1,000 registered voters including 418 who intend to vote in the Republican primary, found Rubio at 36% and Vance at 20% on an open question, with DeSantis, Donald Trump and Thomas Massie at about 7% each; given a list of names, 44% chose Rubio, 24% Vance, 9% DeSantis and 6% Donald Trump Jr. ({USAT2}). Two more polls followed. In the Harvard CAPS/Harris poll of 20–23 November, Vance led among Republicans with 37%, ahead of Rubio (28%, up seven points since October) and Donald Trump Jr. (17%) ({HH}). In an online Prolific survey of 30 November–1 December, with 446 respondents who intend to vote in the Republican primary, Rubio had 28% and Vance 27% as first choice, with DeSantis and Trump Jr. at 11% each; asked to choose between the two, 42% picked Vance and 36% Rubio, a gap that Prolific itself treats as not statistically significant ({NW2}).</p>
<p>Four more polls came out in the week to 14 December, and they disagree widely. The NBC News Decision Desk poll powered by SurveyMonkey, with 3,465 Republican voters interviewed between 16 November and 7 December, has Vance and Rubio tied at 32%, with DeSantis at 16% ({USAT3}); in another version of the same poll, with 36% undecided, PollCheck lists Rubio at 23% and Vance at 20%. The {YALE} of 10–24 November finds Rubio at 28%, Vance at 26% and DeSantis at 15%. The {MI}, a conservative think tank, surveyed voters on 19–23 November and has Rubio at 42% among Republicans and Republican-leaning independents, with Vance and DeSantis at 17% each; in July its survey had Vance at 37% and Rubio at 20%, but the authors warn that the two surveys used different samples and methods. A Zogby poll of 1–2 December, with 401 likely Republican primary voters, shows the opposite: Vance 45%, Rubio 21%, DeSantis 6% (figures via PollCheck). A Reuters/Ipsos poll of 2–7 December asked something else, whether each figure would make a great president: 38% of Republicans said so of Rubio, 35% of Vance and 30% of DeSantis ({REU}).</p>
<p>New Hampshire, traditionally the first state to hold a Republican primary, is where Rubio’s rise shows most.</p>
{c2}
<p>One national poll pointed the same way: {EM} found the two essentially tied in May. No poll of New Hampshire alone has been found since October. In the four-state OnMessage poll, which interviewed about 250 Republicans in each state, Rubio led in New Hampshire by 44% to 25%, according to {VIN}; a sample that small has a much wider margin of error than the full poll, and the survey was commissioned by an advocacy group. PollCheck does count it: its New Hampshire average of five polls has Rubio at 38.9% and Vance at 37.4% (15 December).</p>
<h2>What will decide it</h2>
<ul>
<li><b>Trump’s blessing.</b> Trump has praised both Vance and Rubio and called a joint Vance–Rubio ticket “unstoppable”, without saying who should lead it. {FOX} has also reported, citing a source, that he told donors the party needed to elect Vance. A formal endorsement was widely expected only after the midterms. Asked about it on CBS’s <i>60 Minutes</i>, aired on 8 November, Trump said “Probably, not necessarily”, spoke of a “tremendous bench” and said “I may or may not get involved”, according to Newsweek. At a White House briefing on 20 November, with Vance and Rubio beside him, he again declined to say which would make the better president and joked that his chief of staff, Stephen Miller, “was better than these two guys”, according to {AP}. The next day, in an interview with {FOX2}, he said “the two of them are doing fantastically”. As of 8 December he had endorsed nobody, {REU} reported; in an interview with the agency on 19 November he had said that “it’s very early”.</li>
<li><b>Whether Vance runs, and whether Rubio steps aside.</b> Vance has said he would discuss 2028 with his family and with Trump after the midterms; AP reported on 6 December that his advisers expect him to run. According to The Wall Street Journal, as reported by NJ.com on 9 November, he has told associates he has not decided, and some people close to him doubt that a Republican can win in 2028. Axios reported on 15 November that he will not make a final decision until after the new year. Fox News reported that his post-election comment linking the party’s losses to the war with Iran drew criticism from some Republicans; asked about it on 20 November, Trump called the statement “fine” and “accurate”, according to AP. On 19 November, Newsweek quoted Vance as saying: “So I haven’t made a decision. We’ll figure it out sometime next year.” He repeated the point in an interview on Fox News reported on 10 December: “In the new year, as I said before, I will sit down, we will think about it seriously” ({TT}). Rubio has said he would back Vance if the vice president runs, and has repeated that he will not discuss 2028 “in any form or fashion”. In late November, {FOX3} reported growing interest in Rubio among House Republicans, and a profile in The Atlantic, summarised by the {DB}, described Vance’s lead as “a shaky one”. In December {ABC} reported, citing unnamed sources, that his schedule leaves room for an early departure to launch a campaign, which the State Department dismissed as speculation; at a press conference on 9 December Rubio said “I’m not talking about 2028”. Vance, for his part, now says Rubio does not need his blessing to run. If Rubio keeps to his pledge, the rivalry is a question of who goes first; if he does not, it becomes a head-to-head primary.</li>
<li><b>Closeness to Trump: asset or liability?</b> Before the vote, analysts already warned that heavy losses could make primary voters look for someone with more distance from the president. That is exactly the lane DeSantis has started to claim. He told The New York Times in November that he had not made a decision about 2028.</li>
<li><b>Money and machinery.</b> As finance chair of the Republican National Committee, Vance sits at the centre of the party’s donor network, an advantage no rival can match quickly.</li>
</ul>
<h2>Bottom line</h2>
<p>Vance remains the markets’ favourite, but by a far smaller margin than before. A year ago, markets treated him as close to a one-in-two bet. Today {K} prices him at about one in three, 6 points ahead of Rubio, and the average of national polls has the two almost level, with some surveys putting Rubio in front and others Vance. The Republican race to succeed Trump has gone from a coronation to a contest, and the next few months of decisions, by Vance, by Rubio and above all by Trump, will settle its shape.</p>
''',
 src='Sources',
 credit='Researched and written with the help of Claude (Anthropic), based on the public sources listed above, and checked by me. Figures as of 15 December 2026 (market prices: 14 December); last updated 15 December 2026. <a href="/#contact">Corrections welcome</a>.',
 foot='Library · 5 November 2026')

C['it'] = dict(
 weekly='Questo articolo sarà aggiornato ogni settimana con nuovi dati e gli sviluppi più rilevanti. Ultimo aggiornamento: 15 dicembre 2026.',
 eyebrow='Library · Dati · 5 novembre 2026',
 h1='Dopo il voto di metà mandato, la corsa alla successione di Trump si è improvvisamente aperta', h1s='Vance contro Rubio, e uno sfidante dell’ultima ora: cosa dicono i mercati e i sondaggi',
 dek='Due giorni dopo che i democratici hanno ottenuto il controllo di entrambe le camere del Congresso, le scommesse sulla nomination repubblicana del 2028 si sono mosse in fretta. JD Vance resta il favorito, ma il suo vantaggio si è ridotto di molto, e Ron DeSantis, dato per spacciato per gran parte dell’anno, è tornato in partita.',
 stamp=['Circa 10 minuti di lettura', 'Dati al 15 dicembre 2026', 'Una fonte per ogni dato'],
 orgkey='Link nel testo: <span class="k k-news">organi d’informazione</span><span class="k k-poll">istituti di sondaggio e ricerca</span><span class="k k-fc">modelli di previsione e mercati</span>',
 alt='Illustrazione nello stile di un manifesto di wrestling: VANCE contro RUBIO sotto una cintura da campione con la scritta 2028. Quote su Kalshi al 14 dicembre: Vance 32%, Rubio 26%. Sondaggi nazionali, media al 15 dicembre: Vance 30,1%, Rubio 29,6%. New Hampshire, sondaggio del Saint Anselm College di ottobre: 38% ciascuno. Lo sfidante: Ron DeSantis, da circa il 5% prima del voto al 16% su Kalshi.',
 cap=f'La sfida in sintesi. Libera da condividere. Quote: {K}, 14 dicembre 2026; sondaggi: {PC} e {SA}.',
 d1='7 dic 2026', d2='14 dic 2026', d2l='14 dic 2026, ultimo dato',
 c1t='Rubio torna a salire: sui mercati il vantaggio di Vance scende a 6 punti', c1s='Kalshi: probabilità implicita di ottenere la nomination repubblicana del 2028',
 c1c=f'Distacco tra Vance e Rubio: 27 punti al 4 ottobre, 8 al 4 novembre, 13 al 9 novembre, 20 al 16 novembre, 6 al 23 novembre, 11 al 30 novembre e al 7 dicembre, 6 al 14 dicembre. Fonte: prezzi di {K} tramite DeFi Rate e Tampa Free Press.',
 months=['feb', 'mar', 'giu', 'lug', 'ago', 'ott'],
 c2t='New Hampshire: Rubio ha raggiunto Vance', c2s='Sondaggi sulle primarie repubblicane in New Hampshire, 2026',
 c2c=f'Sondaggi tra probabili elettori o elettori registrati delle primarie repubblicane, realizzati dalla University of New Hampshire (UNH) e dal {SA}, tramite {PC}, dati al 15 dicembre 2026. Il grafico non include il sondaggio OnMessage di novembre, che nello stato ha raccolto solo circa 250 interviste (se ne parla più sotto).',
 body=lambda c1, c2: f'''
<h2>Le novità della settimana</h2>
<div class="callout"><b>Aggiornamento del 15 dicembre.</b> Questa settimana Rubio ha recuperato buona parte dello svantaggio. Su {K} è passato dal 21% del 7 dicembre al 26% del 14 dicembre, mentre Vance è rimasto al 32% e DeSantis al 16%. Su {PM} Vance era intorno al 34% (31% una settimana prima), Rubio al 26% (20%) e DeSantis poco sotto il 14% (16%) (DeFi Rate, 14 dicembre). La media nazionale dei sondaggi di {PC}, che è stato possibile ricontrollare per la prima volta da inizio novembre, vede ora i due praticamente appaiati: Vance al 30,1% e Rubio al 29,6%, contro il 39% e il 18% di fine ottobre. Un sondaggio NBC News diffuso il 13 dicembre li dà pari al 32% ({USAT3}). Non risultano nuovi sondaggi dedicati al solo New Hampshire.<br><br>Nessuno dei nomi di punta si è candidato, ma le manovre sono più evidenti. Il 10 dicembre {ABC} ha riferito, citando fonti anonime, che i programmi di Rubio per l’inizio del 2027 tengono conto della possibilità che lasci il Dipartimento di Stato nei primi mesi dell’anno per lanciare una campagna. Il responsabile della comunicazione del Dipartimento ha parlato di “speculazioni infondate da fonti anonime”, e Rubio dice di non avere “alcun piano” di andarsene. L’11 dicembre Vance ha detto al Wall Street Journal che per candidarsi “Marco non ha bisogno della mia benedizione” ({WT}). Il 14 dicembre DeSantis ha escluso di correre per il Senato nel 2030, lasciando aperta la questione del 2028 ({WE}).</div>
<h2>Come si misura una corsa in cui nessuno è ancora sceso in campo?</h2>
<p>Nessuno dei repubblicani di primo piano ha ancora annunciato formalmente la propria candidatura per il 2028. Tre strumenti offrono comunque una lettura utile:</p>
<ul>
<li><b>I mercati di previsione</b>, come {K} e {PM}, dove si comprano contratti che pagano se un candidato vince. Un prezzo di 34 centesimi significa che il mercato gli attribuisce circa il 34% di probabilità.</li>
<li><b>I sondaggi tra i probabili elettori delle primarie</b>, che misurano le preferenze di oggi. A questa distanza dal voto riflettono soprattutto la notorietà dei nomi.</li>
<li><b>I segnali che arrivano dal partito</b>: chi riceve la benedizione di Donald Trump, dove vanno i grandi finanziatori, chi decide davvero di candidarsi.</li>
</ul>
<p>Ognuno misura una cosa diversa. Letti insieme, mostrano una sfida che è cambiata.</p>
<h2>Cosa dicono i mercati</h2>
{c1}
<p>Lo scossone è arrivato nelle 24 ore successive ai risultati. Il giorno del voto DeSantis era ancora intorno al 5%; la sera dopo era vicino al 20%, mentre Vance scendeva dal 35% al 31%. Un mese prima, il 4 ottobre, Kalshi dava Vance al 45% e Rubio al 18%. Nei giorni seguenti i prezzi si sono in parte assestati: al 9 novembre Vance era tornato al 34%, Rubio era al 21% e DeSantis al 17%. Il 16 novembre Vance era al 37%, Rubio al 17% e DeSantis al 16%. Nella settimana successiva Rubio è salito: al 23 novembre Kalshi dava Vance al 31%, Rubio al 25% e DeSantis ancora al 16%, circa il triplo del suo valore prima del voto. Su {PM} il distacco era più ampio, con Vance intorno al 29%, Rubio al 19% e DeSantis al 16% (DeFi Rate, 23 novembre). La settimana dopo Rubio ha restituito parte del guadagno: al 30 novembre, e di nuovo al 7 dicembre, Kalshi dava Vance al 32%, Rubio al 21% e DeSantis al 16%. Poi è tornato a salire: al 14 dicembre su Kalshi Vance era sempre al 32%, Rubio al 26% e DeSantis al 16%, mentre su Polymarket Vance era intorno al 34%, Rubio al 26% e DeSantis poco sotto il 14% (DeFi Rate, 14 dicembre). Nessun altro nome arrivava al 5% su nessuno dei due mercati: seguivano John McEntee, al 3,1% su entrambi, e il commentatore Tucker Carlson, al 3% su Polymarket e al 2,8% su Kalshi.</p>
<p>In DeSantis gli investitori hanno premiato la distanza dall’amministrazione. Ha definito il risultato lo scenario peggiore per i repubblicani e, in un’intervista a SiriusXM, ha sostenuto che lo scontro con l’Iran sta facendo salire i prezzi del carburante e colpisce gli elettori della classe lavoratrice. Ha anche chiesto di vietare ai membri del Congresso di comprare e vendere azioni. In un’intervista al New York Times pubblicata il 20 novembre ha osservato che “i vicepresidenti tendono a essere derivativi” e che “molti, se sono furbi, aspetterebbero di vedere come si evolvono le cose”, senza nominare Vance. Dopo una sconfitta, un repubblicano disposto a criticare l’amministrazione appare al mercato come un punto di forza.</p>
<div class="callout">Una cautela: su questi mercati gli scambi sono pochi e i prezzi reagiscono ai titoli dei giornali. Un balzo di un giorno può svanire con la stessa rapidità.</div>
<h2>Cosa dicono gli elettori</h2>
<p>Anche i sondaggi si sono mossi nella stessa direzione. Prima del voto Vance era nettamente in testa a livello nazionale: la media {PC} di 11 sondaggi nazionali fino al 31 ottobre lo dava al 39%, davanti a Rubio (18%), Donald Trump Jr. (13%) e DeSantis (9%). Al 15 dicembre la stessa media, ora basata su 19 sondaggi degli ultimi 60 giorni, alcuni dei quali precedenti al voto, dava Vance al 30,1% e Rubio al 29,6%, con DeSantis all’11,2% e Trump Jr. all’8,3%. La media di RealClearPolling, con i sondaggi fino al 1° novembre, dava Vance al 38%, Rubio al 26% e DeSantis all’8%. L’ultimo sondaggio nazionale prima del voto, di AtlasIntel (31 ottobre–1° novembre), metteva invece Rubio in testa, 46% a 33%; gli altri sondaggi nazionali raccolti da RealClearPolling da fine agosto danno Vance avanti di 12-22 punti (RealClearPolling, verificato il 10 novembre). Con l’aggiunta dei sondaggi successivi al voto, la media di RealClearPolitics vedeva Rubio di poco avanti, 35,4% contro il 34% di Vance, con DeSantis al 10,2%, secondo Townhall (20 novembre).</p>
<p>I sondaggi successivi al voto vanno in direzioni diverse. In quello Economist/{YG} del 9-11 novembre, che chiedeva ai probabili elettori delle primarie repubblicane di indicare liberamente per chi avrebbero votato, il 40% ha fatto il nome di Vance, il 33% quello di Rubio, il 14% DeSantis e il 9% Donald Trump. Un sondaggio di Echelon Insights del 12-16 novembre dà Vance al 40%, Rubio al 26% e DeSantis al 12% ({NW}). Altre rilevazioni mettono invece Rubio in testa. Un’indagine di Cygnal su 3.000 elettori delle elezioni di metà mandato, condotta il 4-5 novembre e riportata da {USAT}, dà invece Rubio avanti di oltre tre punti su Vance, con DeSantis staccato al terzo posto; RealClearPolling riporta il risultato come 34%, 31% e 14%. Il sondaggio {EM2} del 14-16 novembre, su 1.000 elettori registrati, di cui 418 intenzionati a votare alle primarie repubblicane, trova Rubio al 36% e Vance al 20% con una domanda aperta, con DeSantis, Donald Trump e Thomas Massie intorno al 7% ciascuno; davanti a un elenco di nomi, il 44% sceglie Rubio, il 24% Vance, il 9% DeSantis e il 6% Donald Trump Jr. ({USAT2}). Sono poi arrivati altri due sondaggi. In quello Harvard CAPS/Harris del 20-23 novembre Vance è in testa tra i repubblicani con il 37%, davanti a Rubio (28%, sette punti in più rispetto a ottobre) e a Donald Trump Jr. (17%) ({HH}). Nel sondaggio online di Prolific del 30 novembre–1° dicembre, con 446 intervistati intenzionati a votare alle primarie repubblicane, come prima scelta Rubio ha il 28% e Vance il 27%, con DeSantis e Trump Jr. all’11% ciascuno; dovendo scegliere tra i due, il 42% indica Vance e il 36% Rubio, una differenza che la stessa Prolific considera non statisticamente significativa ({NW2}).</p>
<p>Nella settimana fino al 14 dicembre sono usciti altri quattro sondaggi, molto distanti tra loro. Quello di NBC News Decision Desk con SurveyMonkey, su 3.465 elettori repubblicani intervistati tra il 16 novembre e il 7 dicembre, dà Vance e Rubio pari al 32%, con DeSantis al 16% ({USAT3}); in un’altra versione dello stesso sondaggio, con il 36% di indecisi, PollCheck riporta Rubio al 23% e Vance al 20%. Lo {YALE} del 10-24 novembre trova Rubio al 28%, Vance al 26% e DeSantis al 15%. Il {MI}, un centro studi conservatore, ha condotto la sua indagine il 19-23 novembre: tra i repubblicani e gli indipendenti di area repubblicana Rubio è al 42%, Vance e DeSantis al 17% ciascuno. A luglio dava Vance al 37% e Rubio al 20%, ma gli autori avvertono che campioni e metodi delle due indagini erano diversi. Un sondaggio Zogby del 1°-2 dicembre, con 401 probabili elettori delle primarie repubblicane, dice il contrario: Vance 45%, Rubio 21%, DeSantis 6% (dati tramite PollCheck). Un sondaggio Reuters/Ipsos del 2-7 dicembre poneva una domanda diversa, cioè se ciascuno di loro sarebbe un grande presidente: lo pensa di Rubio il 38% dei repubblicani, di Vance il 35% e di DeSantis il 30% ({REU}).</p>
<p>È in New Hampshire, tradizionalmente il primo stato a tenere le primarie repubblicane, che la rimonta di Rubio si vede di più.</p>
{c2}
<p>Anche un sondaggio nazionale andava nella stessa direzione: a maggio {EM} aveva trovato i due praticamente alla pari. Da ottobre non risultano sondaggi dedicati al solo New Hampshire. Nel sondaggio OnMessage sui quattro stati, con circa 250 repubblicani intervistati in ciascuno, in New Hampshire Rubio è avanti 44% a 25%, secondo {VIN}; con un campione così ridotto il margine d’errore è molto più ampio di quello del sondaggio complessivo, e l’indagine è stata commissionata da un gruppo di pressione. PollCheck però lo conteggia: la sua media di cinque sondaggi in New Hampshire dà Rubio al 38,9% e Vance al 37,4% (15 dicembre).</p>
<h2>Cosa deciderà la corsa</h2>
<ul>
<li><b>La benedizione di Trump.</b> Trump ha elogiato sia Vance sia Rubio e ha definito “inarrestabile” un ticket Vance–Rubio, senza dire chi dei due dovrebbe guidarlo. {FOX} ha anche riferito, citando una fonte, che avrebbe detto ai finanziatori che il partito deve eleggere Vance. Un appoggio formale era atteso solo dopo il voto di metà mandato. Interpellato a <i>60 Minutes</i> della CBS, in onda l’8 novembre, Trump ha risposto “Probabilmente, non necessariamente”, ha parlato di una “panchina formidabile” e ha detto “Potrei intervenire o no”, riferisce Newsweek. Al briefing del 20 novembre alla Casa Bianca, con Vance e Rubio al suo fianco, ha di nuovo evitato di dire quale dei due sarebbe un presidente migliore e ha scherzato sul fatto che il suo capo di gabinetto, Stephen Miller, “era meglio di questi due”, riferisce {AP}. Il giorno dopo, in un’intervista a {FOX2}, ha detto che “stanno andando entrambi alla grande”. All’8 dicembre non aveva ancora dato il suo appoggio a nessuno, riferisce {REU}; il 19 novembre, in un’intervista all’agenzia, aveva detto che “è molto presto”.</li>
<li><b>Se Vance si candida, e se Rubio si fa da parte.</b> Vance ha detto che dopo il voto avrebbe discusso del 2028 con la sua famiglia e con Trump; il 6 dicembre AP ha riferito che i suoi consiglieri si aspettano che si candidi. Secondo il Wall Street Journal, ripreso da NJ.com il 9 novembre, ai suoi collaboratori ha detto di non aver ancora deciso, e alcune persone a lui vicine dubitano che un repubblicano possa vincere nel 2028. Il 15 novembre Axios ha riferito che non prenderà una decisione definitiva prima del nuovo anno. Secondo Fox News, il suo commento del dopo-voto, che legava le sconfitte del partito alla guerra con l’Iran, è stato criticato da alcuni repubblicani; interpellato il 20 novembre, Trump ha detto che quella dichiarazione “va bene” ed è “corretta”, secondo AP. Il 19 novembre Newsweek lo ha citato così: “Non ho ancora deciso. Ci penseremo in qualche momento l’anno prossimo”. Lo ha ribadito in un’intervista a Fox News riportata il 10 dicembre: “Nel nuovo anno, come ho già detto, mi siederò e ci penseremo seriamente” ({TT}). Rubio ha detto che sosterrebbe Vance se il vicepresidente si candidasse, e ha ripetuto che non parlerà del 2028 “in nessuna forma”. A fine novembre {FOX3} ha raccontato il crescente interesse per Rubio tra i deputati repubblicani, e un ritratto pubblicato da The Atlantic, ripreso dal {DB}, ha definito “fragile” il vantaggio di Vance. A dicembre {ABC} ha riferito, citando fonti anonime, che la sua agenda lascia spazio a un’uscita anticipata per lanciare una campagna, ipotesi liquidata dal Dipartimento di Stato come speculazione; in conferenza stampa, il 9 dicembre, Rubio ha detto: “Non parlo del 2028”. Vance, dal canto suo, dice ora che Rubio non ha bisogno della sua benedizione per candidarsi. Se Rubio mantiene l’impegno, la rivalità tra i due è una questione di chi parte per primo; se non lo mantiene, diventa uno scontro diretto alle primarie.</li>
<li><b>La vicinanza a Trump: risorsa o zavorra?</b> Già prima del voto alcuni analisti avvertivano che una sconfitta pesante avrebbe potuto spingere gli elettori delle primarie verso qualcuno più distante dal presidente. È proprio lo spazio che DeSantis ha cominciato a occupare. A novembre ha detto al New York Times di non aver ancora deciso sul 2028.</li>
<li><b>Soldi e organizzazione.</b> Come responsabile finanziario del Comitato nazionale repubblicano, Vance è al centro della rete dei finanziatori del partito, un vantaggio che nessun rivale può colmare in fretta.</li>
</ul>
<h2>In sintesi</h2>
<p>Vance resta il favorito dei mercati, ma con un margine molto più stretto di un tempo. Un anno fa i mercati gli davano quasi una possibilità su due. Oggi {K} gliene dà circa una su tre, 6 punti più di Rubio, e nella media dei sondaggi nazionali i due sono quasi alla pari: alcune rilevazioni mettono in testa Rubio, altre Vance. La corsa per succedere a Trump è passata da un’incoronazione a una vera sfida, e le decisioni dei prossimi mesi, di Vance, di Rubio e soprattutto di Trump, ne definiranno la forma.</p>
''',
 src='Fonti',
 credit='Ricerca e testo realizzati con l’aiuto di Claude (Anthropic), sulla base delle fonti pubbliche elencate sopra, e verificati da me. Dati aggiornati al 15 dicembre 2026 (prezzi dei mercati: 14 dicembre); ultimo aggiornamento 15 dicembre 2026. <a href="/#contact">Correzioni benvenute</a>.',
 foot='Library · 5 novembre 2026')

C['ro'] = dict(
 weekly='Articolul va fi actualizat în fiecare săptămână cu cifre noi și informațiile relevante. Ultima actualizare: 15 decembrie 2026.',
 eyebrow='Library · Date · 5 noiembrie 2026',
 h1='După alegerile de la jumătatea mandatului, cursa pentru succesiunea lui Trump s-a deschis brusc', h1s='Vance contra Rubio și un rival de ultim moment: ce spun piețele și sondajele',
 dek='La două zile după ce democrații au câștigat controlul ambelor camere ale Congresului, pariurile pe candidatura republicană pentru 2028 s-au mișcat rapid. JD Vance rămâne favoritul, dar avansul lui s-a redus puternic, iar Ron DeSantis, considerat ieșit din joc aproape tot anul, a revenit în discuție.',
 stamp=['Circa 10 minute de citit', 'Date la 15 decembrie 2026', 'Cifre din surse de încredere'],
 orgkey='Linkuri în text: <span class="k k-news">organizații de presă</span><span class="k k-poll">institute de sondare și cercetare</span><span class="k k-fc">prognoze și piețe de pariuri</span>',
 alt='Ilustrație în stilul unui afiș de wrestling: VANCE contra RUBIO sub o centură de campion cu inscripția 2028. Cote pe Kalshi la 14 decembrie: Vance 32%, Rubio 26%. Sondaje naționale, media la 15 decembrie: Vance 30,1%, Rubio 29,6%. New Hampshire, sondajul Saint Anselm College din octombrie: câte 38%. Intră în ring: Ron DeSantis, de la circa 5% înainte de vot la 16% pe Kalshi.',
 cap=f'Confruntarea pe scurt. Se poate distribui liber. Cote: {K}, 14 decembrie 2026; sondaje: {PC} și {SA}.',
 d1='7 dec. 2026', d2='14 dec. 2026', d2l='14 dec. 2026, cea mai recentă cotă',
 c1t='Rubio urcă din nou: avansul lui Vance pe piețe a scăzut la 6 puncte', c1s='Kalshi: șansa implicită de a obține candidatura republicană pentru 2028',
 c1c=f'Diferența dintre Vance și Rubio: 27 de puncte la 4 octombrie, 8 la 4 noiembrie, 13 la 9 noiembrie, 20 la 16 noiembrie, 6 la 23 noiembrie, 11 la 30 noiembrie și la 7 decembrie, 6 la 14 decembrie. Sursa: prețurile {K}, prin DeFi Rate și Tampa Free Press.',
 months=['feb.', 'mar.', 'iun.', 'iul.', 'aug.', 'oct.'],
 c2t='New Hampshire: Rubio l-a ajuns din urmă pe Vance', c2s='Sondaje pentru primarele republicane din New Hampshire, 2026',
 c2c=f'Sondaje printre probabilii votanți sau alegătorii înregistrați la primarele republicane, realizate de University of New Hampshire (UNH) și {SA}, prin {PC}, date la 15 decembrie 2026. Graficul nu include sondajul OnMessage din noiembrie, cu numai circa 250 de respondenți în acest stat (detalii mai jos, în text).',
 body=lambda c1, c2: f'''
<h2>Ce s-a schimbat săptămâna aceasta</h2>
<div class="callout"><b>Actualizare din 15 decembrie.</b> Rubio a recuperat săptămâna aceasta o bună parte din distanță. Pe {K}, a urcat de la 21% pe 7 decembrie la 26% pe 14 decembrie, în timp ce Vance a rămas la 32%, iar DeSantis la 16%. Pe {PM}, Vance era în jur de 34% (31% cu o săptămână înainte), Rubio la 26% (20%) și DeSantis puțin sub 14% (16%) (DeFi Rate, 14 decembrie). Media națională a sondajelor calculată de {PC}, care a putut fi verificată din nou pentru prima dată de la începutul lui noiembrie, îi arată acum pe cei doi practic la egalitate: Vance 30,1%, Rubio 29,6%, față de 39% și 18% la sfârșitul lui octombrie. Un sondaj NBC News publicat pe 13 decembrie îi dă la egalitate, cu câte 32% ({USAT3}). Nu am găsit niciun sondaj nou dedicat doar statului New Hampshire.<br><br>Niciunul dintre numele importante nu și-a anunțat candidatura, dar pregătirile sunt mai vizibile. {ABC} a relatat pe 10 decembrie, citând surse anonime, că planurile lui Rubio pentru începutul lui 2027 țin cont de posibilitatea ca el să plece de la Departamentul de Stat în primele luni ale anului, pentru a-și lansa campania. Responsabilul cu comunicarea publică al Departamentului a vorbit despre „speculații nefondate din surse anonime”, iar Rubio spune că „nu are niciun plan” să plece. Pe 11 decembrie, Vance a declarat pentru The Wall Street Journal că „Marco nu are nevoie de binecuvântarea mea” ca să candideze ({WT}). Pe 14 decembrie, DeSantis a exclus o candidatură la Senat în 2030 și a lăsat deschisă întrebarea despre 2028 ({WE}).</div>
<h2>Cum măsori o cursă în care nu a intrat încă nimeni?</h2>
<p>Niciunul dintre republicanii importanți nu și-a anunțat oficial candidatura pentru 2028. Trei instrumente oferă totuși o imagine utilă:</p>
<ul>
<li><b>Piețele de predicții</b>, precum {K} și {PM}, unde se cumpără contracte care plătesc dacă un candidat câștigă. Un preț de 34 de cenți înseamnă că piața îi dă candidatului circa 34% șanse.</li>
<li><b>Sondajele printre probabilii votanți din primare</b>, care măsoară preferințele de azi. La această distanță de vot, ele arată mai ales cât de cunoscute sunt numele.</li>
<li><b>Semnalele din partid</b>: pe cine sprijină Donald Trump, încotro se îndreaptă marii finanțatori, cine decide efectiv să candideze.</li>
</ul>
<p>Fiecare măsoară altceva. Citite împreună, arată o competiție care s-a schimbat.</p>
<h2>Ce spun piețele</h2>
{c1}
<p>Saltul s-a produs în 24 de ore de la rezultate. În ziua votului, DeSantis era încă în jur de 5%; a doua zi seara ajunsese aproape de 20%, iar Vance cobora de la 35% la 31%. Cu o lună înainte, la 4 octombrie, Kalshi îl dădea pe Vance la 45% și pe Rubio la 18%. În zilele următoare prețurile s-au mai așezat: la 9 noiembrie Vance revenise la 34%, Rubio era la 21%, iar DeSantis la 17%. Pe 16 noiembrie, Vance era la 37%, Rubio la 17%, iar DeSantis la 16%. În săptămâna următoare Rubio a urcat: pe 23 noiembrie Kalshi îl dădea pe Vance la 31%, pe Rubio la 25% și pe DeSantis tot la 16%, de circa trei ori peste nivelul de dinainte de vot. Pe {PM} diferența era mai mare: Vance în jur de 29%, Rubio la 19%, DeSantis la 16% (DeFi Rate, 23 noiembrie). În săptămâna care a urmat, Rubio a cedat o parte din câștig: pe 30 noiembrie și din nou pe 7 decembrie, Kalshi îl dădea pe Vance la 32%, pe Rubio la 21% și pe DeSantis la 16%. Apoi a urcat iar: pe 14 decembrie, pe Kalshi, Vance era tot la 32%, Rubio la 26% și DeSantis la 16%, iar pe Polymarket Vance era în jur de 34%, Rubio la 26% și DeSantis puțin sub 14% (DeFi Rate, 14 decembrie). Niciun alt nume nu ajungea la 5% pe vreuna dintre piețe; urmau John McEntee, cu 3,1% pe ambele, și comentatorul Tucker Carlson, cu 3% pe Polymarket și 2,8% pe Kalshi.</p>
<p>La DeSantis, investitorii au răsplătit distanța față de administrație. El a numit rezultatul cel mai rău scenariu pentru republicani și, într-un interviu la SiriusXM, a susținut că confruntarea cu Iranul scumpește carburanții și îi lovește pe alegătorii din clasa muncitoare. A cerut și interzicerea tranzacțiilor cu acțiuni pentru membrii Congresului. Într-un interviu pentru The New York Times publicat pe 20 noiembrie, a spus că „vicepreședinții tind să fie derivativi” și că „mulți, dacă sunt deștepți, ar aștepta să vadă cum evoluează lucrurile”, fără să-l numească pe Vance. După o înfrângere, un republican dispus să critice administrația pare pentru piață un atu.</p>
<div class="callout">O precauție: pe aceste piețe se tranzacționează puțin, iar prețurile reacționează la titlurile din presă. Un salt de o zi poate dispărea la fel de repede.</div>
<h2>Ce spun alegătorii</h2>
<p>Și sondajele s-au mișcat în aceeași direcție. Înainte de vot, Vance conducea detașat la nivel național: media {PC} a 11 sondaje naționale până la 31 octombrie îl plasa la 39%, înaintea lui Rubio (18%), Donald Trump Jr. (13%) și DeSantis (9%). Pe 15 decembrie, aceeași medie, bazată acum pe 19 sondaje din ultimele 60 de zile, unele dintre ele făcute înainte de vot, îl dădea pe Vance la 30,1% și pe Rubio la 29,6%, cu DeSantis la 11,2% și Trump Jr. la 8,3%. Media RealClearPolling, cu sondajele până la 1 noiembrie, îl dădea pe Vance la 38%, pe Rubio la 26% și pe DeSantis la 8%. Ultimul sondaj național dinainte de vot, realizat de AtlasIntel (31 octombrie–1 noiembrie), îl plasa însă pe Rubio în frunte, cu 46% față de 33%; celelalte sondaje naționale din lista RealClearPolling de la sfârșitul lui august încoace îl arată pe Vance în avans cu 12–22 de puncte (RealClearPolling, verificat pe 10 noiembrie). După adăugarea sondajelor de după vot, media RealClearPolitics îl arăta pe Rubio ușor în față, cu 35,4% față de 34% pentru Vance, iar pe DeSantis la 10,2%, potrivit Townhall (20 noiembrie).</p>
<p>Sondajele de după vot arată în direcții diferite. În sondajul Economist/{YG} din 9–11 noiembrie, care i-a lăsat pe probabilii votanți din primarele republicane să spună liber pe cine ar vota, 40% l-au numit pe Vance, 33% pe Rubio, 14% pe DeSantis și 9% pe Donald Trump. Un sondaj Echelon Insights din 12–16 noiembrie îl dă pe Vance la 40%, pe Rubio la 26% și pe DeSantis la 12% ({NW}). Alte sondaje îl pun însă pe Rubio în frunte. Un sondaj Cygnal pe 3.000 de alegători de la jumătatea mandatului, realizat pe 4–5 noiembrie și relatat de {USAT}, îl plasează în schimb pe Rubio cu peste trei puncte înaintea lui Vance, cu DeSantis pe un îndepărtat loc trei; RealClearPolling consemnează rezultatul ca 34%, 31% și 14%. Sondajul {EM2} din 14–16 noiembrie, pe 1.000 de alegători înregistrați, dintre care 418 intenționează să voteze în primarele republicane, îl găsește pe Rubio la 36% și pe Vance la 20% la o întrebare deschisă, cu DeSantis, Donald Trump și Thomas Massie la circa 7% fiecare; când primesc o listă de nume, 44% îl aleg pe Rubio, 24% pe Vance, 9% pe DeSantis și 6% pe Donald Trump Jr. ({USAT2}). Au urmat alte două sondaje. În cel Harvard CAPS/Harris din 20–23 noiembrie, Vance conduce printre republicani cu 37%, înaintea lui Rubio (28%, cu șapte puncte mai mult decât în octombrie) și a lui Donald Trump Jr. (17%) ({HH}). În sondajul online Prolific din 30 noiembrie–1 decembrie, cu 446 de respondenți care intenționează să voteze în primarele republicane, Rubio are 28% și Vance 27% ca primă opțiune, cu DeSantis și Trump Jr. la câte 11%; puși să aleagă între cei doi, 42% îl preferă pe Vance și 36% pe Rubio, o diferență pe care Prolific însuși nu o consideră semnificativă statistic ({NW2}).</p>
<p>În săptămâna încheiată pe 14 decembrie au apărut alte patru sondaje, cu rezultate foarte diferite. Cel realizat de NBC News Decision Desk cu SurveyMonkey, pe 3.465 de alegători republicani intervievați între 16 noiembrie și 7 decembrie, îi dă pe Vance și Rubio la egalitate, cu câte 32%, iar pe DeSantis la 16% ({USAT3}); într-o altă variantă a aceluiași sondaj, cu 36% indeciși, PollCheck îl consemnează pe Rubio la 23% și pe Vance la 20%. {YALE}, realizat pe 10–24 noiembrie, îl găsește pe Rubio la 28%, pe Vance la 26% și pe DeSantis la 15%. Sondajul realizat pe 19–23 noiembrie de {MI}, un think tank conservator, îl dă pe Rubio la 42% printre republicani și independenții apropiați de ei, iar pe Vance și DeSantis la câte 17%. În iulie, Vance avea 37% și Rubio 20%, dar autorii avertizează că cele două studii au folosit eșantioane și metode diferite. Un sondaj Zogby din 1–2 decembrie, cu 401 probabili votanți în primarele republicane, arată contrariul: Vance 45%, Rubio 21%, DeSantis 6% (cifre preluate de la PollCheck). Un sondaj Reuters/Ipsos din 2–7 decembrie a pus o altă întrebare, și anume dacă fiecare dintre ei ar fi un mare președinte: 38% dintre republicani cred asta despre Rubio, 35% despre Vance și 30% despre DeSantis ({REU}).</p>
<p>În New Hampshire, statul care ține de obicei primele primare republicane, ascensiunea lui Rubio se vede cel mai bine.</p>
{c2}
<p>Și un sondaj național arăta în aceeași direcție: în mai, {EM} îi găsea pe cei doi practic la egalitate. Din octombrie nu am mai găsit niciun sondaj dedicat doar statului New Hampshire. În sondajul OnMessage din cele patru state, cu circa 250 de republicani intervievați în fiecare, Rubio conduce în New Hampshire cu 44% la 25%, potrivit {VIN}; un eșantion atât de mic are o marjă de eroare mult mai mare decât sondajul în ansamblu, iar studiul a fost comandat de o organizație de advocacy. PollCheck îl ia totuși în calcul: media sa pentru New Hampshire, din cinci sondaje, îl dă pe Rubio la 38,9% și pe Vance la 37,4% (15 decembrie).</p>
<h2>Ce va decide cursa</h2>
<ul>
<li><b>Sprijinul lui Trump.</b> Trump i-a lăudat atât pe Vance, cât și pe Rubio și a numit un tandem Vance–Rubio „de neoprit”, fără să spună cine ar trebui să fie în frunte. {FOX} a relatat și că, potrivit unei surse, le-ar fi spus finanțatorilor că partidul trebuie să-l aleagă pe Vance. Un sprijin oficial era așteptat abia după alegeri. Întrebat despre asta la <i>60 Minutes</i> (CBS), emisiune difuzată pe 8 noiembrie, Trump a răspuns „Probabil, nu neapărat”, a vorbit despre o „rezervă extraordinară” de nume și a spus „S-ar putea să mă implic sau nu”, potrivit Newsweek. La briefingul de la Casa Albă din 20 noiembrie, cu Vance și Rubio alături, a evitat din nou să spună care dintre ei ar fi un președinte mai bun și a glumit că șeful său de cabinet, Stephen Miller, „a fost mai bun decât ăștia doi”, relatează {AP}. A doua zi, într-un interviu la {FOX2}, a spus că „amândoi se descurcă fantastic”. Până la 8 decembrie nu sprijinise pe nimeni, relatează {REU}; pe 19 noiembrie, într-un interviu pentru agenție, spusese că „e foarte devreme”.</li>
<li><b>Dacă Vance candidează și dacă Rubio se dă la o parte.</b> Vance a spus că va discuta despre 2028 cu familia și cu Trump după alegeri; pe 6 decembrie, AP relata că consilierii săi se așteaptă să candideze. Potrivit Wall Street Journal, citat de NJ.com pe 9 noiembrie, el le-a spus apropiaților că nu a decis încă, iar unii dintre cei din jurul lui se îndoiesc că un republican poate câștiga în 2028. Pe 15 noiembrie, Axios a relatat că nu va lua o decizie finală înainte de Anul Nou. Potrivit Fox News, comentariul lui de după alegeri, care lega înfrângerile partidului de războiul cu Iranul, a fost criticat de unii republicani; întrebat pe 20 noiembrie, Trump a spus că declarația a fost „în regulă” și „corectă”, potrivit AP. Pe 19 noiembrie, Newsweek l-a citat pe Vance spunând: „Nu am luat încă o decizie. Vom vedea cândva anul viitor.” A repetat ideea într-un interviu la Fox News, relatat pe 10 decembrie: „În noul an, cum am mai spus, mă voi așeza și ne vom gândi serios la asta” ({TT}). Rubio a spus că l-ar susține pe Vance dacă vicepreședintele candidează și a repetat că nu va discuta despre 2028 „sub nicio formă”. La sfârșitul lui noiembrie, {FOX3} scria despre interesul tot mai mare pentru Rubio printre republicanii din Camera Reprezentanților, iar un portret publicat de The Atlantic, rezumat de {DB}, descria avansul lui Vance drept „unul fragil”. În decembrie, {ABC} a relatat, citând surse anonime, că programul lui lasă loc unei plecări timpurii pentru lansarea unei campanii, ceea ce Departamentul de Stat a respins drept speculație; la o conferință de presă din 9 decembrie, Rubio a spus: „Nu vorbesc despre 2028”. La rândul lui, Vance spune acum că Rubio nu are nevoie de binecuvântarea lui ca să candideze. Dacă Rubio își respectă angajamentul, rivalitatea dintre ei e o chestiune de cine pornește primul; dacă nu, devine o confruntare directă în primare.</li>
<li><b>Apropierea de Trump: atu sau povară?</b> Încă dinainte de vot, unii analiști avertizau că o înfrângere grea i-ar putea face pe alegătorii din primare să caute pe cineva mai distanțat de președinte. Exact acest spațiu a început să-l ocupe DeSantis. În noiembrie, el a declarat pentru The New York Times că nu a luat încă o decizie privind 2028.</li>
<li><b>Bani și organizare.</b> Ca responsabil cu finanțele Comitetului Național Republican, Vance se află în centrul rețelei de finanțatori a partidului, un avantaj pe care niciun rival nu-l poate recupera repede.</li>
</ul>
<h2>Concluzia</h2>
<p>Vance rămâne favoritul piețelor, dar cu un avans mult mai mic decât înainte. Acum un an, piețele îi dădeau aproape o șansă din două. Azi {K} îi dă circa una din trei, cu 6 puncte peste Rubio, iar în media sondajelor naționale cei doi sunt aproape la egalitate: unele sondaje îl plasează în frunte pe Rubio, altele pe Vance. Cursa pentru succesiunea lui Trump a trecut de la o încoronare la o competiție adevărată, iar deciziile din lunile următoare, ale lui Vance, ale lui Rubio și mai ales ale lui Trump, îi vor da forma.</p>
''',
 src='Surse',
 credit='Documentat și scris cu ajutorul Claude (Anthropic), pe baza surselor publice de mai sus, și verificat de mine. Cifre valabile la 15 decembrie 2026 (prețurile de pe piețe: 14 decembrie); ultima actualizare: 15 decembrie 2026. <a href="/#contact">Corecturile sunt binevenite</a>.',
 foot='Library · 5 noiembrie 2026')

def pane(l):
    L = C[l]
    hidden = '' if l == 'en' else ' hidden'
    load = 'fetchpriority="high"' if l == 'en' else 'loading="lazy"'
    stamp = ''.join(f'<span>{s}</span>' for s in L['stamp'])
    hero = (f'<figure class="hero"><a href="hero-{l}.webp"><picture><source media="(max-width:600px)" srcset="hero-m-{l}.webp" width="1000" height="1250">'
            f'<img src="hero-{l}.webp" width="1600" height="800" alt="{L["alt"]}" {load}></picture></a><figcaption>{L["cap"]}</figcaption></figure>')
    return f'''<div class="pane" data-pane="{l}" lang="{l}"{hidden}>
<header class="head">
<span class="eyebrow">{L["eyebrow"]}</span>
<h1>{L["h1"]} <span>{L["h1s"]}</span></h1>
<p class="dek">{L["dek"]}</p>
<div class="stamp">{stamp}</div>
<div class="orgkey">{L["orgkey"]}</div>
<div class="updated">{L["weekly"]}</div>
</header>
{hero}
<article>{L["body"](chart_markets(l, L), chart_nh(l, L))}
<h2>{L["src"]}</h2>
{SOURCES}
<p class="credit">{L["credit"]}</p>
</article>
<footer>{L["foot"]}</footer>
</div>
'''

TITLE = 'After the midterms, the race to succeed Trump is suddenly open'
DESC = 'Vance vs Rubio, and a late challenger: what prediction markets and polls say about the 2028 Republican nomination after the 2026 midterms. A source for every figure. In English, Italian and Romanian.'
URL = f'https://alexgiboi.com/library/{SLUG}/'

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Ion-Alexandru Giboi">
<meta property="og:image" content="{URL}share-card.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Vance vs Rubio: the 2028 Republican nomination after the midterms, on alexgiboi.com">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/share.css">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500&family=IBM+Plex+Sans:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap">
<style>{base_css}{EXTRA_CSS}</style>
</head>
<body>
{nav}

<div class="wrap">
<div class="langbar">
  <div class="share" data-share></div>
  <div class="lang" role="group" aria-label="Limba / Lingua / Language">
    <button type="button" id="btn-ro" data-lang="ro" aria-pressed="false">RO</button>
    <button type="button" id="btn-it" data-lang="it" aria-pressed="false">IT</button>
    <button type="button" id="btn-en" data-lang="en" aria-pressed="true">EN</button>
  </div>
</div>
{pane("en")}{pane("it")}{pane("ro")}<div class="share share-end" data-share="end"></div>
</div>
{lang_script}
<script src="/assets/share.js" defer></script>
{analytics}
</body>
</html>
'''
open(f'{SITE}/library/{SLUG}/index.html', 'w', encoding='utf-8').write(html)
print('written', len(html))
