# Hard questions about this project

Ten questions I expect from anyone reviewing the drought atlas, with my answers. English first, Romanian below.

---

## English

### 1. "The AI wrote the code. What exactly did you do?"

The AI wrote the code, but it doesn't know what I'm trying to get. I split the project into tasks, decided what a correct result looks like, and checked every number before it went into the results. One example: the agent built an irrigation layer that looked fine. I tested it on stubble fields, where nobody irrigates, and it found "irrigation" just as often. So I dropped it. For me AI is an efficiency tool. The decisions stay with me.

### 2. "Your soil and terrain model has an R² close to zero. Doesn't that just mean the model is bad?"

No, and that's actually one of the results. I measured each field's loss against its own past years, so a sandy soil is already part of the comparison. I validated on 5 km blocks so the model couldn't cheat with neighbouring fields. The big difference is between the two crop groups, and the likely reason is timing: the autumn crops had mostly finished before the heat, the spring crops were caught in it. What separates fields inside the same group I haven't explained. Sowing date, variety or management could matter, and I have no data on them. One more limit: SoilGrids is 250 m, too coarse. With finer soil data the answer might change.

### 3. "Why did you drop the irrigation layer if you already computed it?"

Because it failed the test. The rule said: if the radar signal goes up during a dry period, the field is irrigated. I ran the same rule on stubble that was already harvested, where nobody irrigates, and it found "irrigation" on 3.9% of it, against 3.4% of growing crops. So the rule can't tell water from other changes in the soil surface, ploughing for example. Putting it on the map would have meant publishing false data. I'd rather say it doesn't work than show something nice and wrong.

### 4. "Why AI-extracted fields and not APIA or the cadastre?"

APIA's field data isn't public, and I wanted something anyone can redo with open data. Drawing 17,000 fields by hand would have taken 300 to 600 hours. Fields of The World draws the boundaries straight from Sentinel-2, so I get the fields as they were actually farmed in 2024. The downside: they're not legal boundaries, 38% of them have small holes inside, and I dropped everything under half a hectare. For a drought map that's fine. For cadastre it wouldn't be.

### 5. "HR-VPP changed version from V101 to V105 in 2021. How do you know that didn't distort the loss?"

First I measured it. On 1,267 fields with permanent vegetation, where nothing should change, V105 reads about 7% higher. Then I recomputed the loss using only 2021–2023 as reference, the same version as 2024. Spring came out at 29% instead of 30%, so the main result holds. Autumn didn't: it went from about 0 to 18%. That's why I report autumn as a range, 0 to 18%, and not as zero.

### 6. "Why only two crop groups and not the actual crop?"

Because what mattered in 2024 was timing, not species. Wheat, barley and rapeseed finish early; maize, sunflower and soy grow through the summer. I split them with April NDVI at 0.40, which agrees 93.7% with the EU crop map for 2022. About a thousand fields near the threshold or with fodder crops I left out. I also moved the threshold to 0.35 and 0.45: spring loss stays between 28 and 31%. A model for the exact crop, like Galileo, would be the next step, but it wouldn't change the main answer.

### 7. "Is the spring range 24–30% or 27–34%?"

Both. They're different things, and my old README didn't say which is which. 27–34% is the 95% confidence interval of the median, from a bootstrap on 5 km blocks with the official reference. 24–30% is what you get when you change the reference years: 30% with 2017–2023, 29% with 2021–2023, 24% with 2020–2023. The first is uncertainty from sampling. The second is uncertainty from my method choices, and it's the more honest one to show.

### 8. "Your slides say the model used 11,965 fields, but only 11,048 are valid. Why?"

That was the first run, before I took the uncertain crop group out of the target: the fields near the NDVI threshold and the fodder crops. So it trained on about 900 fields that aren't in the final loss map. I have since rerun it on the valid fields only, 11,044 of them, because four have no soil data. The conclusion is the same: R² is 0.000 for spring and 0.004 for autumn. The map and the model figure show the new run; the slides still show the first one.

### 9. "The INS check: how much do you rely on it?"

As a sanity check, not as validation. INS gives yield in tonnes per hectare for whole counties. I measure vegetation productivity on fields in part of Dolj and Olt. Different quantity, different area. What matches is the pattern: nationally, against 2023, maize is down 29%, sunflower 35%, wheat 1.5%. Against the 2017–2023 mean, which is closer to my reference, maize is down 47%, sunflower 50%, wheat 6%. Spring crops hit hard, autumn crops much less. The county numbers are rougher: maize in Olt is down 72%, far more than my area shows, and I wouldn't try to match that.

### 10. "Can someone reproduce this from the repo?"

Mostly. The notebooks and scripts are there in order, every decision is logged in DECIZII.md, and all 86 tests pass. What you need yourself: a Copernicus account to download HR-VPP, about 3.5 GB, and an Earth Engine project. Gaps I know of: the Sentinel-2 background image for one figure has no script, and the full-size videos aren't in git, only smaller versions.

---

## Română

### 1. „Codul l-a scris AI-ul. Care e contribuția ta?"

AI-ul a scris codul, dar el nu știe ce vreau să obțin. Eu am împărțit proiectul pe sarcini, am stabilit ce înseamnă un rezultat corect și am verificat fiecare cifră înainte să intre în rezultate. Exemplu: agentul mi-a făcut un strat de irigații care arăta bine. L-am testat pe miriști, unde sigur nu udă nimeni, și a găsit „irigații" la fel de des. Așa că l-am scos. Pentru mine AI-ul e un instrument de eficiență, decizia rămâne la mine.

### 2. „R² aproape zero. Nu înseamnă că ai un model prost?"

