K0021B – interaktiva demonstrationer, F1

1. Packa upp ZIP-filen och öppna index.html lokalt i webbläsaren.
2. Alla sju HTML-filer är självständiga med inbyggd CSS och JavaScript. Inga externa bibliotek, nätanrop eller studentdata.
3. Publicera filerna på en godkänd statisk HTTPS-webbserver (t.ex. LTU eller GitHub Pages för publikt material). För GitHub Pages: skapa repository, ladda upp filerna i rotmappen, Settings > Pages > Deploy from a branch, välj main och / (root). Kopiera den faktiska publicerade URL:en.
4. Klistra in en iframe i Canvas sidans HTML-redigerare, ersätt exempeladressen med din faktiska publicerade adress. Testa i studentvy och mobil. Börja med 850–1000 px höjd; anpassa så att hela innehållet kan läsas. Extern iframe kan ha intern scroll. Tillhandahåll även en direktlänk.
5. Canvas lokala säkerhetsregler och webbserverns CSP/frame-ancestors eller X-Frame-Options kan påverka inbäddning. Ingen extern hosting eller Canvas-publicering har utförts här.
6. Demonstrationerna simulerar fördefinierad Pythonkod. Använd Python Tutor för faktisk kodspårning och en riktig Python-kernel för fria kodövningar. Inga resultat skickas till Canvas.

Exempel (byt URL):
<iframe src="https://DIN-ADRESS/variables.html" title="Variabler och tilldelning – interaktiv demonstration" width="100%" height="850" style="border:0;" loading="lazy"></iframe>
<p><a href="https://DIN-ADRESS/variables.html">Öppna demonstrationen separat</a></p>

Filer:
beam.html – Från matematisk modell till Python
variables.html – Variabler och tilldelning
lists.html – Listor och indexering
boolean.html – Logiska operatorer
conditions.html – Villkorssatser och kontrollflöde
loops.html – For-loopar och resultatlistor
functions.html – Funktioner och returvärden