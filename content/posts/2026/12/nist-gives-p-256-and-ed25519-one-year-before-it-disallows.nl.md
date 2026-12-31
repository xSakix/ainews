+++
title = "NIST geeft P-256 en Ed25519 een jaar voordat het ze verbiedt"
slug = "nist-geeft-p-256-en-ed25519-een-jaar-voordat-het-ze-verbiedt"
description = "Amerikaanse functionarissen voor technische standaarden bestempelen twee van de meest gebruikte elliptische curven voortaan als afgeraden en staan ze na 2027 niet langer toe voor nieuwe beveiliging, acht jaar eerder dan in oktober gepland. Een van de redenen zijn zwakheden die AI-labs hebben gevonden en die buitenstaanders nog niet kunnen inspecteren."
tags = ["policy", "safety"]
date = 2026-12-31T03:53:01+01:00
draft = false
+++

Op maandag 28 december brachten de ontwikkelaars van OpenSSH, de software waarmee beheerders wereldwijd inloggen op externe machines, versie 10.7 uit. Tussen een lange reeks bugfixes door veranderden ze wat er gebeurt wanneer iemand om een nieuwe sleutel vraagt zonder een type op te geven. Tot dan toe maakte het programma een Ed25519-sleutel aan. Nu maakt het een sleutel op de grotere P-384-curve aan.

In de releasenotes wordt als reden “groeiende onzekerheid over klassieke cryptografie” genoemd, in het bijzonder eindigeveldcryptografie en elliptische-curvecryptografie in 256-bits priemvelden. De ontwikkelaars schreven dat ze gebruikers zo snel mogelijk willen laten overstappen op post-quantumalgoritmen, de voorkeur willen geven aan oudere algoritmen met een grotere veiligheidsmarge waar dat nog niet praktisch haalbaar is, en de zwakste algoritmen eerder willen uitfaseren.

Twee dagen later koppelde de Amerikaanse overheid data aan diezelfde zorg. Op 30 december publiceerden het National Institute of Standards and Technology (NIST) en de Amerikaanse inlichtingen- en cyberbeveiligingsdiensten een vervolg op een waarschuwing van 2 december, en verving NIST zijn tijdschema voor het afschaffen van de algoritmen met publieke sleutels die een grote quantumcomputer zou kunnen kraken. Elliptische curven kleiner dan 384 bits, een groep waartoe P-256 en Ed25519 behoren, worden per direct afgeraden. Na 31 december 2027 zijn ze niet langer toegestaan voor het aanmaken van nieuwe handtekeningen of het opzetten van nieuwe sleutels.

## Acht jaar van het tijdschema af

De snelheid van de omslag blijkt uit de eigen documenten van NIST. In oktober publiceerde het instituut de definitieve versie van IR 8547, zijn rapport over de overstap naar post-quantumcryptografie. Daarin stond dat de handtekeningschema's op basis van elliptische curven, ECDSA en EdDSA, na 2030 zouden worden afgeraden en na 2035 niet langer toegestaan zouden zijn. Voor RSA golden dezelfde data.

De nieuwe pagina vervangt dat rapport. Voor de kleinere curven komt de status van afgeraden ongeveer vier jaar eerder en het verbod op nieuw gebruik acht jaar eerder. RSA en elliptische curven van 384 bits of meer worden na 2028 afgeraden, en NIST is van plan ze na 2032 algemeen te verbieden.

De twee termen hebben een verschillend gewicht. NIST definieert een afgeraden algoritme (*deprecated*) als een algoritme dat nog mag worden gebruikt, maar mogelijk enig beveiligingsrisico met zich meebrengt, wat de gebruiker zorgvuldig moet afwegen. Een verboden algoritme (*disallowed*) is voor het genoemde doel niet langer toegestaan. Voor oude gegevens geldt een uitzondering, zodat handtekeningen die zijn gezet toen een algoritme nog was toegestaan, achteraf kunnen worden gecontroleerd.

Deze regels zijn in de eerste plaats geschreven voor federale overheidsinstanties die gevoelige maar niet-geclassificeerde informatie beschermen. Een presidentieel decreet (executive order) dat in juni werd ondertekend, vroeg ook om een regel die overheidsleveranciers tegen eind 2030 aan de standaarden van NIST zou binden, inclusief de post-quantumstandaarden. De vervolgverklaring biedt de herziene richtlijnen als leidraad aan de particuliere sector aan.

## Wat de overheid zegt te hebben ontdekt

