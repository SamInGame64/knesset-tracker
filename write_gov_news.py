"""RUN ONCE, kept for the record: the first batch of ministry news (data/gov_feed.json). New items go in content/news.json."""
import json,sys
J=lambda p:json.load(open(p));T=J('app/tracker.json');ID={m['n']:m['id'] for m in T['mks']};MID={k['id'] for k in J('app/gov.json')['min']}
# ---- news. Longer items come from reports that were read; short ones from headlines
S=lambda *a:[list(x) for x in a];F=[]
def st(d,h,b,why,mn,mk,tp,src):F.append(dict(d=d,k='Government',h=h,b=b,why=why,mk=mk,bill=None,com=None,vote=None,src=src,clip=False,tp=tp,mn=mn,g=1))
st('2026-12-30','Lapid calls Israel’s UAE ambassador home',["Yossi Shelley was told to return for consultations while the Foreign Ministry reviews the posting. Diplomatic sources described a “serious trust issue”.","Netanyahu appointed Shelley. Removing an ambassador needs a formal process through the Civil Service Commission."],"The UAE is one of Israel’s most important Arab partners, and it complained about Shelley in 2025.",['foreign'],[23594],['seats'],S(('Times of Israel','https://www.timesofisrael.com/israels-uae-envoy-faces-potential-ouster-as-lapid-calls-him-back-for-consultations/'),('JNS','https://www.jns.org/news/israel-news/lapid-recalls-israels-uae-envoy-weighs-his-future-in-post')))
st('2026-12-29','Forer starts work on a constitution and faster courts',["A working group with members from every coalition party and the public will propose how to complete Israel’s constitution. Its advice is due within 180 days.","A second team gets 90 days to find ways to shorten court cases, including penalties for deliberate delays."],"Israel has no full constitution, only a set of Basic Laws. Fights over who has the last word, judges or politicians, grow out of that gap.",['justice'],[30121],['courts'],S(('Times of Israel','https://www.timesofisrael.com/justice-minister-announces-working-group-to-complete-israels-constitution/'),('Israel National News','https://www.israelnationalnews.com/news/439852')))
st('2026-12-29','January’s bus fare rise is cancelled',["The transport and finance ministers agreed that fares will stay at 8 shekels. They were due to go up to 9 on 25 January.","Keren Terner also promised a new board for Israel Railways, then a professional chief executive."],"Delaying a rise can mean a bigger jump later.",['transport','finance'],[30924,30925],['money'],S(('Jerusalem Post','https://www.jpost.com/israel-news/politics-and-diplomacy/article-919714'),('Times of Israel','https://www.timesofisrael.com/liveblog_entry/ministers-scrap-planned-public-transportation-fare-hike/')))
st('2026-12-28','Finance minister wants one budget for two years',["Liran Avisar Ben-Horin will bring the cabinet a joint budget for 2027 and 2028, along with a package of economic reforms.","The coalition deal sets defense spending at 185 billion shekels a year, up from 143 billion in 2026. Treasury officials warn VAT could rise to 19%."],"If the budget isn’t passed by early May, the Knesset dissolves and there’s an election. Passing two years at once would remove that threat until 2029.",['finance','defense'],[30925],['money','gov'],S(('JNS','https://www.jns.org/news/israel-news/eisenkot-government-to-prepare-two-year-state-budget-with-major-reforms'),('Times of Israel','https://www.timesofisrael.com/promised-defense-spending-hike-hog-ties-treasury-tangling-up-plans-for-economic-revamp/'),('Ynetnews','https://www.ynetnews.com/business/article/ryb6wp1mxg')))
st('2026-12-28','Energy minister orders a rethink on gas',["Orit Farkash-Hacohen gave officials 45 days to update forecasts of how much gas and electricity Israel will need.","Demand from AI data centres could bring forward a shortage at home. Permits already granted, including the big Egypt deal, aren’t being reopened."],"The result could limit future exports.",['energy'],[30685],['money'],S(('Ynetnews','https://www.ynetnews.com/business/article/sjvlwd1m7l'),('Energy Connects','https://www.energyconnects.com/news/utilities/2026/december/israel-orders-gas-demand-review-that-could-curb-future-exports/')))
st('2026-12-27','Eleven ministers team up on the cost of living',["The cabinet approved a new committee chaired by Economy Minister Shaul Meridor. It includes the finance, agriculture, health, energy, housing and transport ministers."],"Prices were a major complaint about the last government, which set up a similar committee in 2023.",['economy'],[30959],['money'],S(('Times of Israel','https://www.timesofisrael.com/cabinet-agrees-to-set-up-ministerial-committee-to-lower-cost-of-living/'),('Jerusalem Post','https://www.jpost.com/business-and-innovation/banking-and-finance/article-919569')))
st('2026-12-20','Golan plans a crime committee for Arab communities',["Public Security Minister Yair Golan said a committee of ministers will tackle violent crime in Arab towns. A five-year plan with targets and a budget is to follow.","Golan also wants a law allowing advanced technology in investigations of crime groups."],"The Abraham Initiatives group counted 222 killings in Arab communities in 2026 by that date, down 10% on the year before.",['police'],[30743],[],S(('Times of Israel','https://www.timesofisrael.com/golan-says-he-will-establish-ministerial-committee-to-combat-crime-in-arab-community/')))
st('2026-12-20','Liberman gives Hamas three months to disarm',["The defense minister told officials of the Board of Peace that Israel will act if Hamas hasn’t given up its weapons in time. Hamas rejected the demand."],"Eisenkot has spoken of 18 months, so the two aren’t working to the same clock.",['defense'],[427],['security'],S(('Times of Israel','https://www.timesofisrael.com/liberman-to-board-of-peace-if-hamas-not-disarmed-in-3-months/')))
st('2026-12-16','Cuts to rebuilding near Gaza and in the north are cancelled',["Eisenkot, the finance minister and Settlement Minister Oshrat Gani Gonen agreed to drop 299 million shekels of planned cuts. That’s 158 million for the Gaza border area and 141 million for the north."],"The cuts were set at the end of the last government’s term. Local leaders had protested.",['settle','finance'],[30961,30836,30925],['money'],S(('Ynetnews','https://www.ynetnews.com/article/h1n9xrebmx'),('Times of Israel','https://www.timesofisrael.com/liveblog_entry/government-restores-88-million-in-funding-for-rehabilitation-of-north-gaza-border/')))
st('2026-12-15','Kariv scraps the state film awards ceremony',["The last culture minister, Miki Zohar, created it as a rival to Israel’s main film prizes, the Ophirs. This year’s prizes will still be paid."],None,['culture'],[30807,30058],['media'],S(('Times of Israel','https://www.timesofisrael.com/new-culture-minister-cancels-government-backed-film-awards-ceremony/')))
GS=J('data/gov_scan.json');bad=[];have={x['src'][0][1] for x in J('data/briefs.json')}|{x['h'] for x in J('data/briefs.json')}
for l in '''Golan|special crime cabinet|police|Yair Golan||Announces a special cabinet to fight organised crime
Golan|Court rejects second police appeal|police|Yair Golan|protest|Court rejects a second police appeal in the case over threats against Golan
Liberman|3,455 Settlement|defense|Avigdor Liberman|security|Says Israel approved 3,455 settlement homes in the government's first three weeks
Liberman|until April 16|defense|Avigdor Liberman|security|Sets 16 April as the deadline for Hamas to disarm
Ben-Horin|utter disgrace|finance|Liran Avisar Ben-Horin|gov|Knesset debate is halted after the finance minister doesn't turn up
Ben-Horin|Morocco and Israel agree|finance|Liran Avisar Ben-Horin||Agrees with Morocco to widen trade and technology ties
Terner|another international airport|transport|Keren Terner||Backs plans for a second big international airport
Terner|Replace Israel Railways Chairman|transport|Keren Terner|seats|Moves to replace the chair of Israel Railways
Terner|urgent meeting over attacks|transport|Keren Terner|protest|Calls an urgent meeting over attacks on Arab bus drivers
Terner|will vet foreign airlines|transport|Keren Terner|security|Puts the Civil Aviation Authority in charge of vetting foreign airlines
Lapid|Miami consul|foreign|Yair Lapid|seats|Tells the Miami consul not to help visiting MKs or their families without approval
Lapid|advance IMEC|foreign|Yair Lapid|money|Announces a vote on a ministers' committee for the India to Europe trade corridor
Kushnir2|FM Lapid meets|aliyah,foreign|Alex Kushnir||Meets Lapid to plan work against antisemitism|Yair Lapid
Kushnir|French Aliyah Jumps|aliyah|Alex Kushnir||Plans for a million immigrants as arrivals from France jump 41%
Kushnir|Completes Drill|aliyah|Alex Kushnir||Ministry finishes a drill for a wave of mass immigration
Kushnir2|takes helm of merged|aliyah|Alex Kushnir|seats|Takes over a ministry that now also covers Jews abroad
Farkash|Dayan plan on hold|energy|Orit Farkash-Hacohen|money|Puts the gas export committee's report on hold
Farkash|Greece and Israel energy|energy|Orit Farkash-Hacohen||Discusses an electricity link to Cyprus with Greece
Meridor|survive sanctions,|economy|Shaul Meridor|money|Warns that Israel's economy can't survive sanctions
Shapira|terror supporter' in Ramle|heritage|Shira Shapira|protest|Called a “terror supporter” to their face in Ramle
Shapira|Reuven Pinsky|heritage|Shira Shapira|seats|Reuven Pinsky is picked to run the ministry
Stern|Dairy Reform|agri|Elazar Stern|money|Dairy reform returns to the agenda
Stern|visited Haifa|agri|Elazar Stern||Visits Haifa for Christmas
Stern|resigns from Knesset|agri|Elazar Stern|seats|Gives up a Knesset seat to work full time as minister
Ginzburg|teen vaping|health|Eitan Ginzburg||Ministry launches a 2 million shekel campaign against teen vaping
Ginzburg|narrow the gap|health|Eitan Ginzburg||Promises to narrow health gaps between the centre and the rest of the country
Ben-Ari|declines 9%|tourism|Meirav Ben-Ari|money|Ministry says travel to Israel fell 9% in a hard year
Ben-Ari|bringing Mansour Abbas|tourism|Meirav Ben-Ari|arab|Backs bringing Mansour Abbas into the government|Mansour Abbas
Tibon|waste fire action plan|env|Noam Tibon||Knesset committee gives the government 30 days for a plan on waste fires
Tibon|Disposable Tableware|env|Noam Tibon|money|Wants to bring back the tax on disposable tableware
Tibon|drops plan to guard|env|Noam Tibon||Drops a plan to guard a prison with crocodiles
Lazimi|calls for United Arab List|labor|Naama Lazimi|arab|Calls for Ra'am to join the government
Lazimi|rising star rescue|labor|Naama Lazimi||Haaretz asks if Lazimi can rescue the welfare system
Lazimi|outside homes of Yashar MK|labor|Naama Lazimi|protest|Protesters gather outside Lazimi's home
Kariv|Restores $2 Million|culture|Gilad Kariv|arab|Restores 2 million dollars cut from Arab culture funding
Kariv|first time|culture|Gilad Kariv|religion|
Kariv|New Hope in Israel|culture|Gilad Kariv|religion|Becomes the first Reform rabbi in an Israeli cabinet, and Reform Jews see new hope
Rayten|emergency hearing|comms|Efrat Rayten|media|Broadcasters are called to an emergency hearing over incitement against Arabs
Rayten|restarts TV regulator|comms|Efrat Rayten|media|Restarts appointments to the TV regulator
Rayten|taps Rayten|comms,justice|Efrat Rayten|courts|Picked for the committee that chooses judges
Goldknopf|honor draft deal|housing,defense|Yitzhak Goldknopf|draft|Urges the cabinet to honour the draft deal after a clause on enforcement is dropped
Goldknopf|protect the settlement|housing|Yitzhak Goldknopf||Promises to protect settlement building|Ya'akov Asher
Goldknopf|8,000 foreign workers|housing|Yitzhak Goldknopf||Ministry blocks the transfer of 8,000 foreign building workers
Altschuler|Dedicate Week|education|Adi Altschuler|protest|Schools will spend a week on violence after attacks on Arabs
Altschuler|letter from Israel|education|Adi Altschuler||Writes an open letter to teachers
Ifergan|Takes Office|science|Tair Ifergan|seats|Takes over the science ministry
Shefer|position that doesn't exist|police|Nimrod Sheffer|seats|Watchdog accuses Sheffer of creating a job that doesn't exist
Hamad Amar|criticism over its necessity|interior|Ya'akov Asher|seats|New deputy minister job for United Torah Judaism is criticised as unnecessary
Hamad Amar|smash the podium|defense|Hamad Amar|gov|Hits the podium in a furious speech aimed at Netanyahu|Benjamin Netanyahu
Asher|Takes Office as Deputy|interior|Ya'akov Asher|seats|Takes office as deputy interior minister
Golan|140 days, notes war goals|pmo|Gadi Eisenkot|security|Promises a new national security plan in 140 days and says war goals are still unmet
Yoram Cohen|Clash With Shin Bet|pmo|Yoram Cohen|protest|Ministers clash with the Shin Bet chief over protest violence
Eisenkot interior|45-day delay|pmo,defense|Gadi Eisenkot|draft|Government asks the court for 45 more days on ending benefits for draft evaders
Eisenkot interior|religious council appointments|religion|Gadi Eisenkot|religion|Urged to review religious council appointments over Shas ties
Eisenkot interior|Shabbat Store Bills|interior|Gadi Eisenkot|religion|United Torah Judaism may block bills on opening shops on Shabbat'''.split('\n'):
    k,frag,mn,who,tp,h,*o=l.split('|')
    if not h:continue
    hit=[x for x in GS[k] if frag.lower() in x[1].lower()]
    if not hit or who not in ID or (o and o[0] not in ID):bad.append((k,frag,who));continue
    x=hit[0]
    if x[3] in have or h in have:print('already in briefs',h);continue
    F.append(dict(d=x[0],k='In brief',h=h,b=[],why=None,mk=[ID[who]]+([ID[o[0]]] if o else []),bill=None,com=None,vote=None,src=[[x[2],x[3]]],clip=False,tp=[tp] if tp else [],mn=mn.split(','),s=1,g=1))
if bad:sys.exit('No headline for: '+str(bad))
assert all(set(f['mn'])<=MID for f in F)
json.dump(F,open('data/gov_feed.json','w'),ensure_ascii=False)
