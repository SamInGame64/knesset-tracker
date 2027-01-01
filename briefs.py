"""Short news items written from headlines in data/news_scan.json, each linking to its report. MK name | headline fragment | topic | our wording | other MKs"""
import json
R=json.load(open('data/news_scan.json'));T=json.load(open('app/tracker.json'));ID={m['n']:m['id'] for m in T['mks']}
L='''Amir Ohana|Ohana Urges MKs|gov|Urges MKs to vote against the new government
Amir Ohana|Netanyahu ready to immediately|unity|Says Netanyahu would hand over the premiership to Eisenkot straight away for a unity government|Benjamin Netanyahu
Amir Ohana|Out as Knesset Speaker|seats|Replaced as speaker by Matan Kahana|Matan Kahana
Boaz Bismuth|Everyone sees through|unity|Lashes out: “Everyone sees through the lie”
Nir Barkat|eyes challenge|likud|Considers challenging Netanyahu for the Likud leadership as colleagues try to expel Barkat|Benjamin Netanyahu
Nir Barkat|after he called on Netanyahu to quit|likud|Likud MKs move to expel Barkat over a call for Netanyahu to quit
Miki Zohar|does not rule out|likud|Doesn't rule out Netanyahu becoming president
Eli Cohen|closes investigations into Miri|courts|Attorney general closes investigations into Regev, Cohen and Kariv|Miri Regev;Gilad Kariv
Eli Cohen|invites Bennett|unity|Invites Bennett to join Likud and calls for unity|Naftali Bennett
Ofir Katz|loyal to Israel|arab|Asks deputy speaker Waleed Taha whether Taha is loyal to Israel|Waleed Taha
Ofir Katz|Over Knesset Committee Split|seats|Accuses Eisenkot over how committees were divided up|Gadi Eisenkot
Ofir Katz|Hiding Deals|arab|Accuses Eisenkot of hiding deals with Ra'am|Gadi Eisenkot
Haim Katz|withdraws resignation|gov|Withdraws a resignation amid coalition talks with UTJ
Israel Katz|vows to appear with Katz|security|Expected to appear with Netanyahu at a Knesset hearing on a disputed Iran strike plan|Benjamin Netanyahu
Israel Katz|slams Avigdor Liberman|security|Attacks Liberman for giving Shaked a senior defense ministry job|Avigdor Liberman
Yariv Levin|not proper procedure|courts|Clashes with the Knesset's legal adviser over procedure
Benjamin Netanyahu|Pindrus rebukes Opposition|gov|Faults Pindrus for joining the government, and gets a sharp reply|Yitzhak Pindrus
Moshe Saada|elected to head Knesset committees|seats|Saada, Taieb and Ben-Gvir set to chair committees|Yosef Taieb;Itamar Ben-Gvir
Moshe Saada|renews call for national unity|unity|Calls the government dangerous and asks for national unity
Shlomo Karhi|proposes nationwide ban on pork|religion|Proposes a national ban on selling and importing pork|Yitzhak Pindrus
Miri Regev|jabs at Yaakov Asher|gov|Takes a jab at Ya'akov Asher over trust between their camps|Ya'akov Asher
Amichai Chikli|national rights|arab|Says Arab Israelis should not have “national rights”
Amichai Chikli|attend Knesset meeting|arab|Refuses to attend a meeting led by Yousef Jabareen|Yousef Jabareen
Orit Strook|Gaza police force|security|Warns that approving a Gaza police force risks another October 7
Bezalel Smotrich|Smotrich Veto Blocked|arab|Pindrus says Smotrich's veto stopped a Netanyahu government with Ra'am|Yitzhak Pindrus
Bezalel Smotrich|ousted tomorrow|gov|Says the government “can be ousted tomorrow”
Simcha Rothman|mocks coalition|gov|Mocks the coalition as a Knesset session grinds to a halt
Simcha Rothman|Rothman warns Haredi|courts|Warns the ultra-Orthodox against concessions on Supreme Court picks
Yitzhak Pindrus|Pindrus, Ben Barak elected|seats|Elected to chair the Finance Committee, as Ben-Barak also gets a chair|Ram Ben-Barak
Meir Porush|coalition-only push|courts|Warns against a constitution pushed through by the coalition alone
Meir Porush|may join Gadi|gov|May join Eisenkot's government despite pressure not to|Gadi Eisenkot
Avigdor Liberman|no change to home front|security|Says there is no change to the home front alert despite threats from Iran
Avigdor Liberman|seeks criminal probe|security|Wants a criminal investigation into Netanyahu over a last-minute Iran strike order|Benjamin Netanyahu
Yulia Malinovsky|October 7 Trials|oct7|Says the October 7 trials will expose the atrocities
Yulia Malinovsky|rejects unity|unity|Says Yisrael Beytenu won't sit in a unity government with Netanyahu
Yitzhak Kroizer|If IDF leaves Syria|security|Warns that leaving Syria could lead to leaving Lebanon and Gaza
Mansour Abbas|Absolutely yes|arab|Asked if Hamas is a terror organisation, says “Absolutely yes”
Mansour Abbas|exclusion from gov|arab|Warns of action over Ra'am being kept out of the government
Mansour Abbas|not to counterprotest|protest|Urges Arab citizens not to hold counter-protests amid racist attacks
Naftali Bennett|seeks to declare Qatar|security|Submits a bill to declare Qatar an enemy state
Michal Negri|Police question suspect|protest|Police question a suspect over threats against Negri
Eitan Ginzburg|named as interim head|gov|Named interim head of the MKs who broke away from Bennett|Naftali Bennett
Eitan Ginzburg|rebellion against Bennett|gov|Says the split from Bennett took almost no hesitation|Naftali Bennett
Meirav Cohen|Almog Cohen Quits|protest|Almog Cohen quits the committee Meirav Cohen chairs|Almog Cohen
Meirav Cohen|bring Ra'am into|arab|Urges Eisenkot to bring Ra'am into the government
Yonatan Shalev|Supreme Court tosses|courts|Supreme Court rejects a petition over Shalev's US citizenship
Yaya Fink|Doubts Shabbos|religion|Doubts that public transport will run on Shabbat under this government
Yaya Fink|disproved by footage|media|An accusation Fink made is contradicted by footage, a report says
Gaby Lasky|Reservists Confront|draft|Reservists confront Lasky and Pindrus at a committee|Yitzhak Pindrus
Michal Rozin|Western Wall|religion|Demands that women be included in Hanukkah lighting at the Western Wall
Talik Gvili|slams establishment|oct7|Criticises the new October 7 commission as a bereaved mother
Talik Gvili|Land of Israel Caucus|seats|To lead the Land of Israel Caucus with Simcha Rothman|Simcha Rothman
Elisha Medan|calls for protests|protest|Calls for protests against the government
Elisha Medan|calls for national unity in 1st|unity|Calls for national unity in a first Knesset speech
David Peter|After His Maiden|likud|Gives a first Knesset speech, praised by Netanyahu
Moshe Feiglin|requiring Israel's prime minister|religion|Submits a bill requiring the prime minister to be Jewish
Itamar Eitam|next battle|security|Sets out what comes next after taking a seat
Tzvika Mor|calls for unity gov|unity|Calls for a unity government in a first Knesset speech
Almog Cohen|Ayalon Protests|protest|Warns that protests on the Ayalon highway will end in deaths
Almog Cohen|103FM|media|Almog Cohen and radio station 103FM boycott each other
Gideon Sa'ar|Warns UTJ|gov|Warned UTJ against joining the new coalition
Yousef Jabareen|Two New Knesset|seats|Announces two new Knesset committees
Yousef Jabareen|no longer breathe|arab|Condemns the murder of a psychologist from Umm al-Fahm
Ahmad Tibi|Over Alleged Threat|protest|Police arrest an influencer over an alleged threat to kill Tibi
Ahmad Tibi|Yashar lawmaker Ohana|seats|A committee chair goes to Tal Ohana after a walkout over a vote on Tibi|Tal Ohana
Ofer Cassif|IDF veteran|protest|A veteran with trauma says Cassif humiliated him in the Knesset
Eliakim Stark|kept my promise|gov|Says staying out of the government meant keeping a promise
Gadi Eisenkot|convenes cabinet|security|Convenes the security cabinet as Trump weighs striking Iran
Gadi Eisenkot|Jewish majority|arab|Netanyahu attacks Eisenkot for lacking a “Jewish majority”|Benjamin Netanyahu
Deborah Sharifian Bachar|new deputy foreign minister|seats|Becomes deputy foreign minister
Matan Kahana|denies issuing|protest|Denies ordering that members of the public be kept out of committees
Matan Kahana|limits on Supreme|courts|Calls for limits on the Supreme Court's powers
Matan Kahana|using ‘intifada’|protest|Warns against using the word “intifada” about protests
Shaul Meridor|defends compromises|gov|Defends the compromises made to form the coalition
Roy Folkman|if he’s sincere|unity|Tells Netanyahu to join the coalition if serious about unity|Benjamin Netanyahu
Roy Folkman|No plan to declare|gov|Says there is no plan to declare Peretz and Sharabi defectors|Elyasaf Peretz;Sharon Sharabi
Elyasaf Peretz|Shares PTSD|security|Speaks about living with post-traumatic stress after fighting in Lebanon
Alex Rif|Rebuild Trust|religion|Says Israel must rebuild trust with Jews abroad and improve immigration
Elazar Stern|resigns from Knesset|seats|Agriculture minister gives up a Knesset seat to a party colleague
Shira Shapira|called 'terror supporter'|protest|Called a “terror supporter” in Ramle
Sharon Sharabi|set to abstain|arab|Reported to be wavering before the confidence vote over reliance on Ra'am
Itamar Ben-Gvir|draws criticism|seats|Criticism follows Ben-Gvir's appointment to chair the children's rights committee
Tally Gotliv|vote freely|courts|Coalition considers a free vote on Gotliv's request for immunity
Tally Gotliv|Indictment Refiled|courts|Indictment refiled after an earlier immunity ran out
Limor Son Har-Melech|attacked her|protest|Says Border Police attacked protesters, including Son Har-Melech, at the Chords Bridge
Yoav Segalovitz|real answer|arab|Says bringing Ra'am into government would answer anti-Arab incitement
Tal Ohana|Unsure whether|gov|Unsure about the new government's principles
Tal Ohana|if UTJ Leaves|gov|Says they will quit the government if UTJ leaves
Yaakov Bardugo|Sets Condition|unity|Sets a condition for Likud returning to coalition talks
Ahmed Darawshe|insists on backing|oct7|Backs Eisenkot in memory of a cousin killed at the Nova festival|Gadi Eisenkot
Rafi Ben Shitrit|Bill Seeks|oct7|Proposes up to four years in prison for people who refuse to appear when summoned
Yosef Taieb|vows to support|seats|Chosen to head the immigration committee
Nisan Ze'evi|making way for|seats|Enters the Knesset as transport minister Terner gives up a seat
Vladimir Beliak|Beliak to return|seats|Returns to the Knesset as the finance minister gives up a seat
Shai Fisher|youngest female|seats|Becomes the youngest woman ever to serve as an MK
Moran Zer Katzenstein|resigns from Knesset|seats|Enters the Knesset in place of Yair Golan'''
out=[];bad=[]
for l in L.split('\n'):
    n,k,t,h,*o=l.split('|')
    if n not in ID:bad.append(n);continue
    hit=[x for x in R[str(ID[n])] if k.lower() in x[1].lower()] if isinstance(R[str(ID[n])],list) else []
    if not hit:bad.append((n,k));continue
    x=hit[0];ot=[i for i in (o[0].split(';') if o else [])]
    for i in ot:
        if i not in ID:bad.append(('other',i))
    out.append(dict(d=x[0],h=h,mk=[ID[n]]+[ID[i] for i in ot if i in ID],tp=t,src=[[x[2],x[3]]],who=n))
if __name__=='__main__':
    print('bad',bad,len(out),len({i for b in out for i in b['mk']}));print([l for l in {b['src'][0][1][:30] for b in out}]);print(max(len(b['src'][0][1]) for b in out))
json.dump(out,open('data/briefs.json','w'),ensure_ascii=False)