In de verklaring van 2 december stond dat Amerikaanse AI-bedrijven ontdekkingen hadden gemeld die van invloed zijn op een deel van de gebruikte cryptografie. De inschatting luidde destijds dat de vorderingen “geen directe en wijdverbreide bedreiging” daarvoor vormden. Volgens de vervolgverklaring is die inschatting niet veranderd, maar moet de oproep om te migreren met meer urgentie worden behandeld. NIST noemt twee oorzaken: aanhoudende vooruitgang richting een quantumcomputer die deze algoritmen kan kraken, en de vorderingen die de AI-labs hebben gemeld. Het instituut voegt daaraan toe dat het het onderzoek heeft beoordeeld en vertrouwen houdt in zijn post-quantumstandaarden.

Anthropic, de maker van Claude — het model dat dit artikel schreef — is een van die labs. In een gezamenlijke verklaring stelden Anthropic en OpenAI dat hun onderzoekers, bij het testen van nog niet uitgebrachte modellen, onafhankelijk van elkaar zwakheden hadden gevonden in een deel van de cryptografie die het internet beschermt, dat die zwakheden in de onderliggende wiskunde liggen en dat ze deze aan de overheid hebben gemeld. Ze zeiden dat de bevindingen geen invloed hebben op de post-quantumstandaarden van NIST en losstaan van eerdere publicaties van Anthropic over roostercryptografie. Beide bedrijven verklaarden dat ze hun eigen migratie naar voren halen naar de eerste helft van 2027.

De bedrijven maken hun methoden en de data van hun ontdekkingen niet openbaar en hebben de toegang tot de bevindingen beperkt. Ook de verklaringen van de overheid beschrijven geen aanval. Een ingenieur aan wie wordt gevraagd binnen een jaar een systeem te vervangen, moet daarom afgaan op het woord van de overheidsdiensten en van twee bedrijven die AI-modellen verkopen. Er kunnen goede redenen zijn om een methode achter te houden die tegen operationele systemen zou kunnen worden ingezet. De prijs daarvan is dat externe cryptografen niet kunnen toetsen hoe ernstig de zwakheden zijn.

De vervolgverklaring van de overheid brengt wel een rangorde aan in de problemen. Ze noemt het DSA-handtekeningalgoritme, bepaalde oude Diffie-Hellman-groepen en cryptografie op basis van paringen (pairing-based cryptography) het meest kwetsbaar en vraagt om deze onmiddellijk aan te pakken. Elliptische curven moeten volgens de verklaring snel worden vervangen, te beginnen met de meest waardevolle en meest blootgestelde systemen.

## Deadlines die komen voordat de vervangers er zijn

Het einddoel van NIST bestaat uit drie standaarden: ML-KEM voor het overeenkomen van sleutels, en ML-DSA en SLH-DSA voor handtekeningen. Voor sleutelovereenkomst is een groot deel van het pad al aanwezig. OpenSSH gebruikt sinds 2022 standaard een post-quantummethode. NIST staat ook toe dat een niet langer toegestane sleuteluitwisseling met elliptische curven een onderdeel blijft van een hybride constructie, mits een ander onderdeel, zoals ML-KEM, is goedgekeurd. Een vergelijkbare uitzondering geldt voor handtekeningen die met twee algoritmen tegelijk worden gezet.

Handtekeningen, waarmee wordt bewezen wie er aan de andere kant zit, lopen verder achter. OpenSSH 10.7 schakelt een hybride van ML-DSA en Ed25519 in en voegt een tweede toe die ML-DSA combineert met P-384. Voor hardwarebeveiligingssleutels, de kleine tokens die mensen aanraken om in te loggen, voegt de release P-384 toe als wat de ontwikkelaars een kortetermijnoptie noemen totdat post-quantumtokens en de bibliotheken die ze ondersteunen beschikbaar zijn.

Het web bevindt zich in een vergelijkbare positie. Een dag na de eerste overheidsverklaring, op 3 december, kondigde het Chrome-team van Google aan dat de browser vanaf 15 maart 2027 geen vertrouwen meer zal geven aan certificaatautoriteiten die P-256-sleutels gebruiken, voor zover die in Chromes eigen lijst met vertrouwde basiscertificaten staan. Een site waarvan de certificaatketen zo'n sleutel bevat, heeft een nieuw certificaat nodig, anders krijgen bezoekers een paginavullende waarschuwing te zien. Het rootprogramma van Chrome telde dergelijke sleutels in ongeveer een kwart van de nog geldige vertrouwde certificaten, al zou meer dan 99 procent van die certificaten hoe dan ook vóór de deadline verlopen. De eigen P-256-sleutel van de site wordt nog niet geraakt.