Nu, și asta e chiar unul din rezultate. Am calculat pierderea fiecărei parcele față de propriii ei ani, deci solul nisipos e deja inclus în comparație. Am validat pe blocuri de cinci kilometri, ca modelul să nu trișeze cu parcelele vecine. Diferența mare e între cele două grupe de culturi, iar explicația probabilă e calendarul: culturile de toamnă se terminaseră în mare parte înainte de caniculă, cele de primăvară au prins-o în plin. Ce diferențiază parcelele din aceeași grupă nu am explicat. Pot conta data semănatului, soiul sau lucrările, dar nu am date despre ele. Încă o limită: SoilGrids are 250 de metri, prea grosier. Cu date de sol mai fine poate ar ieși altceva.

### 3. „De ce ai scos stratul de irigații, dacă l-ai calculat?"

Pentru că n-a trecut testul. Regula zicea că dacă semnalul radar crește într-o perioadă fără ploaie, parcela e irigată. Am rulat aceeași regulă pe miriști deja recoltate, unde nu udă nimeni, și a găsit „irigații" la 3,9%, față de 3,4% pe culturi. Deci regula nu deosebește apa de alte schimbări la suprafața solului, de exemplu aratul. Dacă îl puneam pe hartă, puneam date false. Prefer să spun că nu merge decât să arăt ceva frumos și greșit.

### 4. „De ce parcele extrase cu AI și nu din APIA sau cadastru?"

Datele APIA pe parcele nu sunt publice, iar eu voiam ceva ce poate reface oricine cu date deschise. Să desenez de mână 17.000 de parcele ar fi durat între 300 și 600 de ore. Fields of The World trage limitele direct din Sentinel-2, deci am parcelele așa cum au fost lucrate efectiv în 2024. Minusurile: nu sunt limite legale, 38% au mici goluri înăuntru și am scos tot ce e sub jumătate de hectar. Pentru o hartă a secetei e în regulă. Pentru cadastru n-ar fi.

### 5. „HR-VPP și-a schimbat versiunea din V101 în V105 în 2021. De unde știi că nu ți-a stricat pierderea?"

Întâi am măsurat. Pe 1.267 de parcele cu vegetație permanentă, unde nu ar trebui să se schimbe nimic, V105 iese cu vreo 7% mai mare. Apoi am refăcut pierderea doar cu 2021–2023 ca referință, aceeași versiune ca 2024. La primăvară a ieșit 29% în loc de 30%, deci rezultatul principal ține. La toamnă nu: a sărit de la aproape 0 la 18%. De asta raportez toamna ca interval, 0–18%, nu ca zero.

### 6. „De ce doar două grupe de culturi și nu cultura exactă?"

Pentru că în 2024 a contat calendarul, nu specia. Grâul, orzul și rapița se termină devreme; porumbul, floarea-soarelui și soia cresc toată vara. Le-am despărțit cu NDVI din aprilie la pragul de 0,40, care se potrivește 93,7% cu harta europeană a culturilor din 2022. Cam o mie de parcele aproape de prag sau cu furaje le-am lăsat deoparte. Am mutat și pragul la 0,35 și 0,45: pierderea la primăvară rămâne între 28 și 31%. Un model pentru cultura exactă, gen Galileo, ar fi pasul următor, dar n-ar schimba răspunsul principal.

### 7. „Intervalul la primăvară e 24–30% sau 27–34%?"

Amândouă. Sunt lucruri diferite, iar README-ul meu vechi nu spunea care e care. 27–34% e intervalul de încredere de 95% al medianei, din bootstrap pe blocuri de 5 km, cu referința oficială. 24–30% e ce obții când schimbi anii de referință: 30% cu 2017–2023, 29% cu 2021–2023, 24% cu 2020–2023. Primul e incertitudinea din eșantion. Al doilea e incertitudinea din alegerile mele de metodă, și pe ăsta e mai cinstit să-l arăt.

### 8. „În prezentare scrie că modelul a folosit 11.965 de parcele, dar valide sunt 11.048. De ce?"

Aia a fost prima rulare, înainte să scot din țintă grupul incert: parcelele aproape de pragul NDVI și furajele. Deci s-a antrenat pe vreo 900 de parcele care nu sunt în harta finală. Între timp l-am rulat din nou doar pe cele valide, adică 11.044, pentru că la patru lipsesc datele de sol. Concluzia e aceeași: R² e 0,000 la primăvară și 0,004 la toamnă. Harta și figura modelului arată rularea nouă; prezentarea a rămas cu prima.

### 9. „Verificarea cu INS: cât te bazezi pe ea?"

Ca verificare de bun-simț, nu ca validare. INS dă randament în tone la hectar pe tot județul. Eu măsor productivitatea vegetației pe parcele, într-o parte din Dolj și Olt. Altă mărime, altă zonă. Ce se potrivește e tiparul: la nivel național, față de 2023, porumbul a scăzut cu 29%, floarea-soarelui cu 35%, grâul cu 1,5%. Față de media 2017–2023, mai apropiată de referința mea, porumbul a scăzut cu 47%, floarea-soarelui cu 50%, grâul cu 6%. Primăvara lovită tare, toamna mult mai puțin. Cifrele pe județe sunt mai grosiere: porumbul în Olt e −72%, mult peste ce arată zona mea, și n-aș încerca să le potrivesc.

### 10. „Poate cineva să refacă rezultatul din repo?"

În mare parte, da. Notebook-urile și scripturile sunt în ordine, fiecare decizie e în DECIZII.md și toate cele 86 de teste trec. Ce îți trebuie: un cont Copernicus pentru HR-VPP, cam 3,5 GB, și un proiect Earth Engine. Goluri pe care le știu: imaginea Sentinel-2 de fundal pentru o figură nu are script, iar video-urile la mărimea originală nu sunt în git, doar versiuni mai mici.