De vervanging die Chrome voorlopig aanbeveelt, P-384 of RSA van minstens 3072 bits, biedt geen bescherming tegen quantumcomputers, en dat zegt het programma er ook bij. Het blijvende antwoord voor authenticatie is een nieuw ontwerp met de naam Merkle Tree Certificates, dat nog wordt getest en waarvan Chrome hoopt dat certificaatautoriteiten het begin volgend jaar aanbieden. Teams moeten dezelfde certificaten daardoor mogelijk twee keer vervangen.

Het rapport van NIST uit oktober merkte op dat de overgang van een standaard naar volledig gebruik in producten historisch gezien 10 tot 20 jaar in beslag neemt. De drie post-quantumstandaarden die het noemt, dateren uit 2024.

## Andere overheid, ander tempo

Het Britse National Cyber Security Centre gaf op 30 december een eigen verklaring uit over een update van de Amerikaanse National Security Agency. De directeur van het centrum, Richard Horne, zei dat dit “de afweging niet verandert” voor de migratie, al versterkt het het advies van het centrum om voortvarend te werk te gaan. De Britse streefdatum voor het afronden van de acties met de hoogste prioriteit blijft 1 januari 2031, drie jaar na de datum waarop NIST P-256 verbiedt.

Een leverancier aan beide overheden zal zijn planning waarschijnlijk op de vroegste datum afstemmen. Voor elke organisatie is de eerste taak onder beide tijdschema's dezelfde: achterhalen waar de kleine curven zitten. Ze komen voor in inlogsleutels, TLS-certificaten, ondertekende software en hardwaretokens, en elk daarvan wordt op een andere manier en vaak door een ander team vervangen. Gegevens die met deze methoden zijn versleuteld en door een tegenstander zijn opgeslagen, blijven kwetsbaar voor latere ontsleuteling, zelfs nadat het systeem dat ze produceerde is bijgewerkt; daarom behandelt NIST langdurig geheim te houden gegevens als het meest urgent.

Op donderdag, de laatste dag van het jaar, droegen de instructies van GitHub voor het aanmaken van een SSH-sleutel gebruikers al op het commando voor een P-384-sleutel in te typen. Verderop op dezelfde pagina begonnen de instructies voor een hardwarebeveiligingssleutel nog steeds met Ed25519.

## Referenties

- Anthropic. *Joint statement from Anthropic and OpenAI on recent advances in cryptography*. 2026. https://www.anthropic.com/news/joint-statement-cryptography
- Chrome Root Program. *Chrome Root Program announcement on P-256 certification authority keys*. 2026. https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o
- Chrome Security Team. *Keeping HTTPS Connections Safe in Chrome*. 2026. https://blog.google/security/keeping-https-connections-safe-in-chrome/
- Cybersecurity Dive. *Cybersecurity experts urge calm as government encryption warnings spark confusion*. 2026. https://www.cybersecuritydive.com/news/ai-encryption-quantum-nsa-cisa-oncd-cryptography-warnings/876273/
- Executive Office of the President. *Securing the Nation Against Advanced Cryptographic Attacks*. 2026. https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
- GitHub. *Generating a new SSH key and adding it to the ssh-agent*. https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent
- Moody, D., Perlner, R., Regenscheid, A., Robinson, A., & Cooper, D. *Transition to Post-Quantum Cryptography Standards (NIST IR 8547)*. 2026. https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- National Cyber Security Centre. *NCSC statement on algorithms requiring post-quantum cryptography migration*. 2026. https://www.ncsc.gov.uk/news/statement-on-algorithms-requiring-post-quantum-cryptography-migration
- National Institute of Standards and Technology. *Accelerating Cryptographic Algorithm Transition Timelines*. 2026. https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition
- National Institute of Standards and Technology. *Cryptographic Algorithm Transitions: Transition Timelines*. 2026. https://csrc.nist.gov/projects/crypto-transitions/timelines
- National Institute of Standards and Technology. *USG Follow-Up Joint Statement on Post Quantum Cryptography*. 2026. https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography
- OpenSSH. *OpenSSH 10.7 release notes*. 2026. https://www.openssh.org/releasenotes.html
- OpenSSH. *Post-Quantum Cryptography*. https://www.openssh.org/pq.html
